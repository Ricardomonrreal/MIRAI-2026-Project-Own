"""
jitai.py — Paso 6 del Protocolo de Simulación (MIRAI 2026) · VERSIÓN B

Escalera de intervención AR alimentada por Z_α (índice de desenganche) y por la respuesta del usuario.
3 dic: rediseñada con los resultados de P01–P13 (la θ no tuvo tendencia común en el scroll y la θ del NoGo no sirve
en línea): N2 ya no usa errores del Go/NoGo ni Z_θ.
  * Nivel 1 · cue de conciencia (halo periférico, sin texto): Z_α ≥ 1.5 sostenido 5 s de ventanas válidas; sale con
    Z_α < 1.0; refractario 60 s.
  * Nivel 2 · pausa restaurativa (respiración, 2 min): Z_α ≥ 1.5 sostenido 60 s, o un N1 nuevo cuando ya hubo otro
    en los últimos 5 min (N1 repetido). 7 dic: se quitó la tarjeta "¿Sigues por decisión?" (era el N2) y la pausa (era
    el N3, solo por elección del usuario) pasó a ser el N2, disparada por la señal. Sale a los 120 s o con `ar:salir`.
    Durante la pausa no se evalúa Z_α (la relajación sube la alfa) y al salir el contador empieza de cero.
    Refractario 300 s; máximo 3 por sesión. Se puede desactivar (--sin-nivel2).
  * Respuesta del visor: marcador `ar:salir` por MIRAI_Behavior (el tablero lo manda con POST /api/ar/respuesta).
  * Histéresis: el contador de persistencia de Z_α suma con Z ≥ 1.5, se mantiene entre 1.0 y 1.5 y se reinicia con
    Z < 1.0. Ventanas inválidas (Paso 3), R² < 0.75 (Paso 4) o bloqueo de calidad lo mantienen; más de 5 s seguidos
    sin ventanas válidas lo reinician.
  * Prioridad 2 > 1: una sola intervención activa; un nivel superior desplaza al inferior, y el inferior no se
    activa mientras el superior esté activo o en su refractario. El refractario cuenta desde la activación.
  * Bloques Go/NoGo (30 nov): con el marcador bloque:gonogo_* no se evalúa ningún nivel hasta el siguiente bloque.
  * Calidad con χ: χ posterior < μ_χ − 3σ_χ de la calibración junto con EMG > su umbral (μ + 3σ de los primeros 90 s)
    bloquea las intervenciones EEG mientras dure. Sin EMG medible (fs < 100) no aplica.
Todos los valores están en CONFIG y se guardan en config.json: son valores iniciales a ajustar con los datos.
"""
import copy

CONFIG = {
    "z_on": 1.5,
    "z_off": 1.0,
    "perdida_s": 5.0,
    "niveles": {
        1: {"nombre": "cue de conciencia", "persistencia_s": 5.0, "refractario_s": 60.0},
        2: {"nombre": "pausa restaurativa", "persistencia_s": 60.0, "repeticion_s": 300.0, "duracion_s": 120.0,
            "refractario_s": 300.0, "max_sesion": 3, "activo": True},
    },
    "calidad_chi_sigmas": 3.0,
}


