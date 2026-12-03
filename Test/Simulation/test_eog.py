"""Chequeo de EogRegression (26 nov): parpadeo sintético con topografía conocida, tras el CAR.

Uso: python test_eog.py  → 'ok' si recupera la corrección (residual < 25 µV frente a ~50 µV de parpadeo) y si no
ajusta cuando un canal bueno pasa EOG_GUARD_UV en todos los bloques.
"""
import numpy as np
import realtime_pipeline as rp

fs = hop = 250
rng = np.random.default_rng(1)
n = int(70 * fs)
eeg = rng.normal(0, 5, (n, 8))
blink = np.zeros(n); blink[::300] = 1
blink = np.convolve(blink, np.hanning(40), "same") * -200
x = eeg + np.outer(blink, [1, .3, .3, .3, .2, .1, .05, .05])
car = lambda v: v - v[:, 1:].mean(1, keepdims=True)  # noqa: E731  (CAR sin Fp1, como el pipeline)
x = car(x)
e = rp.EogRegression(fs, hop, list(range(8)), -1.0)  # parpadeo negativo en Fp1, como Aura real
for k in range(6 * fs, n + 1, hop):
    y, _ = e(x[k - 6 * fs:k])
assert e.b is not None and e.b[0] == 0 and abs(e.b[1:].sum()) < 0.05, e.b  # Σ b ≈ 0 en el espacio del CAR (exacto solo con regresión)
res = y - car(eeg[k - 6 * fs:k])
assert np.ptp(res[:, 1:], 0).max() < 25, np.ptp(res, 0)
assert e.metodo == "mediana de parpadeos" and e.n_blinks >= 50, (e.metodo, e.n_blinks)

# 27 nov (caso P09): ruido propio de Fp1 a 1–4 Hz diluye la regresión; la mediana recupera b ≈ topografía real
xn = x.copy()
xn[:, 0] += np.convolve(rng.normal(0, 40, n), np.hanning(100) / np.hanning(100).sum() * 10, "same")
e3 = rp.EogRegression(fs, hop, list(range(8)), -1.0)
for k in range(6 * fs, n + 1, hop):
    e3(xn[k - 6 * fs:k])
true_b = car(np.outer(np.ones(1), [1, .3, .3, .3, .2, .1, .05, .05]))[0]
true_b = true_b / true_b[0]
true_b[0] = 0
y3 = xn[-60 * fs:] - xn[-60 * fs:].mean(0)
reg = y3.T @ y3[:, 0] / np.sum(y3[:, 0] ** 2)  # lo que daba la regresión del 26 nov
err_med, err_reg = np.abs(e3.b - true_b)[1:].max(), np.abs(reg - true_b)[1:].max()
assert err_med < 0.04 and err_med < 0.5 * err_reg, (e3.b.round(3), reg.round(3), true_b.round(3))

# 30 nov (caso P10): pocos parpadeos (6 en 70 s) y picos chicos solo en Fp1 (~40 µV). Sin el piso de
# EOG_MIN_PROM_UV el umbral relativo los tomaba como parpadeos y el b de O2 se iba a 0.
few = np.zeros(n); few[np.arange(6) * 11 * fs + 2 * fs] = 1
few = np.convolve(few, np.hanning(40), "same") * -200
bump = np.zeros(n); bump[np.arange(fs, n - fs, int(1.3 * fs))] = 1
bump = np.convolve(bump, np.hanning(40), "same") * -40
x4 = car(eeg + np.outer(few, [1, .3, .3, .3, .2, .1, .05, .05]) + np.outer(bump, [1, 0, 0, 0, 0, 0, 0, 0]))
e4 = rp.EogRegression(fs, hop, list(range(8)), -1.0)
for k in range(6 * fs, n + 1, hop):
    e4(x4[k - 6 * fs:k])
assert e4.metodo == "mediana de parpadeos" and e4.n_blinks >= 5, (e4.metodo, e4.n_blinks)
assert np.abs(e4.b - true_b)[1:].max() < 0.04, (e4.b.round(3), true_b.round(3))

e2 = rp.EogRegression(fs, hop, list(range(8)))
x[:, 3] += np.where(np.arange(n) % fs < fs // 2, 5000, 0)  # F3 salta 5 mV en cada bloque de 1 s
assert not any(e2(x[k - 6 * fs:k])[1] for k in range(6 * fs, n + 1, hop)) and e2.b is None
print("ok")
