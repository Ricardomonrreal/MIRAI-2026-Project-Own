"""Chequeo de la calibración v2 de Z_α (3 dic): NaN hasta terminar los primeros 3 min del scroll, μ del scroll en vez
de la del baseline, base móvil que sigue un cambio lento y no aprende de un episodio. python test_calibracion.py"""
import math

import numpy as np

import calibration as cal

F = np.arange(1.0, 31.0, 0.5)
rng = np.random.default_rng(0)


def o(alpha_db, theta_db=None):
    """Ventana válida con alfa y theta periódicas planas (dB) en todas las frecuencias."""
    theta_db = 1 + rng.normal(0, 0.5) if theta_db is None else theta_db
    return {"f": F, "theta_ok": True, "alpha_ok": True, "theta_flat": np.full(F.size, theta_db / 10),
            "alpha_flat": np.full(F.size, alpha_db / 10), "post_psd": np.exp(-((F - 10) ** 2)), "alpha_exp": 1.0}


def session(modo):
    c = cal.Calibration(0.0, 4.0, modo=modo)
    c.marker(0.0, "bloque:baseline")
    t, z = 0.0, []
    for t in range(1, 121):  # baseline en reposo: alfa alta (5 dB)
        c.update(float(t), o(5 + rng.normal(0, 1.0)))
    assert c.state == "congelada"
    c.marker(121.0, "bloque:scroll")
    for t in range(121, 1500):  # scroll: alfa baja (2 dB), con un episodio de 40 s a 4 dB y una deriva lenta al final
        a = 2 + rng.normal(0, 1.0) + (3 if 700 <= t < 740 else 0) + (1.0 * (t - 1000) / 500 if t >= 1000 else 0)
        z.append((t, c.update(float(t), o(a))["alpha"]))
    return c, z


c1, z1 = session("baseline")
c2, z2 = session("scroll")
assert "alpha_scroll" not in c1.params
zs = lambda z, a, b: [v for t, v in z if a <= t < b]
assert np.mean(zs(z1, 300, 700)) < -1.5, "v1: el scroll queda muy por debajo del baseline"
assert all(math.isnan(v) for v in zs(z2, 121, 300)), "v2: NaN durante los primeros 3 min del scroll"
assert abs(c2.params["alpha_scroll"]["mu"] - 2) < 0.3 and abs(c2.params["alpha"]["mu"] - 5) < 0.3
assert abs(np.mean(zs(z2, 320, 700))) < 0.7, "v2: Z_α centrada en el scroll"
assert max(zs(z2, 715, 740)) >= 1.5, "v2: el episodio sí se detecta"
assert np.mean(zs(z2, 1400, 1500)) < 1.5, "v2: la base móvil sigue la deriva lenta"
assert c2.aviso and c2.aviso.startswith("CALIBRACIÓN EN EL SCROLL")
print("test_calibracion OK")
