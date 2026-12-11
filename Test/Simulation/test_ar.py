"""Chequeo del canal del visor AR (3 dic, PLAN_AR_QUEST.md · Fase 1): las líneas >>> NIVEL del pipeline llegan al
Quest, las respuestas reales mandan marcador y las de prueba no, y la clave del Quest solo abre sus rutas.
python test_ar.py"""
import json
import queue

import sesion_aura_web as w

S, marcas = w.S, []
S.marker = marcas.append
q = queue.Queue()
S.ar_subs.append(q)


def evento():
    kind, data = q.get_nowait().strip().split("\n")
    return kind[7:], json.loads(data[6:])


# 1. Pipeline → Quest
S.on_line("pipeline", ">>> NIVEL 1 ON · cue de conciencia · Z_α ≥ 1.5 durante 5 s")
k, d = evento()
assert k == "nivel" and d["nivel"] == 1 and d["estado"] == "on" and not d["prueba"] and S.ar_activo == 1, d
S.on_line("pipeline", ">>> NIVEL 1 OFF · cue de conciencia · Z_α < 1.0")
assert evento()[1]["estado"] == "off" and S.ar_activo is None

c = w.app.test_client()
# 2. Respuestas reales: marcador (mostrado con su nivel)
assert c.post("/api/ar/respuesta", json={"respuesta": "mostrado", "nivel": 1, "id": 1}).json["ok"]
assert c.post("/api/ar/respuesta", json={"respuesta": "salir", "id": 3}).json["ok"]
assert marcas == ["ar:mostrado:1", "ar:salir"], marcas
assert c.post("/api/ar/respuesta", json={"respuesta": "continuar"}).status_code == 400  # 7 dic: sin tarjeta
assert c.post("/api/ar/respuesta", json={"respuesta": "mostrado"}).status_code == 400
assert c.post("/api/ar/respuesta", json={"respuesta": "otra"}).status_code == 400

# 3. Prueba: sin marcadores; salir apaga la pausa N2 de prueba; ya no hay nivel 3
assert c.post("/api/ar/prueba", json={"nivel": 3}).status_code == 400
assert c.post("/api/ar/prueba", json={"nivel": 2}).json["error"] is None
k, d = evento()
assert d["nivel"] == 2 and d["prueba"]
assert c.post("/api/ar/respuesta", json={"respuesta": "salir", "id": d["id"]}).json["ok"]
assert evento()[1]["estado"] == "off" and S.ar_activo is None
assert marcas == ["ar:mostrado:1", "ar:salir"], "una respuesta de prueba mandó marcador"
S.running = lambda: ["pipeline"]
assert "only before" in c.post("/api/ar/prueba", json={"nivel": 1}).json["error"]

# 4. Clave del Quest: solo /ar y /api/ar/… (no el tablero ni el botón de prueba)
w.TOKEN, w.QUEST = "tok", "qwe234"
cl, env = w.app.test_client(), {"REMOTE_ADDR": "10.0.0.5"}
assert cl.get("/qwe234", environ_base=env).status_code == 302
assert cl.get("/ar", environ_base=env).status_code == 200
assert cl.post("/api/ar/respuesta", json={"respuesta": "salir"}, environ_base=env).status_code == 200
assert cl.post("/api/ar/prueba", json={"nivel": 1}, environ_base=env).status_code == 403
assert cl.get("/", environ_base=env).status_code == 403
assert w.app.test_client().get("/ar", environ_base=env).status_code == 403  # sin la clave

# 5. Certificado del HTTPS del Quest: se reutiliza con las mismas IPs y se rehace si cambia la IP
import os
import tempfile

with tempfile.TemporaryDirectory() as d:
    cert, _ = w.certificado(["192.168.1.50"], d)
    t0 = open(cert, "rb").read()
    assert open(w.certificado(["192.168.1.50"], d)[0], "rb").read() == t0
    assert open(w.certificado(["192.168.1.77"], d)[0], "rb").read() != t0
    assert os.path.exists(os.path.join(d, "key.pem"))
print("test_ar OK")

# 6. revisar_ar.py: cada nivel encendido con su mostrado, latencia y respuestas
import pandas as pd

import revisar_ar

ev = pd.DataFrame([(100.0, "jitai", "nivel:1:on (x)"), (100.4, "conducta", "ar:mostrado:1"),
                   (110.0, "jitai", "nivel:1:off (x)"), (200.0, "jitai", "nivel:2:on (x)"),
                   (200.3, "conducta", "ar:mostrado:2"), (320.0, "jitai", "nivel:2:off (x)"),
                   (330.0, "jitai", "nivel:2:on (x)"), (330.2, "conducta", "ar:mostrado:2"),
                   (340.0, "conducta", "ar:salir"), (340.1, "jitai", "nivel:2:off (x)"),
                   (400.0, "jitai", "nivel:1:on (x)"), (500.0, "conducta", "ar:desconectado")],
                  columns=["ts", "fuente", "evento"])
r = revisar_ar.revisar(ev)
assert r["intervenciones"] == {1: 2, 2: 2} and r["faltan"] == [(400.0, 1)] and not r["pasa"], r
assert r["respuestas"] == {2: {"completa": 1, "salir": 1}} and r["desconexiones"] == 1, r
assert round(max(r["lat_ms"])) == 400
assert revisar_ar.revisar(ev[ev.ts < 400])["pasa"]
print("test_ar (revisar_ar) OK")

# 7. Tablero AR (4 dic): el espejo recibe los niveles sin contar como Quest; ar_hist guarda mostrado, respuesta y fin
qe = queue.Queue()
S.ar_espejo.append(qe)
S.ar_activo, n_quest = None, len(S.ar_subs)
i = S.ar_emit(2, "on", "Z_α alta")
assert '"nivel": 2' in qe.get_nowait() and len(S.ar_subs) == n_quest
assert c.post("/api/ar/respuesta", json={"respuesta": "mostrado", "nivel": 2, "id": i}).json["ok"]
assert c.post("/api/ar/respuesta", json={"respuesta": "salir", "id": i}).json["ok"]
assert "respuesta" in qe.get_nowait()  # mostrado
S.ar_emit(2, "off", "salió de la pausa antes")
h = S.ar_hist[-1]
assert h["lat"] is not None and h["resp"] == "salir" and h["fin"] == "salió de la pausa antes" and h["dur"] is not None, h
assert S.snapshot()["ar"]["hist"][-1]["id"] == i
print("test_ar (tablero AR) OK")

# 8. Replay con Play (7 dic): mientras espera, Continue no se puede; Play una sola vez y libera Continue
S.idx, S.bt, S.running = 0, [None], lambda: []  # sin procesos (el § 3 dejó "pipeline")
S.replay = {"codigo": "REPLAY_T", "play": False}
assert not S.can_next() and S.snapshot()["replay"]["play"] is False
assert c.post("/api/replay/play").json["error"] is None and S.replay["play"] and S.can_next()
assert c.post("/api/replay/play").json["error"]  # segundo Play: error
S.replay = None
assert c.post("/api/replay/play").json["error"]  # sin replay: error
print("test_ar (replay Play) OK")
