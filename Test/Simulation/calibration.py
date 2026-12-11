"""
calibration.py — Paso 5 del Protocolo de Simulación (MIRAI 2026) · VERSIÓN B

Calibración individual congelada: μ, σ e IAF se fijan una vez y no vuelven a cambiar (una media móvil sobre la
línea base borraría la fatiga tónica). Después, cada ventana válida actualiza una EWMA por feature y se emite
Z = (x̃ − μ) / σ_suav.

  * Chequeo de calidad (QC_S primeros segundos): criterio de load_file / h1_ds007537 sobre la std de cada canal.
  * Con marcadores de fase (protocolo AURA): μ y σ salen de `baseline_eyes_open`, la IAF y el Berger de
    `baseline_eyes_closed`. Sin marcadores: los CAL_S s siguientes al chequeo, que se asumen con ojos abiertos.
  * ≥ MIN_VALID ventanas válidas por feature; si no, se extiende EXTEND_S s (máx. MAX_EXTENSIONS) y luego se aborta.
  * EWMA: λ = 1 − e^(−S/τ), S = 1 s, τ = 60 s para θ (tónico) y 5 s para α (momentáneo); solo con ventanas válidas.
  * σ_Z (30 oct): las ventanas solapadas no son independientes y μ se estima con pocos datos, así que
    σ_Z = √((σ_suav · f_ac)² + σ_μ²) · factor, con σ_suav = σ_crudo · √(λ / (2 − λ)) (fórmula del protocolo),
    f_ac = √(1 + 2 Σ ρ_k (1 − λ)^k) y σ_μ = σ_crudo · √((1 + 2 Σ ρ_k) / N); factor = 1 hasta que el Paso 7 lo mida.
  * Versión de calibración de Z_α (3 dic, --calibracion): "baseline" (v1, lo de arriba) o "scroll" (v2). En P01–P13
    la alfa del baseline en reposo quedó por encima de la del scroll en 11 de 13 sesiones (Z_α media −1.2), así que el
    N1 casi no se activaba. En v2 el baseline sigue fijando IAF, θ y χ, pero Z_α se calibra con los primeros
    SCROLL_CAL_S s del bloque scroll (mismas fórmulas; extensiones como arriba; sin ventanas suficientes se queda la
    del baseline) y después usa una base móvil: μ_α = mediana de la α suavizada (EWMA) de las ventanas válidas de los
    ROLL_S s previos dentro del scroll. La mediana no se mueve con un episodio de menos de ~ROLL_S/2 (un desenganche
    no se vuelve "normal" antes de que N2 lo detecte a los 60 s) y sí sigue una deriva lenta de la señal; excluir las
    ventanas con Z alta sesgaba la base hacia abajo (prueba del 3 dic). σ_Z queda la del scroll.
    Z_α es NaN antes de que termine la calibración en el scroll: el JITAI no interviene hasta entonces. Sin marcadores
    bloque:* (replays sintéticos) la calibración en el scroll empieza al congelar el baseline.
"""
import numpy as np

from spectral_features import band_per, bands

QC_S = 10.0
CAL_S = 90.0
EXTEND_S = 30.0
MAX_EXTENSIONS = 2
MIN_VALID = 45
TAU_S = {"theta": 60.0, "alpha": 5.0}
STEP_S = 1.0
BERGER_DB = 3.0
MODOS = ("baseline", "scroll")
SCROLL_CAL_S = 180.0
ROLL_S = 300.0
EYES_OPEN, EYES_CLOSED = "baseline_eyes_open", "baseline_eyes_closed"


def bad_channels(x, names):
    """Canales con std > 5× o < 0.05× la mediana de los canales (criterio de load_file / h1_ds007537)."""
    sd = x.std(axis=0)
    med = np.median(sd)
    return [c for c, s in zip(names, sd) if s > 5 * med or s < 0.05 * med]


def iaf_from(psd, f):
    """Como h1_ds007537.iaf(): pico de 7–13 Hz del espectro posterior; 10 Hz si cae en el borde (sin pico claro)."""
    m = (f >= 7) & (f <= 13)
    k = int(np.argmax(psd[m]))
    return float(f[m][k]) if 0 < k < m.sum() - 1 else 10.0


def rho_sum(x, decay=1.0, kmax=10):
    """Σ ρ_k · decay^k de la serie de calibración, hasta el primer ρ_k ≤ 0 (las ventanas inválidas se saltan)."""
    x = np.asarray(x, float) - np.mean(x)
    s = 0.0
    for k in range(1, min(kmax, len(x) - 2) + 1):
        r = float(np.dot(x[:-k], x[k:]) / np.dot(x, x))
        if r <= 0:
            break
        s += r * decay ** k
    return s