class Jitai:
    """`window()` por cada ventana y `behavior()` por cada marcador de conducta o respuesta del visor; ambos devuelven
    la lista de eventos emitidos [(t, nivel, 'on'|'off', motivo)]."""

    def __init__(self, cfg=None, hop_s=1.0):
        self.cfg = copy.deepcopy(cfg or CONFIG)
        self.hop = hop_s
        self.active = None  # nivel activo (una sola intervención a la vez)
        self.since = {}  # t de la última activación por nivel (refractario y duración)
        self.count = 0.0  # persistencia de Z_α (s de ventanas válidas)
        self.invalid = 0.0  # s seguidos sin ventanas válidas
        self.n1 = []  # t de las activaciones de N1 (N1 repetido)
        self.n2 = 0  # pausas N2 en la sesión
        self.paused = False
        self.log = []

    def block(self, t, name):
        """Marcador bloque:<nombre>. 30 nov: en los bloques gonogo_* no se evalúa ningún nivel (en P10 la theta de
        la propia tarea dio una N3 falsa): se apaga la intervención activa y se reinicia el contador."""
        out = []
        self.paused = name.startswith("gonogo")
        if self.paused:
            if self.active is not None:
                self._off(t, f"bloque {name}", out)
            self.count = self.invalid = 0.0
            self.n1 = []  # un N1 de antes del Go/NoGo no cuenta como repetición
        self.log += out
        return out

    def _blocked(self, lvl, t):
        """Un nivel no se activa en refractario propio, ni con uno superior activo o en su refractario."""
        nv = self.cfg["niveles"]
        if t - self.since.get(lvl, -1e9) < nv[lvl]["refractario_s"]:
            return True
        if lvl == 1 and (self.active == 2 or t - self.since.get(2, -1e9) < nv[2]["refractario_s"]):
            return True
        return lvl == 2 and (not nv[2]["activo"] or self.n2 >= nv[2]["max_sesion"])

    def _on(self, lvl, t, why, out):
        if self.active is not None:
            out.append((t, self.active, "off", f"desplazado por nivel {lvl}"))
        self.active = lvl
        self.since[lvl] = t
        self.n2 += lvl == 2
        out.append((t, lvl, "on", why))

    def _off(self, t, why, out):
        out.append((t, self.active, "off", why))
        if self.active == 2:
            self.count = self.invalid = 0.0  # tras la pausa se empieza de cero
        self.active = None

    def window(self, t, z, ok, quality_block=False):
        """t: fin de la ventana; z: {'theta', 'alpha'} o None (calibrando); ok: {'theta', 'alpha'} → feature válida."""
        out = []
        c, nv = self.cfg, self.cfg["niveles"]
        if self.paused:
            return out
        if self.active == 2:
            if t - self.since[2] >= nv[2]["duracion_s"]:
                self._off(t, "pausa terminada", out)
            self.log += out
            return out  # durante la pausa no se evalúa Z_α
        if z is not None:
            if not ok.get("alpha") or quality_block:
                self.invalid += self.hop
                if self.invalid > c["perdida_s"]:
                    self.count = 0.0
            else:
                self.invalid = 0.0
                if z["alpha"] >= c["z_on"]:
                    self.count += self.hop
                elif z["alpha"] < c["z_off"]:
                    self.count = 0.0
                    if self.active == 1:
                        self._off(t, f"Z_alpha < {c['z_off']}", out)
                why = f"Z_alpha ≥ {c['z_on']} durante {self.count:.0f} s"
                if self.active != 2 and self.count >= nv[2]["persistencia_s"] and not self._blocked(2, t):
                    self._on(2, t, why, out)
                elif self.active is None and self.count >= nv[1]["persistencia_s"] and not self._blocked(1, t):
                    if any(t - x < nv[2]["repeticion_s"] for x in self.n1) and not self._blocked(2, t):
                        self._on(2, t, f"N1 repetido en {nv[2]['repeticion_s'] / 60:.0f} min ({why})", out)
                    else:
                        self._on(1, t, why, out)
                    self.n1.append(t)
        self.log += out
        return out

    def behavior(self, t, label):
        """Respuesta del visor: `ar:salir` termina antes la pausa de N2."""
        out = []
        if not self.paused and self.active == 2 and label == "ar:salir":
            self._off(t, "salió de la pausa antes", out)
        self.log += out
        return out


def chi_flat(chi, chi_mu, chi_sd, emg_db, emg_lim, n_sigmas):
    """Bloqueo de calidad: aplanamiento brusco de χ posterior junto con EMG alto (no aplica sin EMG)."""
    if chi is None or chi_sd is None or emg_db is None or emg_lim is None:
        return False
    return chi < chi_mu - n_sigmas * chi_sd and emg_db > emg_lim
