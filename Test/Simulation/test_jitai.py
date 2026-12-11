"""Chequeo de la escalera AR (7 dic): N1 por Z_α; N2 = pausa restaurativa por Z_α sostenida o N1 repetido (sin
tarjeta); nada durante la pausa ni los bloques gonogo_* (30 nov). python test_jitai.py"""
import jitai

HI, LO, OK = {"theta": 0.0, "alpha": 2.0}, {"theta": 0.0, "alpha": 0.0}, {"theta": True, "alpha": True}


def run(j, t0, t1, z=HI, ok=OK, q=False):
    return [e for t in range(t0, t1) for e in j.window(float(t), z, ok, q)]


def on(ev, lvl):
    return [e[0] for e in ev if e[1] == lvl and e[2] == "on"]


# Z_α alta sostenida: N1 a los 5 s, N2 (pausa) a los 60 s, desplaza a N1, dura 120 s y en su refractario no hay nada.
j = jitai.Jitai()
ev = run(j, 0, 300)
assert on(ev, 1) == [4.0] and on(ev, 2) == [59.0], ev
assert any(e[1] == 1 and "nivel 2" in e[3] for e in ev), "N2 desplaza a N1"
assert [e[:2] for e in ev if e[2] == "off" and e[1] == 2] == [(179.0, 2)], "la pausa termina a los 120 s"
assert {e[1] for e in ev} <= {1, 2}, "solo hay dos niveles"

# N1 repetido: dos episodios cortos en menos de 5 min → el segundo es la pausa N2.
j = jitai.Jitai()
ev = run(j, 0, 10) + run(j, 10, 80, LO) + run(j, 80, 90)
assert on(ev, 1) == [4.0] and on(ev, 2) == [84.0], ev

# Salir antes: ar:salir apaga la pausa; las respuestas de la tarjeta ya no existen.
j = jitai.Jitai()
run(j, 0, 61)
assert j.behavior(61.0, "ar:continuar") == [] and j.behavior(61.0, "ar:pausa") == [] and j.active == 2
assert j.behavior(70.0, "ar:salir")[0][3] == "salió de la pausa antes" and j.active is None
assert j.behavior(71.0, "ar:salir") == [], "sin pausa activa, salir no hace nada"
ev = run(j, 72, 358)
assert on(ev, 1) == [] and on(ev, 2) == [], "refractario de 5 min desde la activación (59 s)"

# Máximo 3 pausas por sesión.
j = jitai.Jitai()
ev = run(j, 0, 2000)
assert len(on(ev, 2)) == 3, on(ev, 2)

# Calidad: con el bloqueo activo no se activa nada; las ventanas inválidas mantienen el contador hasta 5 s.
j = jitai.Jitai()
assert run(j, 0, 30, q=True) == []
ev = run(j, 30, 33) + run(j, 33, 36, ok={"theta": True, "alpha": False}) + run(j, 36, 38)
assert on(ev, 1) == [37.0], ev  # 5 válidas: 30, 31, 32, 36, 37 (las 3 inválidas no reinician)

# Bloques Go/NoGo (30 nov): se apaga lo activo y no se evalúa nada hasta el siguiente bloque.
j = jitai.Jitai()
run(j, 0, 10)
off = j.block(10.0, "gonogo_pre")
assert off and off[0][2] == "off", "al entrar al Go/NoGo se apaga la intervención activa"
assert run(j, 11, 80) == [], "nada durante el Go/NoGo"
j.block(80.0, "scroll")
assert on(run(j, 81, 95), 1) == [85.0], "N1 vuelve en el scroll, contando desde cero"
print("test_jitai OK")
