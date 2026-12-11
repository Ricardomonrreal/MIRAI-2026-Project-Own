"""
revisar_ar.py — Fase 3 de PLAN_AR_QUEST.md: revisa la parte AR de una corrida con el Quest (3 dic, MIRAI 2026).

Lee runs/<corrida>/eventos.csv y, para cada intervención que encendió el JITAI (jitai · nivel:n:on), busca el aviso
del Quest de que la dibujó (conducta · ar:mostrado:n). Latencia = ts(mostrado) − ts(nivel:on), los dos en el reloj LSL
de la PC: incluye el pipeline (fin de la ventana → decisión), el tablero, la red y el dibujo en el visor.
También cuenta cómo terminó cada pausa N2 (completa o salir; 7 dic: sin tarjeta, la pausa pasó de N3 a N2) y las
desconexiones del Quest (ar:desconectado).

PASA si todas las intervenciones se mostraron y la latencia p95 es < 1 s.
Uso: python revisar_ar.py runs/<corrida>        (sin argumento: la corrida más reciente)
"""
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

LAT_MAX_MS = 1000.0
VENTANA_S = 10.0  # un mostrado que llega más de 10 s después ya no cuenta como de esa intervención


def revisar(ev):
    """ev: DataFrame de eventos.csv (ts, fuente, evento). Devuelve un dict con el resumen."""
    ev = ev.sort_values("ts").reset_index(drop=True)
    ev["evento"] = ev["evento"].astype(str)
    jit = ev[ev.fuente == "jitai"]
    con = ev[ev.fuente == "conducta"]
    ons = [(r.ts, int(m.group(1))) for r in jit.itertuples() if (m := re.match(r"nivel:(\d):on", r.evento))]
    offs = [(r.ts, int(m.group(1))) for r in jit.itertuples() if (m := re.match(r"nivel:(\d):off", r.evento))]
    mostr = [(r.ts, int(r.evento.rsplit(":", 1)[1])) for r in con.itertuples() if r.evento.startswith("ar:mostrado:")]
    usados, lat, faltan = set(), [], []
    for t, n in ons:
        i = next((i for i, (tm, nm) in enumerate(mostr)
                  if i not in usados and nm == n and t - 0.5 <= tm <= t + VENTANA_S), None)
        if i is None:
            faltan.append((t, n))
        else:
            usados.add(i)
            lat.append((mostr[i][0] - t) * 1000)
    resp = {}
    for t, n in ons:
        if n != 2:
            continue
        fin = next((to for to, no in offs if no == n and to >= t), np.inf)
        r = con[(con.ts >= t) & (con.ts <= fin) & (con.evento == "ar:salir")]
        clave = "salir" if len(r) else "completa"
        resp.setdefault(n, {}).setdefault(clave, 0)
        resp[n][clave] += 1
    lat = np.array(lat)
    p95 = float(np.percentile(lat, 95)) if len(lat) else None
    return {"intervenciones": {n: sum(1 for _, x in ons if x == n) for n in (1, 2)},
            "faltan": faltan, "lat_ms": lat, "p95": p95,
            "respuestas": resp,
            "desconexiones": int((con.evento == "ar:desconectado").sum()),
            "pasa": not faltan and (p95 is None or p95 < LAT_MAX_MS)}


def main():
    if len(sys.argv) > 1:
        run = Path(sys.argv[1])
    else:
        run = max((p for p in (Path(__file__).parent / "runs").iterdir() if (p / "eventos.csv").exists()),
                  key=lambda p: (p / "eventos.csv").stat().st_mtime)
    r = revisar(pd.read_csv(run / "eventos.csv"))
    iv = r["intervenciones"]
    print(f"Corrida: {run.name}")
    print(f"Intervenciones: N1 {iv[1]} · N2 {iv[2]}")
    if len(r["lat_ms"]):
        L = r["lat_ms"]
        print(f"Latencia decisión → Quest: mediana {np.median(L):.0f} ms · p95 {r['p95']:.0f} ms · "
              f"máx {L.max():.0f} ms (n {len(L)})")
    for t, n in r["faltan"]:
        print(f"  SIN MOSTRAR: N{n} encendido en ts {t:.1f}")
    for n, d in sorted(r["respuestas"].items()):
        print(f"Respuestas N{n}: " + " · ".join(f"{k} {v}" for k, v in d.items()))
    print(f"Desconexiones del Quest: {r['desconexiones']}")
    if not sum(iv.values()):
        print("Sin intervenciones del JITAI: no hay nada que revisar del AR.")
    print("PASA" if r["pasa"] else "NO PASA")
    sys.exit(0 if r["pasa"] else 1)


if __name__ == "__main__":
    main()