def _stats(x, n, sigma_factor):
    """μ y σ_Z de una serie de calibración (fórmulas del docstring)."""
    lam = 1 - np.exp(-STEP_S / TAU_S[n])
    sd = float(np.std(x))
    s_suav = sd * np.sqrt(lam / (2 - lam))
    f_ac = float(np.sqrt(1 + 2 * rho_sum(x, 1 - lam)))
    s_mu = sd * float(np.sqrt((1 + 2 * rho_sum(x, kmax=30)) / len(x)))
    return {"mu": float(np.mean(x)), "sigma_crudo": sd, "ventanas_validas": len(x), "tau_s": TAU_S[n],
            "lambda": float(lam), "sigma_suav": float(s_suav), "factor_autocorrelacion": f_ac, "sigma_mu": s_mu,
            "sigma_z": float(np.hypot(s_suav * f_ac, s_mu)) * sigma_factor}


class Calibration:
    """Recibe cada ventana (válida o no) y devuelve None durante la calibración y {theta, alpha} = Z después.

    t_start: marca de tiempo de la primera ventana tras el chequeo de calidad; win_s: duración de la ventana."""

    def __init__(self, t_start, win_s, sigma_factor=1.0, modo="baseline"):
        self.t_start, self.win_s, self.sigma_factor, self.modo = t_start, win_s, sigma_factor, modo
        self.end, self.extensions = t_start + CAL_S, 0
        self.phases, self.rows, self.f = [], [], None
        self.state, self.msg, self.params, self.smooth = "calibrando", "", None, {}
        self.block, self.blocks_seen = None, False
        self.sc = None  # v2: calibración en el scroll {t0, fin, ext, x} y después la base móvil (hist)
        self.aviso = None  # mensaje para la consola cuando termina la calibración en el scroll

    def marker(self, ts, label):
        if label.startswith("file:"):
            self.phases.append((ts, label[5:]))
        elif label.startswith("bloque:"):
            self.block, self.blocks_seen = label[7:], True
            if self.modo == "scroll" and self.block == "scroll" and self.sc is None:
                self.sc = {"t0": ts, "fin": ts + SCROLL_CAL_S, "ext": 0, "x": []}

    def phase(self, t0, t1):
        """Fase que contiene la ventana [t0, t1] completa; None si cruza un cambio de fase o no hay marcadores."""
        for i, (ts, p) in enumerate(self.phases):
            nxt = self.phases[i + 1][0] if i + 1 < len(self.phases) else np.inf
            if ts <= t0 and t1 <= nxt:
                return p
        return None

    def update(self, t1, o):
        """t1: fin de la ventana; o: salida de Features ({} si la ventana es inválida)."""
        if self.state == "calibrando":
            if o:
                self.f = o["f"]
            self.rows.append((t1, {k: o.get(k) for k in ("theta_ok", "alpha_ok", "theta_flat", "alpha_flat", "post_psd",
                                                         "alpha_exp")}))
            self._maybe_freeze(t1)
            return None
        if self.state != "congelada":
            return None
        xs = {}
        for n in ("theta", "alpha"):
            if o.get(f"{n}_ok"):
                xs[n] = band_per(o[f"{n}_flat"], o["f"], *self.params["bandas_hz"][n])
                self.smooth[n] += self.params[n]["lambda"] * (xs[n] - self.smooth[n])
        z = {n: (self.smooth[n] - self.params[n]["mu"]) / self.params[n]["sigma_z"] for n in ("theta", "alpha")}
        if self.modo == "scroll":
            z["alpha"] = self._z_scroll(t1, xs.get("alpha"))
        return z

    def _z_scroll(self, t1, x):
        """v2: Z_α calibrada en el scroll con base móvil (NaN mientras calibra)."""
        sc = self.sc
        if sc is None:
            if self.blocks_seen:
                return float("nan")  # todavía no empieza el scroll
            sc = self.sc = {"t0": t1, "fin": t1 + SCROLL_CAL_S, "ext": 0, "x": []}
        if "p" not in sc:
            if x is not None:
                sc["x"].append((t1, x))
            if t1 < sc["fin"]:
                return float("nan")
            if len(sc["x"]) < MIN_VALID and sc["ext"] < MAX_EXTENSIONS:
                sc["ext"] += 1
                sc["fin"] += EXTEND_S
                return float("nan")
            if len(sc["x"]) >= MIN_VALID:
                sc["p"] = {"fuente": f"primeros {sc['fin'] - sc['t0']:.0f} s del scroll", "roll_s": ROLL_S,
                           **_stats([v for _, v in sc["x"]], "alpha", self.sigma_factor)}
                sc["hist"], e = [], sc["p"]["mu"]  # la base arranca con la α suavizada de los 3 min de calibración
                for t, v in sc["x"]:
                    e += sc["p"]["lambda"] * (v - e)
                    sc["hist"].append((t, e))
            else:  # sin ventanas suficientes: base fija del baseline
                sc["p"] = {**self.params["alpha"], "roll_s": None,
                           "fuente": f"baseline (solo {len(sc['x'])} ventanas válidas en el scroll)"}
                sc["hist"] = None
            self.params["alpha_scroll"] = dict(sc["p"])
            self.smooth["alpha"] = sc["p"]["mu"]
            p = sc["p"]
            self.aviso = (f"CALIBRACIÓN EN EL SCROLL ({p['fuente']}): μ α {p['mu']:.2f} dB (baseline "
                          f"{self.params['alpha']['mu']:.2f}) | σ_Z α {p['sigma_z']:.3f}"
                          + (f" | base móvil de {ROLL_S:.0f} s" if p["roll_s"] else " | sin base móvil"))
            return float("nan")
        p = sc["p"]
        if sc["hist"] is None:
            return (self.smooth["alpha"] - p["mu"]) / p["sigma_z"]
        if x is not None and self.block in (None, "scroll"):
            sc["hist"].append((t1, self.smooth["alpha"]))
        sc["hist"] = [(t, v) for t, v in sc["hist"] if t1 - t <= ROLL_S]
        mu = float(np.median([v for _, v in sc["hist"]])) if sc["hist"] else p["mu"]
        return (self.smooth["alpha"] - mu) / p["sigma_z"]

    def _maybe_freeze(self, t1):
        if any(p == EYES_OPEN for _, p in self.phases):
            # Con fases: se congela cuando empieza una fase posterior a la línea base.
            if self.phases[-1][1] in (EYES_OPEN, EYES_CLOSED) or t1 < self.phases[-1][0]:
                return
            base = [r for t, r in self.rows if self.phase(t - self.win_s, t) == EYES_OPEN]
            closed = [r for t, r in self.rows if self.phase(t - self.win_s, t) == EYES_CLOSED]
            if not self._enough(base):
                return self._abort(f"menos de {MIN_VALID} ventanas válidas en {EYES_OPEN}")
            return self._freeze(base, closed, "fases AURA")
        if t1 < self.end:
            return
        base = [r for t, r in self.rows if t <= self.end]
        if self._enough(base):
            return self._freeze(base, [], f"primeros {self.end - self.t_start:.0f} s")
        if self.extensions < MAX_EXTENSIONS:
            self.extensions += 1
            self.end += EXTEND_S
            return
        self._abort(f"menos de {MIN_VALID} ventanas válidas tras {MAX_EXTENSIONS} extensiones de {EXTEND_S:.0f} s")

    @staticmethod
    def _enough(rows):
        return all(sum(bool(r[f"{n}_ok"]) for r in rows) >= MIN_VALID for n in ("theta", "alpha"))

    def _abort(self, why):
        self.state, self.msg = "abortada", why

    def _freeze(self, base, closed, source):
        f = self.f
        psd_iaf = [r["post_psd"] for r in (closed or base) if r["post_psd"] is not None]
        iaf = iaf_from(np.mean(psd_iaf, axis=0), f)
        b = bands(iaf)
        p = {"fuente": source, "iaf": iaf, "iaf_de": EYES_CLOSED if closed else "misma línea base",
             "bandas_hz": b, "sigma_factor": self.sigma_factor}
        for n in ("theta", "alpha"):
            p[n] = _stats([band_per(r[f"{n}_flat"], f, *b[n]) for r in base if r[f"{n}_ok"]], n, self.sigma_factor)
            self.smooth[n] = p[n]["mu"]
        chi = [r["alpha_exp"] for r in base if r["alpha_ok"]]
        p["chi_post"] = {"mu": float(np.mean(chi)), "sd": float(np.std(chi))}  # regla de calidad del Paso 6
        if closed:
            # Berger con potencia clásica de α (IAF ± 2 Hz) en la ROI posterior, ojos cerrados frente a abiertos.
            m = (f >= b["alpha"][0]) & (f < b["alpha"][1])
            po = np.mean([r["post_psd"] for r in base if r["post_psd"] is not None], axis=0)[m].sum()
            pc = np.mean(psd_iaf, axis=0)[m].sum()
            p["berger_db"] = float(10 * np.log10(pc / po))
            p["berger_ok"] = p["berger_db"] >= BERGER_DB
        self.params, self.state, self.rows = p, "congelada", []
