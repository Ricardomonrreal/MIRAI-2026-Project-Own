"""
replay_sesion.py — replay en tiempo real de una grabación AURA_RAW en el dashboard (MIRAI 2026) · VERSIÓN B

Hace pasar una sesión grabada por todo el flujo en vivo, igual que con la diadema: publica el CSV de Aura.exe por LSL
a 250 Hz desde la primera muestra (source_id AuraLSL-…, así el pipeline aplica CAR e invierte Fp1 como con Aura.exe),
lanza su propio dashboard (sesion_aura_web.py, puerto 8010, base Go/NoGo data/replay.db: no toca data/mirai.db ni una
sesión real en el 8000), enciende el semáforo de electrodos y deja la sesión lista con el plan de la grabación.
Los bloques se controlan a mano como en una sesión real: Continue en Current block (el primero lanza el pipeline).
Con --auto los pulsa el script con los tiempos de la sesión original.

Go/NoGo: el 12 nov no existía la tarea; un teléfono simulado recibe la orden de cada bloque gonogo_*, espera lo que
dura el bloque y manda los ensayos de una vez (como gonogo.html) con respuestas SINTÉTICAS (TR ~390 ms, 2 % omisiones,
~30 % comisiones). Solo sirve para ver la tarjeta y los resultados en el dashboard, no son datos de la participante.

Uso (desde una terminal: el último Continue detiene el pipeline con Ctrl+Break, que necesita consola):
  (la grabación por defecto del 12 nov 16:38 ya no existe: pasar siempre --csv)
  python replay_sesion.py --csv <AURA_RAW…csv> --baseline-raw <s> --original runs/<run en vivo> --codigo <código>
  (--plan "<s> bloque:<nombre> …" --dur <s> solo si el plan no fue 2+3+30+3 min, p. ej. el 10 nov 13:50)
  o, con una grabación de grabar_lsl.py (eeg.csv + marcadores.csv: el plan y los tiempos salen de los marcadores):
  python replay_sesion.py --grabacion runs/<…_grabacion_PXX> --auto [--calibracion scroll] [--lan]
  --esperar (7 dic): la sesión queda lista pero el EEG no corre hasta el botón Play del tablero AR (/ar-dashboard),
  para conectar antes el Quest y su transmisión (replay_ar.bat).
Abrir http://localhost:8010. Ctrl+C cierra todo.
"""
import argparse
import glob
import json
import os
import random
import subprocess
import sys
import threading
import time
import urllib.request
import webbrowser

HERE = os.path.dirname(os.path.abspath(__file__))
os.environ.setdefault("LSLAPICFG", os.path.join(HERE, "lsl_api.cfg"))
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import pylsl  # noqa: E402  (después de LSLAPICFG)

FS = 250.0
# La grabación por defecto (Tests/Recordings/2026-11-12___16;38;51, piloto) se eliminó el 2 dic: --csv es obligatorio.
REC = None
# Sesión original (run 20261112_163914): baseline 2 → Go/NoGo pre 3 → scroll 30 → Go/NoGo post 3 min, sin pausas;
# el baseline empezó en el segundo 25.75 del RAW (RAW t = LSL ts − 21415.5 s).
PLAN, DUR, BASE_RAW = "0 bloque:baseline 120 bloque:gonogo_pre 300 bloque:scroll 2100 bloque:gonogo_post", "2280", 25.75
ORIGINAL = os.path.join(HERE, "runs", "20261112_163914_AuraLSL-20261112-15;59;04", "ventanas.csv")
URL = ""


