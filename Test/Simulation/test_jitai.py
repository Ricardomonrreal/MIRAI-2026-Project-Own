"""Chequeo (30 nov): en los bloques gonogo_* el JITAI no evalúa nada y apaga lo activo. python test_jitai.py"""
import jitai

hi, ok = {"theta": 2.0, "alpha": 2.0}, {"theta": True, "alpha": True}
j = jitai.Jitai()
ev = [e for t in range(10) for e in j.window(float(t), hi, ok)]
assert any(e[1] == 1 and e[2] == "on" for e in ev), "N1 debía activarse en el scroll"

off = j.block(10.0, "gonogo_pre")
assert off and off[0][2] == "off", "al entrar al Go/NoGo se apaga la intervención activa"
ev = [e for t in range(11, 60) for e in j.window(float(t), hi, ok)]  # 49 s de Zθ alto: antes daba N3
ev += j.behavior(30.0, "nogo:error") + j.behavior(31.0, "nogo:error")
assert ev == [], f"nada durante el Go/NoGo: {ev}"

j.block(60.0, "scroll")
ev = [e for t in range(61, 95) for e in j.window(float(t), hi, ok)]
assert any(e[1] == 3 and e[2] == "on" for e in ev), "N3 vuelve en el scroll, contando desde cero"
assert [e for e in ev if e[1] == 3][0][0] >= 90, "la persistencia no arrastra lo del Go/NoGo"
print("test_jitai OK")