def api(path, body=None):
    req = urllib.request.Request(URL + path, None if body is None else json.dumps(body).encode(),
                                 {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=10) as r:
        return json.load(r)


def mmss(s):
    return f"{int(s // 60):02d}:{s % 60:04.1f}"


# ---------- EEG: el CSV de Aura.exe como stream LSL en tiempo real ----------
class Stream(threading.Thread):
    def __init__(self, x, name, sid):
        super().__init__(daemon=True)
        self.x, self.i = x, 0
        self.out = pylsl.StreamOutlet(pylsl.StreamInfo(name, "EEG", 8, FS, pylsl.cf_float32, sid))

    def raw_t(self):
        return self.i / FS

    def run(self):
        t0 = time.perf_counter() - self.i / FS  # self.i > 0: empieza a mitad de la grabación (--esperar)
        while self.i < len(self.x):  # bloques de ~20 ms, como el emulador
            n = min(int((time.perf_counter() - t0) * FS), len(self.x)) - self.i
            if n > 0:
                self.out.push_chunk(self.x[self.i:self.i + n].tolist())
                self.i += n
            time.sleep(0.02)
        print(f"[replay] fin de la grabación (RAW {mmss(self.raw_t())}): el stream ya no manda muestras")


# ---------- teléfono Go/NoGo simulado ----------
def tel_ms():
    return time.perf_counter() * 1000


def sync():
    """Como gonogo.html: 10 idas y vueltas a /api/gng/sync, se queda con la más corta."""
    best = None
    for _ in range(10):
        a = tel_ms()
        t = api("/api/gng/sync", {})["t"]
        b = tel_ms()
        if best is None or b - a < best["ida_vuelta_ms"]:
            best = {"ida_vuelta_ms": b - a, "tel": (a + b) / 2, "desfase": t - (a + b) / 2000}
    return best


def tel_bloque(o):
    rng = random.Random(o["bloque"])
    t0 = tel_ms()
    api("/api/gng/bloque/sync", {"bloque": o["bloque"], "fase": "inicio", **sync(), "cuadro_ms": 16.7})
    ensayos = []
    for n, d in enumerate(o["secuencia"]):
        if int(d) == o["nogo"]:
            rt = rng.gauss(330, 50) if rng.random() < 0.3 else None  # comisión
        else:
            rt = None if rng.random() < 0.02 else max(150.0, rng.gauss(390, 70))  # omisión / acierto
        ensayos.append({"n": n, "t_on": t0 + o["prep_ms"] + n * o["soa_ms"], "rt": rt})
    time.sleep(max(0.0, (ensayos[-1]["t_on"] + o["soa_ms"] - tel_ms()) / 1000))  # lo que dura el bloque en el teléfono
    api("/api/gng/ensayos", {"bloque": o["bloque"], "ensayos": ensayos})  # un solo envío al final, como la app
    api("/api/gng/bloque/sync", {"bloque": o["bloque"], "fase": "fin", **sync()})


def telefono():
    """Escucha /api/gng/eventos (SSE) como la página /gng; cada 'inicio' corre un bloque en su propio hilo."""
    while True:
        try:
            with urllib.request.urlopen(URL + "/api/gng/eventos", timeout=60) as r:
                ev = None
                for line in r:
                    line = line.decode().rstrip("\n")
                    if line.startswith("event: "):
                        ev = line[7:]
                    elif line.startswith("data: ") and ev == "inicio":
                        o = json.loads(line[6:])
                        print(f"[teléfono simulado] bloque {o['tipo']} ({len(o['secuencia'])} ensayos, sintéticos)")
                        threading.Thread(target=tel_bloque, args=(o,), daemon=True).start()
        except OSError:
            time.sleep(1)  # servidor reiniciándose / timeout: reconecta como la página


# ---------- control de bloques ----------
def originales(plan, dur, base):
    """[(nombre, inicio RAW, fin RAW)] de la sesión original."""
    tok = plan.split()
    ts = [(float(t), m.split(":", 1)[1]) for t, m in zip(tok[::2], tok[1::2])]
    return [(n, base + t, base + (ts[i + 1][0] if i + 1 < len(ts) else float(dur))) for i, (t, n) in enumerate(ts)]


def grabacion(run):
    """eeg.csv + marcadores.csv de grabar_lsl.py → (x, plan, dur, [(nombre, inicio RAW, fin RAW)]). RAW 0 = primera
    muestra; las pausas entre bloques no entran al plan (el dashboard las pone solo, hasta el siguiente Continue)."""
    eeg = pd.read_csv(os.path.join(run, "eeg.csv"))
    t0 = eeg.ts_lsl.iloc[0]
    x = eeg[["Fp1", "F3", "Fz", "F4", "Cz", "Pz", "O1", "O2"]].to_numpy(np.float32)
    m = pd.read_csv(os.path.join(run, "marcadores.csv"))
    m = m[m.marcador.str.startswith("bloque:")]
    ts, fin = list(m.ts_lsl - t0), len(x) / FS
    blq = [(n[7:], a, ts[i + 1] if i + 1 < len(ts) else fin)
           for i, (n, a) in enumerate(zip(m.marcador, ts)) if n != "bloque:pausa"]
    plan, acum = [], 0
    for n, a, b in blq:
        plan.append(f"{acum} bloque:{n}")
        acum += round(b - a)
    return x, " ".join(plan), str(acum), blq


def control(st, blq, auto, lead):
    """Cada segundo: avisa en la consola qué bloque corría en la sesión original a este tiempo del RAW y, con --auto,
    pulsa Continue cuando el RAW llega al inicio original del bloque que espera (el baseline `lead` s antes, lo que
    tarda el pipeline en conectar; el cierre tras el último bloque, enseguida): así las pausas duran lo de la original."""
    ultimo, t_pipe = None, None
    while True:
        time.sleep(1)
        s, raw = api("/api/estado"), st.raw_t()
        orig = next((n for n, a, b in blq if a <= raw < b), "—")
        if orig != ultimo:
            print(f"[replay] RAW {mmss(raw)} · en la sesión original empieza: {orig}")
            ultimo = orig
        if s["elapsed"] is not None and t_pipe is None:
            t_pipe = raw - s["elapsed"]
            print(f"[replay] baseline en RAW {mmss(t_pipe)} (original {mmss(blq[0][1])}, "
                  f"diferencia {t_pipe - blq[0][1]:+.1f} s)")
        elif s["elapsed"] is None:
            t_pipe = None
        i = s["blk"]["i"]
        if auto and s["btn"]["next"] and (i >= len(blq) or raw >= blq[i][1] - (lead if i == 0 else 0)):
            api("/api/bloque/siguiente", {})
            print(f"[replay] Continue (auto) en RAW {mmss(raw)}")


def validas(run_dir):
    v = pd.read_csv(os.path.join(run_dir, "ventanas.csv"))["valida"]
    return f"{100 * v.mean():.1f} % ({int(v.sum())}/{len(v)} ventanas)"


def main():
    global URL
    p = argparse.ArgumentParser(description="Replay en tiempo real de un AURA_RAW en el dashboard")
    p.add_argument("--csv", default=REC, help="AURA_RAW de Aura.exe (o --grabacion)")
    p.add_argument("--grabacion", help="carpeta runs/<…_grabacion_PXX> de grabar_lsl.py (eeg.csv + marcadores.csv) o el código (P01)")
    p.add_argument("--plan", default=PLAN)
    p.add_argument("--dur", default=DUR)
    p.add_argument("--baseline-raw", type=float, default=BASE_RAW, help="s del RAW en que empezó el baseline original")
    p.add_argument("--original", default="",  # el run por defecto (20261112_163914, piloto) se borró el 2 dic
                   help="carpeta runs/ de la sesión en vivo, para comparar las ventanas válidas al final")
    p.add_argument("--codigo")
    p.add_argument("--port", type=int, default=8010)
    p.add_argument("--db", default=os.path.join(HERE, "data", "replay.db"))
    p.add_argument("--auto", action="store_true", help="Continue automático con los tiempos originales")
    p.add_argument("--sin-telefono", action="store_true",
                   help="sin teléfono simulado: la tarea la hace un teléfono (o navegador) real abierto en /gng")
    # Medido el 18 nov: de Continue a la línea "Pipeline" pasan ~13 s (conducta 1.5 s + búsqueda del stream + arranque).
    p.add_argument("--lead", type=float, default=13.0, help="--auto: s antes del baseline original en que se pulsa")
    p.add_argument("--calibracion", choices=("baseline", "scroll"), default="baseline", help="Zα: v1 baseline / v2 scroll")
    p.add_argument("--lan", action="store_true", help="tablero abierto a la red (Quest / teléfono reales, PLAN_AR_QUEST.md)")
    p.add_argument("--esperar", action="store_true", help="el EEG empieza con el Play del tablero AR, no al arrancar")
    a = p.parse_args()
    URL = f"http://127.0.0.1:{a.port}"

    if not (a.csv or a.grabacion):
        p.error("falta --csv o --grabacion")
    print(f"[replay] leyendo {os.path.basename(a.grabacion or a.csv)}…")
    if a.grabacion and not os.path.isdir(a.grabacion):  # 7 dic: --grabacion P01 = la grabación más grande de ese código
        cand = glob.glob(os.path.join(HERE, "runs", f"*_grabacion_{a.grabacion}"))  # (hay intentos cortos con el mismo)
        if not cand:
            p.error(f"no hay runs/*_grabacion_{a.grabacion}")
        a.grabacion = max(cand, key=lambda d: os.path.getsize(os.path.join(d, "eeg.csv")))
    if a.grabacion:
        x, a.plan, a.dur, blq = grabacion(a.grabacion)
        cod = json.load(open(os.path.join(a.grabacion, "info.json"), encoding="utf-8")).get("codigo", "")
        a.codigo = a.codigo or f"REPLAY_{cod}"
        print(f"[replay] plan {a.plan} · {a.dur} s")
    else:
        x = pd.read_csv(a.csv, skiprows=[1], usecols=range(1, 9)).dropna().to_numpy(np.float32)  # última línea truncada
        blq = originales(a.plan, a.dur, a.baseline_raw)
    a.codigo = a.codigo or "REPLAY1638"
    print(f"[replay] {len(x) / FS / 60:.1f} min · bloques originales (RAW): "
          + " → ".join(f"{n} {mmss(s)}" for n, s, _ in blq) + f" → fin {mmss(blq[-1][2])}")

    # La salida del servidor (una línea por petición) va a un archivo: en la consola quedan solo las líneas [replay];
    # lo que hacen el pipeline y el semáforo se ve en el Log del dashboard.
    log = open(os.path.join(os.path.dirname(a.db), "replay_servidor.log"), "w", encoding="utf-8")
    srv = subprocess.Popen([sys.executable, "-u", "sesion_aura_web.py", "--port", str(a.port), "--db", a.db, *(["--lan"] if a.lan else []),
                            *(["--replay", a.codigo] if a.esperar else [])], cwd=HERE,
                           stdout=log, stderr=subprocess.STDOUT, env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    for _ in range(60):
        try:
            api("/api/estado")
            break
        except OSError:
            time.sleep(0.5)
    else:
        sys.exit("[replay] el dashboard no arrancó")
    for u in api("/api/estado")["ar"]["urls"]:
        print(f"[replay] Visor AR (Quest): {u}")

    name, sid = "AURA_REPLAY", f"AuraLSL-replay-{time.strftime('%H%M%S')}"
    st = Stream(x, name, sid)  # el outlet ya existe: la grabación de la sesión lo encuentra aunque no mande muestras
    if not a.esperar:
        st.start()  # RAW 0: desde aquí corre en tiempo real
        api("/api/semaforo/iniciar", {"name": name, "sid": sid})
    if not a.sin_telefono:
        threading.Thread(target=telefono, daemon=True).start()
    time.sleep(1)  # el teléfono simulado ya conectado (Start session lo pide para los bloques Go/NoGo)
    err = api("/api/sesion/iniciar", {"name": name, "sid": sid, "iaf": "10", "per": "420", "dur": a.dur,
                                      "plan": a.plan, "codigo": a.codigo, "cal": a.calibracion})["error"]
    if err:
        sys.exit(f"[replay] {err}")
    print(f"[replay] dashboard: {URL.replace('127.0.0.1', 'localhost')} · sesión {a.codigo} lista · "
          + ("Continue automático" if a.auto else f"pulsa Continue para el baseline (original en RAW {mmss(blq[0][1])})"))
    if a.esperar:
        print(f"[replay] esperando Play en {URL.replace('127.0.0.1', 'localhost')}/ar-dashboard "
              "(conecta antes el Quest y su transmisión)")
        webbrowser.open(URL.replace("127.0.0.1", "localhost") + "/ar-dashboard")
        while not api("/api/estado")["replay"]["play"]:
            if srv.poll() is not None:
                sys.exit("[replay] el dashboard se cerró")
            time.sleep(0.5)
        # 7 dic: el EEG arranca solo cuando el pipeline ya está conectado, en la muestra del baseline original. Antes
        # salía `lead` + 2 s antes y el pipeline (lanzado con el Continue) tardaba 10–25 s en conectar según la carga
        # de la PC: empezaba a recibir en un punto distinto en cada corrida y, en P01 (O2 ruidoso en el baseline), el
        # b del EOG de O2 iba de −0.2 a −3.9 → 50 % de ventanas válidas y ninguna activación. Así el replay en vivo
        # procesa lo mismo que el offline desde el bloque:baseline (act_offline / replay_eog vivo_iaf).
        api("/api/bloque/siguiente", {})  # Continue del baseline: lanza el pipeline (todavía sin EEG)
        while api("/api/estado")["elapsed"] is None:  # el baseline empieza cuando el pipeline imprime "Pipeline:"
            if srv.poll() is not None:
                sys.exit("[replay] el dashboard se cerró")
            time.sleep(0.2)
        time.sleep(1.0)  # el inlet ya abrió la conexión: no se pierde la primera muestra
        st.i = int(round(blq[0][1] * FS))
        st.start()
        api("/api/semaforo/iniciar", {"name": name, "sid": sid})
        print(f"[replay] Play: el EEG corre desde RAW {mmss(st.raw_t())}")
    threading.Thread(target=control, args=(st, blq, a.auto, a.lead), daemon=True).start()

    hecho = None
    try:
        while srv.poll() is None:
            time.sleep(2)
            s = api("/api/estado")
            if s["run_dir"] and "pipeline" not in s["running"] and s["btn"]["start"] and s["run_dir"] != hecho:
                hecho = s["run_dir"]
                orig = validas(a.original) if os.path.exists(os.path.join(a.original, "ventanas.csv")) else "—"
                print(f"[replay] pipeline terminado · ventanas válidas: replay {validas(hecho)} · "
                      f"original en vivo {orig}\n[replay] {hecho} · Ctrl+C para cerrar")
    except KeyboardInterrupt:
        pass
    finally:
        for ruta in ("/api/abortar", "/api/semaforo/detener"):  # que no queden el pipeline ni el semáforo huérfanos
            try:
                api(ruta, {})
            except OSError:
                pass
        srv.terminate()


if __name__ == "__main__":
    main()
