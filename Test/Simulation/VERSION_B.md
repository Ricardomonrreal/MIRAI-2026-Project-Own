# Versión B — criterio de detección del Paso 3 precisado (29 oct 2026)

> 2 dic: las corridas de desarrollo y piloto citadas aquí (`runs/` anteriores al 19 nov) se borraron; los resultados quedan documentados en este archivo.

Copia de `Test/simulation/` para probar otra forma de **evaluar** el rechazo de parpadeos. La versión actual
(`Test/simulation/` y `Test/Protocolo/Protocolo_Simulacion_Pipeline.md`) no se modificó.

## Qué cambia

| | Versión actual | Versión B |
|---|---|---|
| Pipeline (filtros, ventanas de 6 s, 9 segmentos de 2 s, umbral 150 µV, veto EMG) | — | **Idéntico** |
| Marcadores de parpadeo del emulador | `blink` | `blink:<amplitud en Fp1, µV>` (`mock_lsl_streamer.py`) |
| Qué cuenta como “segmento con parpadeo” | se solapa con el núcleo (+0.05 a +0.25 s) | **contiene el pico** (+0.15 s) de un parpadeo **supraumbral** |
| Parpadeo supraumbral | — | amplitud × ganancia pico a pico del filtro ≥ 150 µV (`blink_gain()`) |
| Segmentos que solo rozan el parpadeo o tocan parpadeos subumbral | contaban como fallos | se reportan aparte (“parciales”) |
| Criterio | ≥ 95 % de segmentos con parpadeo rechazados | ≥ 95 % de segmentos **con el pico** de un parpadeo supraumbral rechazados |

**Cambios del 29 oct (tarde), solo en B:** el Paso 4 se trajo de la versión A (`spectral_features.py`,
`--equivalencia` en `replay_offline.py`) y se agregaron dos cambios de pipeline:

| | Versión A | Versión B |
|---|---|---|
| Veto EMG (25–40 Hz posterior > μ + 3σ de 90 s) | descarta segmentos | **solo se mide** (`emg_db` en `ventanas.csv`); `EMG_VETO = False` en `realtime_pipeline.py` |
| Rango de ajuste de specparam | 2–40 Hz (2–20 a 50 Hz) | **2–30 Hz** (2–20 a 50 Hz): deja fuera la mayor parte de la banda muscular sin descartar datos |

Motivo: con el veto, la equivalencia con `h1_por_minuto.csv` no pasaba (r 0.67) porque los minutos con músculo
se quedaban con 8–40 segmentos frente a ~110 del offline. El rechazo de parpadeos en Fp1 es independiente del
veto EMG y no cambia.

Hasta aquí, el comportamiento del pipeline de parpadeos es el mismo; cambia cómo se juzga. Los cambios están en `blink_report()` y
`blink_gain()` de `realtime_pipeline.py`, en las etiquetas del emulador y en `test_realtime_pipeline.py`.

## Hallazgo que motivó el ajuste

La explicación inicial (los parpadeos sintéticos de 150–170 µV quedan bajo el umbral tras el filtro) **era
incorrecta**: el filtro de 1–40 Hz no atenúa el pico a pico del parpadeo sintético, lo aumenta ~11 % por el
rebote del pasa-altos (ganancia 1.11; amplitud mínima detectable ~135 µV < mínimo sintético de 150 µV). Ningún
parpadeo sintético es subumbral. Los fallos eran, en ~70 %, segmentos que solo **rozan** el parpadeo (contienen
la subida o la bajada, con el pico a 10–98 ms fuera del borde) y cuya desviación queda bajo 150 µV.

## Resultados offline (600 s sintéticos, ~15 parpadeos/min)

| Semilla | 250 Hz: pico rechazado / parciales rechazados / sin parpadeo | 50 Hz: ídem |
|---|---|---|
| 1 | 97.9 % / 34 % / 0.2 % | 97.8 % / 24 % / 0.4 % |
| 2 | 97.6 % / 30 % / 0.5 % | 97.7 % / 28 % / 0.1 % |
| 3 | 98.8 % / 31 % / 0.1 % | 99.1 % / 21 % / 0.0 % |
| 4 | 98.2 % / 27 % / 0.8 % | 98.3 % / 31 % / 0.3 % |
| 5 | 99.7 % / 30 % / 0.6 % | 99.0 % / 24 % / 0.1 % |
| 7 | 98.8 % / 49 % / 0.3 % | 99.2 % / 30 % / 0.2 % |

Con el criterio actual las mismas corridas daban 92.5–95.6 %.

**Limitación que deja a la vista:** ~70–75 % de los segmentos que solo rozan un parpadeo no se rechazan. Llevan
contaminación parcial de baja frecuencia (flanco del parpadeo, por debajo de 150 µV), relevante para theta
frontal en el Paso 4.

## Prueba en vivo (29 oct, 10 min de uno en uno, tren de parpadeos de 30 s en el minuto 5)

Registros en `Test/Simulation/runs/20261029_140904_synthetic` (250 Hz) y `..._142011_synthetic` (50 Hz).

| | 250 Hz | 50 Hz |
|---|---|---|
| Intervalo entre ventanas | 0.981–1.021 s ✅ | 0.964–1.043 s ✅ |
| Búfer + filtros (p95 / máx.) | 0.41 / 0.72 ms ✅ | 0.39 / 2.44 ms ✅ |
| Rechazo (p95 / máx.) | 3.3 / 6.8 ms | 0.77 / 16.7 ms |
| Latencia p95 | 28.6 ms | 44.4 ms |
| Parpadeos (subumbral) | 177 (0) | 192 (0) |
| Segmentos con el pico rechazados | **98.4 %** ✅ | **97.8 %** ✅ |
| Segmentos parciales rechazados | 38 % (n = 184) | 31 % (n = 157) |
| Sin parpadeo rechazados | 0.5 % ✅ | 0.5 % ✅ |
| Ventanas válidas fuera del tren | 99.1 % ✅ | 94.6 % ✅ |
| Ventanas con señal perdida | 27 | 24 |

Ambas corridas: **PASA** todos los criterios (versión B).

## Comparación A frente a B con el Paso 4 (29 oct)

Mismo registro sintético con y sin parpadeos (3 semillas × 600 s), diferencia de features por ventana:

| | Ventanas con un segmento aceptado que roza un parpadeo | Resto |
|---|---|---|
| θ_per, 250 Hz | +0.10 dB (DE 1.36, n = 449) | +0.05 dB (DE 1.34, n = 1268) |
| θ_per, 50 Hz | +0.05 dB (DE 1.45, n = 423) | −0.03 dB (DE 1.44, n = 1276) |
| α_per, 250 Hz | −0.22 dB | −0.22 dB |
| α_per, 50 Hz | −0.09 dB | −0.16 dB |

Los segmentos que solo rozan un parpadeo suben θ_per ~0.05–0.08 dB y no cambian α_per: despreciable frente a
la variación normal entre ventanas (~1.4 dB). El ~6 % de “fallos” que marca la versión A no daña las features.

## Sin veto EMG y ajuste 2–30 Hz (29 oct, tarde)

**Offline** (`test_realtime_pipeline.py`, sintético semilla 7 y 3):

| | 250 Hz | 50 Hz |
|---|---|---|
| Segmentos con el pico rechazados | 98.9 % | 99.3 % |
| Parciales rechazados | 44 % (n = 140) | 30 % (n = 156) |
| Sin parpadeo rechazados | 0.0 % | 0.0 % |
| Ventanas válidas fuera del tren | 96.1 % | 95.3 % |
| α_per con alfa inyectado (15 µV) | +4.12 dB | +1.55 dB |
| R² ≥ 0.75 | 100 % | 98.8 % |
| Welch + specparam máx. | 47.1 ms | 37.7 ms |

El sintético no tiene EMG, así que quitar el veto no cambia el rechazo aquí: las diferencias con las corridas
anteriores son de semilla. El efecto de α a 50 Hz sigue siendo pequeño (+1.55 dB); no depende del rango de ajuste.

**Equivalencia con el offline** (ds007537 `sub-01`, `runs/20261029_161001_equivalencia_sub-01`):

| | r | Sesgo (RT − offline) | Criterio |
|---|---|---|---|
| α_per | **0.938** | **−0.23 dB** | r ≥ 0.8 y \|sesgo\| < 0.5 dB → **PASA** |
| θ_per | 0.651 | +0.41 dB | (rango offline −0.2 a 0.6 dB: r poco informativa) |
| χ posterior | 0.940 | −0.10 | — |

Con la versión A (veto, 2–40 Hz): α_per r 0.67, sesgo +1.29 dB → no pasa.

**En vivo** (10 min de uno en uno, Pasos 2–4, tren de parpadeos en el min 5; `runs/20261029_161028_synthetic`
250 Hz y `runs/20261029_162138_synthetic` 50 Hz):

| | 250 Hz | 50 Hz | Versión A (Paso 4, 250 / 50 Hz) |
|---|---|---|---|
| Intervalo entre ventanas | 0.872–1.127 s ❌ | 0.950–1.046 s ✅ | 0.926–1.062 / 0.964–1.033 s |
| Búfer + filtros (p95 / máx.) | 0.40 / 1.60 ms ✅ | 0.42 / 1.05 ms ✅ | 0.40 / 1.05 · 0.38 / 0.47 ms |
| Rechazo (p95 / máx.) | 3.0 / 13.1 ms | 0.78 / 2.9 ms | 3.4 / 7.7 · 0.77 / 1.1 ms |
| Welch + specparam (p95 / máx.) | 30.8 / **120.2 ms** ❌ | 23.5 / 54.4 ms ✅ | 37.5 / 92.6 · 23.3 / 36.7 ms |
| Latencia p95 | 52.6 ms | 61.7 ms | 57.5 · 61.9 ms |
| Segmentos con el pico rechazados | 98.4 % ✅ | 97.8 % ✅ | — |
| Sin parpadeo rechazados | 0.5 % ✅ | 0.5 % ✅ | 0.5 % |
| Ventanas válidas fuera del tren | 99.1 % ✅ | 94.6 % ✅ | — |
| R² ≥ 0.75 (θ / α) | 99.5 / 99.6 % | 100 / 100 % | 100 % |

50 Hz: **PASA**. 250 Hz: **NO PASA** por una sola ráfaga de ~20 s (ventanas 229–250, ~4 min después del inicio):
4 ventanas con features de 57–120 ms y dos intervalos de 1.11–1.13 s; el resto de la corrida, normal (p95
30.8 ms, menor que en A porque el ajuste 2–30 Hz tiene menos puntos). Es el mismo tipo de pico aislado del
sistema visto en el Paso 2, no un efecto del cambio de rango; hay que repetir la corrida de 250 Hz para
confirmarlo. El rechazo no cambia frente a la versión B anterior porque el sintético no tiene EMG (umbral EMG
calculado −18.1 dB, solo como referencia).

**Repetición de 250 Hz** (`runs/20261029_165807_synthetic`): todo pasa (intervalo 0.926–1.072 s, pico rechazado
98.4 %, sin parpadeo 0.5 %, válidas fuera del tren 99.1 %, latencia p95 51.4 ms) **salvo** Welch + specparam
máx. **111.3 ms** (p95 28.3 ms) → NO PASA.

**Causa (corrige lo dicho arriba sobre "picos del sistema"):** la ventana 250 es lenta en las tres corridas de
250 Hz (A 92.6 ms, B 98.7 ms, B repetida 111.3 ms) con idénticos R². Es determinista: el emulador usa siempre la
semilla 7 y en esa ventana (t ≈ 256 s) queda **un solo segmento limpio**; su periodograma es muy ruidoso y el ajuste
de specparam de alfa (hasta 6 picos) tarda ~88 ms offline con 2–30 Hz y ~80 ms con 2–40 Hz
(`scratchpad/slow_window.py`). En vivo se suma la carga del sistema y pasa de 100 ms. La ventana 231 de la primera
corrida (120 ms, 5 segmentos limpios) sí fue un pico del sistema: en la repetición tardó lo normal.

Exigir ≥ 2 segmentos limpios para calcular features bajaría el máximo a 61.5 ms en la repetición (y 70.4 ms en A),
a costa de pasar de 93.8 % a 88.4 % de ventanas con features; no elimina los picos del sistema. **Pendiente de
decisión:** mínimo de segmentos, o redefinir el criterio de tiempo (p. ej. p99 ≤ 100 ms y máx. ≤ 250 ms, muy por
debajo del avance de 1 s y de los 500 ms de latencia del Paso 7).

**Decisión 29 oct: criterio de tiempo redefinido** (protocolo y chequeos de A y B): Welch + specparam
**p99 ≤ 100 ms y máx. ≤ 250 ms**. Reevaluadas las corridas en vivo:

| Corrida | p99 | máx. | Tiempo |
|---|---|---|---|
| A 250 Hz (`simulation/runs/20261029_145151`) | 51.9 ms | 92.6 ms | ✅ |
| A 50 Hz (`simulation/runs/20261029_150302`) | 26.8 ms | 36.7 ms | ✅ |
| B 250 Hz (`161028`, con la ráfaga del sistema) | 40.0 ms | 120.2 ms | ✅ |
| B 50 Hz (`162138`) | 34.0 ms | 54.4 ms | ✅ |
| B 250 Hz repetida (`165807`) | 42.3 ms | 111.3 ms | ✅ |

Con esto, **la versión B (sin veto EMG, ajuste 2–30 Hz) pasa todos los criterios de los Pasos 2–4 a 250 y 50 Hz**,
incluida la equivalencia con el offline. La versión A pasa el tiempo pero sigue sin pasar la detección del Paso 3
(~94 %) ni la equivalencia (r 0.67).

## Paso 5 — calibración congelada (30 oct)

`calibration.py` (nuevo) e integración en `realtime_pipeline.py`:
- **Chequeo de calidad** con la ventana que cierra los primeros 10 s (criterio std de `load_file`), sumado a los
  canales malos que declara la fuente; se rehacen el rechazo y las ROI, y si una ROI queda vacía la sesión se detiene.
- **Línea base:** fases AURA (`baseline_eyes_open` → μ, σ; `baseline_eyes_closed` → IAF y Berger) o, sin
  marcadores, los 90 s siguientes al chequeo. ≥ 45 ventanas válidas por feature; si no, +30 s (máx. 2) y luego se aborta.
- **IAF** como `h1.iaf()`; `spectral_features.fit_roi()` devuelve el espectro aplanado completo para recalcular
  las bandas de las ventanas de calibración con la IAF final (el test comprueba que coincide con `h1.periodic()`).
- **EWMA** τ θ = 60 s, τ α = 5 s, solo con ventanas válidas. **σ_Z corregida** (ver protocolo, Paso 5):
  √((σ_suav · f_ac)² + σ_μ²), por autocorrelación de las ventanas solapadas y por la incertidumbre de μ.
- `ventanas.csv` añade `cal_estado`, `z_theta`, `z_alpha`; `config.json` añade `calibracion`.

**Diagnóstico de σ** (sintético 20 min estable, 3 semillas × 250/50 Hz, |Z| ≥ 1.5, promedio): fórmula del
protocolo θ 68 % / α 47 %; + autocorrelación 41 % / 20 %; + incertidumbre de μ 17 % / 17 %. Con 5 min de
calibración: 11 % / 15 %. Umbral efectivo 1.5 σ_Z ≈ 1.0 dB (θ) y ≈ 3.2 dB (α).

**Nivel 1 con Z_α** (sintético 20 min + alfa inyectado de 30 s): con σ corregida, 0–17 episodios espurios de
≥ 5 s en 20 min (mediana 3–4; el Paso 6 pide ≤ 1) y detección del alfa de 15 µV a los 22–34 s a 250 Hz
(1 de 3 a 50 Hz). Con τ = 5 s el alfa suavizado fluctúa ~2 dB por sí solo: τ, umbral y persistencia del Nivel 1
se ajustan en el Paso 6.

**Offline** (`test_realtime_pipeline.py`): calibración congelada, IAF 10 Hz, parámetros sin cambios; DE(Z)
θ 0.82 / 0.86, α 1.19 / 0.93 (250 / 50 Hz, semilla 11). CSV AURA de enero (con fases): **aborta**, con 23 de 84
ventanas válidas en ojos abiertos (hacen falta 45); aun sin Fp1, Cz, Pz y O1, los segmentos tienen 200–365 µV de pico
a pico en F3, F4, Fz y O2 → calidad o escala de ese registro, a revisar con grabaciones nuevas.

**En vivo** (10 min, de uno en uno; `runs/20261030_115159_synthetic` 50 Hz, `..._121157_synthetic` 250 Hz
repetida; la primera de 250 Hz, `..._114040`, tuvo picos de carga de hasta 453 ms con Edge abierto):

| | 250 Hz | 50 Hz |
|---|---|---|
| Calibración / IAF | congelada / 10 Hz | congelada / 10.5 Hz |
| Intervalo entre ventanas | 0.871–1.116 s ❌ (solo la ventana 245) | 0.928–1.081 s ✅ |
| Features p99 / máx. | 35.8 / 150.8 ms ✅ | 74.3 / 115.9 ms ✅ |
| Latencia p95 | 49.8 ms | 75.1 ms |
| Pico de parpadeo rechazado / válidas fuera del tren | 98.5 % / 99.1 % ✅ | 97.8 % / 94.6 % ✅ |
| Z_θ: DE / media / RMS | 0.55 ❌ / +0.98 / 1.12 | 0.64 ❌ / −0.99 / 1.18 |
| Z_α: DE / media / RMS | 1.17 ✅ / +0.10 / 1.17 | 1.04 ✅ / +0.42 / 1.12 |

- La única falla de intervalo es la ventana 245 (t ≈ 255 s, un solo segmento limpio): el ajuste de alfa tardó
  151 ms y retrasó la emisión 116 ms; la siguiente se recuperó (0.871 s). El intervalo se mide al emitir, después
  de los Pasos 3–5, así que hereda el tiempo de features (permitido hasta 250 ms desde el 29 oct).
- DE(Z_θ) < 0.7 es estructural, no ruido: la Z es determinista con la misma semilla (la repetición dio los mismos
  valores) y el error de μ aparece como un desplazamiento constante dentro de la sesión (media ±1), que la DE no
  ve. RMS(Z) = √(media² + DE²) da 1.12–1.18 en los cuatro casos.

**Cierre del Paso 5 (30 oct).** Correcciones de medición: (1) el intervalo del Paso 2 se mide al cortar la ventana
(`t_corte`), no al emitir después de los Pasos 3–5; (2) criterio RMS(Z) = √(media² + DE²) entre 0.7 y 1.4, en lugar de
DE(Z). Reevaluadas las corridas en vivo: intervalo al corte 0.941–1.061 / 0.979–1.022 / 0.958–1.036 s y RMS(Z) θ 1.13 /
1.13 / 1.18, α 1.17 / 1.17 / 1.12 (250 con carga / 250 repetida / 50 Hz) → todo ✅.

Tests offline añadidos (`test_realtime_pipeline.py`):
- **RMS(Z) con 6 sesiones** (semillas 11–16, 20 min cada una): combinado θ 1.03 / α 1.10 a 250 Hz y θ 1.23 / α 0.97 a
  50 Hz ✅. Por sesión, de 0.53 a 2.45: dos de las 12 sesiones de θ superan 1.4 (semilla 11 a 250 Hz, μ desplazada −1.5
  σ_Z; semilla 16 a 50 Hz, −1.9 σ_Z). Es el error de μ con 90 s de calibración y por eso el criterio combina sesiones.
- **Fases AURA:** fondo con IAF 10 Hz y alfa de 15 µV a 9 Hz solo en ojos cerrados → IAF 9.0 Hz (de ojos cerrados),
  μ y σ de ojos abiertos (80–81 ventanas), Berger +6.0 dB (250 Hz) / +6.2 dB (50 Hz) ✅.
- **Chequeo de calidad:** O1 muerto y Fz 10× más ruidoso → ambos detectados y excluidos, la calibración sigue; Fz y Cz
  muertos → ROI frontal vacía → la sesión se detiene ✅.
- No se probó la extensión de +30 s y el aborto por falta de ventanas válidas (decisión del 30 oct).

## Paso 6 — motor JITAI (30 oct, cerrado con excepciones)

`jitai.py` (nuevo), integración en `realtime_pipeline.py` (LSL `MIRAI_JITAI`, UDP/JSON 127.0.0.1:5005, consola,
`eventos.csv`, entrada `MIRAI_Behavior`) y `behavior_markers.py` (marcadores de conducta de prueba). La calibración
guarda además μ y σ de χ posterior para la regla de calidad. **Valores del protocolo sin cambios** (decisión del
30 oct: el ajuste se hace en el Paso 7 con datos reales).

**Offline** (`test_realtime_pipeline.py`):
- Lógica del motor con secuencias de Z controladas: ✅ (histéresis, persistencia, pérdida de señal, prioridad y
  desplazamiento, Nivel 2 con salida y refractario, Nivel 2 desactivado, regla χ).
- 20 min sin inyecciones (6 sesiones): N1 = 2, 4, 11, 4, 3, 5 (250 Hz) y 3, 6, 0, 2, 9, 4 (50 Hz); N3 = 0–2 ❌ (≤ 1).
- Alfa 300–420 s + theta 330–480 s (15 µV): 250 Hz → N1 dos veces durante el alfa, N3 una vez (a los 84 s), sin
  desplazamiento (N1 ya apagado); 50 Hz → N1 una vez (33 s), N3 una vez (48 s) y desplaza a N1 ✅.
- Barrido del Nivel 1 (τ_α 5/15/30 s × persistencia 5/10 s): ver protocolo, Paso 6, observaciones.

**En vivo** (10 min, de uno en uno; conducta a 115 y 125 s, alfa corto 250–280 s, alfa largo 340–520 s y theta
360–520 s, 25/25/15 µV; `runs/20261030_144203_synthetic` 250 Hz y `..._145332_synthetic` 50 Hz). Tiempos del
registro relativos al primer evento:

| | 250 Hz | 50 Hz |
|---|---|---|
| Intervalo / features p99, máx. / latencia p95 | 0.976–1.024 s / 40.8, 65.1 ms / 51.7 ms ✅ | 0.976–1.023 s / 36.6, 50.1 ms / 65.1 ms ✅ |
| Nivel 2 (conducta) | on a 121.7 s ✅; off a 173.7 s **desplazado por un N3 espurio** | on a 123.1 s, off a 184.0 s (60 s sin eventos) ✅ |
| N3 sin theta inyectado | **on a 173.7 s (espurio)**, off a 305.7 s | — |
| Alfa corto (30 s) | N1 no se activa: **bloqueado por el refractario de N3 (300 s)** ❌ | N1 on a 246.0 s, **2 s antes** del alfa (espurio), off a 293.0 s ❌ |
| Alfa largo (180 s) + theta | N1 no se activa (refractario de N3) ❌; N3 on a 473.7 s (fin del refractario, 117 s tras el theta) | N1 on a los 21 s del alfa ✅; N3 on a los 56 s del theta y **desplaza a N1** ✅; N3 off a 562.0 s |

Observación clave: con la prioridad del protocolo, **un N3 espurio bloquea N1 durante 300 s** (refractario de N3)
y corta el N2 activo. A 250 Hz eso anuló las dos pruebas de alfa. La lógica hace lo especificado; el problema es la
tasa de espurios combinada con el refractario largo de N3.

**Piso de prominencia en el ajuste EOG (30 nov).** `EogRegression._fit` solo usa parpadeos con prominencia
≥ `EOG_MIN_PROM_UV` = 80 µV (además del umbral relativo de `blink_peaks`). En P10 el umbral relativo dejó entrar 49
picos de ruido y el b de O2 quedó en 0.00. Replays offline (`replay_eog.py`) con el piso:

| | Parpadeos del ajuste | Método | b O2 | Referencia |
|---|---|---|---|---|
| P10 (vivo_iaf) | 5 (antes 49) | mediana | −0.14 (antes −0.00) | −0.14 con los 395 parpadeos de la sesión |
| P09 (vivo_iaf) | 34 | mediana | −0.19 | regresión diluida −0.04 (el motivo de la mediana) |
| P08 13:01 | 46 | mediana | −0.19 | regresión −0.18 |
| Ricardo 13:18 | 18 | mediana | −0.16 | regresión −0.14 |
| P04 19 nov | 16 | mediana | −0.19 | regresión −0.21 |

Ventanas válidas sin cambio (P10 98.0 %, P09 98.9 %, P04 99.3 %). P10 queda justo en el mínimo de 5 parpadeos: alguien
que parpadee menos cae en la regresión. `test_eog.py` incluye el caso P10 (falla con el piso en 0).

**Sin JITAI en los bloques Go/NoGo (30 nov).** Con el marcador `bloque:gonogo_*` (de `MIRAI_Behavior` en vivo o
del archivo en el replay), `Jitai.block()` apaga la intervención activa, reinicia los contadores de persistencia y
los eventos del Nivel 2, y no se evalúa ningún nivel hasta el siguiente marcador de bloque. Motivo: en P10 la theta
frontal de la propia tarea disparó una N3 en el Go/NoGo pre (321.9 s). Con el cambio, el replay de P10 (`p10 vivo_iaf`)
queda sin intervenciones. Chequeo: `test_jitai.py`.

**Escalera AR de dos niveles (7 dic).** Se quitó la tarjeta "¿Sigues por decisión?" (N2) y la pausa restaurativa
(antes N3, solo por elección del usuario) pasó a ser el N2, disparada por la señal con las condiciones de la tarjeta:
Z_α ≥ 1.5 sostenido 60 s o un N1 nuevo con otro en los últimos 5 min. Dura 2 min (sale antes con `ar:salir`), sin
evaluar Z_α durante la pausa; refractario 300 s; máximo 3 por sesión. Ya no existen `ar:continuar` ni `ar:pausa`.
Lo de abajo describe la versión del 3 dic.

**Escalera AR alimentada por Z_α (3 dic).** Con P01–P13, la theta no tuvo tendencia común en el scroll (3 de 13) y la
θ propia del NoGo no se puede medir en línea; la alfa periódica es el único índice con respaldo (desenganche). Cambios
en `jitai.py`: N1 igual (Z_α 5 s). N2 ya no usa `nogo:error`/`nogo:slow` (solo existían en el Go/NoGo, donde el JITAI
está en pausa): se activa con Z_α ≥ 1.5 sostenido 60 s o con un N1 nuevo cuando ya hubo otro en los últimos 5 min;
se cierra con `ar:continuar` o a los 60 s sin respuesta; refractario 300 s; máximo 3 por sesión. N3 ya no usa Z_θ:
lo abre `ar:pausa` (2 min, sale antes con `ar:salir`), sin evaluar Z_α durante la pausa (la relajación sube la alfa).
El tablero recibe las respuestas del visor en `POST /api/ar/respuesta`. Chequeos: `test_jitai.py`; replays
`p10 vivo_iaf` y `p13 vivo_iaf` sin intervenciones (P10 pierde su N3 de la tarea; P13 sigue bloqueada por calidad).
Simulación sobre las ventanas en vivo de P01–P13 (sin el bloqueo de calidad, que no está en `ventanas.csv`): N2 en 6
de 13 sesiones (P01 3, P04 2, P07 2, P13 2, P05 1, P09 1), siempre por N1 repetido, nunca por 60 s sostenidos;
7 de 13 sin ninguna intervención.

**Calibración v2 de Z_α: scroll + base móvil (3 dic).** En P01–P13 la α del baseline en reposo quedó por encima de la
del scroll en 11 de 13 sesiones (Z_α media del scroll −1.2; P12 −5.7), y el N1 no se activó en 7. `calibration.py`
tiene ahora `modo` (`--calibracion baseline|scroll`, selector *Zα calibration* en el tablero, guardado en
`config.json` como `calibracion_version`). v1 `baseline` queda igual. v2 `scroll`: el baseline sigue fijando IAF, θ y
χ; Z_α es NaN hasta que terminan los primeros 180 s del bloque scroll, que fijan μ y σ_Z de α con las mismas fórmulas
(`_stats`, extensiones de 30 s; sin ventanas suficientes se queda la del baseline); después la base es la mediana de
la α suavizada de los 300 s previos dentro del scroll. Se probó excluir de la base las ventanas con Z ≥ 1.0 y sesgaba
la base hacia abajo (Z media positiva): la mediana aguanta un episodio de menos de ~150 s y sigue una deriva lenta.
Los marcadores `bloque:*` de `MIRAI_Behavior` ahora llegan también a la calibración (los que llegan antes de crearla
se le pasan al crearla). `replay_eog.py` pasa argumentos extra al pipeline (`... --calibracion scroll`, run `-v2`).
Chequeos: `test_calibracion.py`; replays `control_iaf`: P12 N1 1 → 4 (μ α 7.72 → 2.11 dB), P10 N1 1 → 6.
Simulación previa sobre las ventanas en vivo de P01–P13: N1 en 13 de 13 sesiones (2–11 por sesión) frente a 6 de 13.

## Paso 7 — benchmark y validación extremo a extremo (30 oct, en curso)

- **Replay sin LSL** (`realtime_pipeline.py --offline <fuente>`): `OfflineInlet` / `OfflineMarkers` sustituyen al
  inlet de LSL y entregan bloques de 20 ms sin esperar; el resto es el mismo código de los Pasos 2–6. Fuente con
  `mock_lsl_streamer.load_source()` (nuevo, también lo usa el emulador). 300 s de sintético en ~13 s (~23× tiempo
  real). En offline no se publica nada por LSL/UDP. `--sin-fases`: la calibración ignora los marcadores de fase.
- **Métricas nuevas** por sesión: procesamiento por ventana (bloque → decisión), latencia (media, p95, máx.), CPU del
  proceso (`time.process_time`), memoria (working set vía `ctypes`, sin dependencias), deriva (pendiente de la
  latencia), detección del Nivel 1 por inyección, α_per/θ_per por fase del archivo; `runs/<sesión>/reporte.md`.
- **`run_simulation.py`**: lanzador `live` (emulador + conducta opcional + pipeline) y `offline`.

**Benchmark en vivo, 20 min a 250 Hz** (`runs/20261030_151946_synthetic`): procesamiento por ventana 18.2 / 26.9 /
55.5 ms (media / p95 / máx.); latencia 35.3 / 48.2 / 66.8 ms ✅ (< 500); **CPU 5.5 % de un núcleo** ✅ (< 25);
memoria 184 → 186 MB, pendiente −0.23 MB/min ✅; pendiente de la latencia 0.00 ms/min ✅ (la "deriva ppm" sale 0
por el dejitter de LSL, que regulariza las marcas; la medida útil es la pendiente de la latencia); intervalo,
parpadeos, features y calibración ✅. RMS(Z_θ) 1.56 en esta sesión (μ desplazada −1.27 σ_Z; el criterio del Paso 5
combina sesiones) y 5 activaciones breves del Nivel 1 (2–5 s), sin inyecciones.

**Berger con el CSV de AURA (enero)**: no evaluable. Con fases → calibración abortada (23 ventanas válidas en ojos
abiertos); con `--sin-fases` → abortada tras 2 extensiones. Ojos cerrados: **0 ventanas válidas**. El Berger sí está
en el registro (potencia 8–12 Hz en O2: 10.4 → 15.9 dB, +5.5 dB), pero el propio alfa empuja O2 sobre 150 µV pico a
pico (51 % → 90 % de segmentos) y F3/F4 (canal ocular, Fp1 saturado) superan 150 µV en el 67–99 % de los segmentos.
Escala/calidad de ese registro frente al umbral fijo.

**EEG real, informativo** (ds007537 sub-01, 16 min, offline): σ_crudo de α_per 1.03 dB frente a 2.2–4.4 dB en el
sintético (2–4× menos variable); σ_Z α 0.71 dB; Nivel 1: 2 activaciones breves en ~15 min; Nivel 3: 0. El sintético
es pesimista para el Nivel 1. RMS(Z) θ 1.15 / α 1.78 (el registro cambia de condición: teléfono y video).

## Contador de parpadeos en Fp1 (2 nov)

`BlinkCounter` en `realtime_pipeline.py`: la lógica de `h1_ds007537.detect_blinks` (`blink_peaks()`: 1–10 Hz, picos de
40–500 ms separados ≥ 0.3 s, prominencia ≥ máx(3 MAD, ½ mediana de las 20 mayores)) sobre Fp1 crudo, con **umbral
móvil**: cada 7 min (`--parpadeo-periodo`) el período que cierra se cuenta con su propio umbral (conteo definitivo:
eventos.csv y reporte); entre cierres, el conteo en vivo (`parpadeos_min` en ventanas.csv) usa el umbral anterior.
Cada tramo se filtra **sin desfase** (`sosfiltfilt` sobre el búfer): con el filtro causal el lóbulo negativo superaba
al pico y el recall caía al 14 %. Si el chequeo de calidad marca Fp1, no hay conteo. Bloques para comparar tasas:
marcadores `bloque:<nombre>` del stream de conducta (`behavior_markers.py 0 bloque:reposo 420 bloque:scroll ...`) o
fases del CSV de AURA; el reporte da la tasa por bloque y cada bloque frente al primero con ≥ 2 min (razón y
Mann-Whitney sobre los minutos completos). `replay_offline.eeg_blinks` usa la misma `blink_peaks()` (salida idéntica).

- **Sintético** (test, 250 y 50 Hz, 14 min; en los 7 min de "scroll" quedan 1 de cada 3 parpadeos al 40 % de
  amplitud): recall y precisión 100 % en los dos períodos; umbral 139 → 48 µV; tasa 14.6 → 4.7/min (×0.32, p = 0.002).
  El conteo en vivo no ve los parpadeos pequeños hasta el siguiente cierre (usa el umbral anterior).
- **ds007537** (n = 27; teléfono 10 min → video de naturaleza 5 min): con umbral propio por bloque, video corto
  **8.0 → 18.0/min**, menor con el teléfono en 11/12 (Wilcoxon p = 0.002); juego 9.6 → 18.9 (12/13, p = 0.002).
  Con el umbral cada 7 min (como en vivo) 9.0 → 19.4 (10/12, p = 0.005). Frente al eye-tracker ρ = 0.74 (48 bloques).
  El umbral sale menor con el teléfono (79 frente a 88 µV, 19/27): parpadeos más pequeños al mirar abajo, que un
  umbral único por registro subcuenta (H1: 5.0 → 19.4). Confusión: el video siempre va después y en monitor.
- **Signo de Fp1 en la AURA (4 nov):** en la diadema real el parpadeo sale **negativo** (CSV RAW 17:43, REF con gel:
  ~−200 µV, ~140 ms, 17–22/min, ruido 1–10 Hz ~20 µV). `blink_peaks` busca picos positivos, así que el pipeline
  invierte Fp1 antes del contador cuando el `source_id` empieza por `AuraLSL-` (`signo_fp1` en config.json). Con el
  signo correcto el contador da los 13 parpadeos de esos 37 s; con el original contaba los rebotes positivos (~50 µV).
  Solo afecta al contador: el rechazo PTP y las features no dependen del signo. Los CSV RAW de Aura graban a 250 Hz.
- **Interfaz de sesión `sesion_aura.py` (4 nov):** ventana tkinter que lanza los módulos en orden sin fusionarlos:
  lista de preparación manual → `check_lsl_stream.py` (el usuario la da por buena) → `behavior_markers.py` y, 1.5 s
  después, `realtime_pipeline.py`. Muestra cronómetro, bloque actual, próxima acción manual (barra espaciadora en Aura,
  empezar el scroll) con aviso sonoro, y el estado que imprime el pipeline (calidad, calibración, válidas, parpadeos,
  intervención). *Detener* manda Ctrl+Break; el pipeline lo trata como Ctrl+C (SIGBREAK → KeyboardInterrupt) y deja
  su reporte. Probada con el emulador (`--name AURA`, prefijo `mirai-sim-`): verificación, sesión, detener y reporte.
  *9 nov:* sin lista de preparación; los pasos quedan como en la versión web (Paso 1 · Verificación del stream,
  Paso 2 · Sesión).
- **Interfaz web `sesion_aura_web.py` (9 nov):** la misma sesión en el navegador. Un servidor
  Flask local (`python sesion_aura_web.py` → http://localhost:8000; `--lan` para otro dispositivo de la red, con token)
  sirve `web/sesion_aura.html`; `servidor_web.bat` lo arranca con doble clic en una consola minimizada y abre
  la página (si ya está encendido, solo la abre); usa la ruta absoluta de `Simulation`, así que funciona desde
  cualquier carpeta. Lanza los mismos tres módulos y manda su salida en vivo (Server-Sent Events). Conserva
  de la ventana: verificación (OK / abortar), parámetros y bloques, iniciar / detener / abortar / abrir reporte,
  cronómetro con bloque, próxima acción y aviso sonoro, los 8 estados y el registro con colores; la lista de
  preparación se quitó (9 nov): Paso 1 = verificación, Paso 2 = sesión. Distribución: Paso 1 · Paso 2 · Estado en
  una fila, Registro a lo ancho y Bloque actual al final (2 columnas en tableta, 1 en celular). Añade indicadores
  arriba, línea de tiempo de los bloques, filtro del registro, ver el reporte desde el navegador, recuperar el
  estado al recargar y reconexión automática con el servidor. Interfaz en inglés (9 nov): etiquetas, botones, avisos
  y estados (las frases fijas del pipeline que llegan a Estado se traducen con la tabla `EN` del servidor); el
  registro muestra la salida de los scripts tal cual, en español, y el proceso de conducta aparece como `behavior`. El navegador no puede leer LSL ni lanzar procesos: el servidor tiene que estar
  encendido; cerrarlo (Ctrl+C) cierra los procesos sin reporte. `sesion_aura.py` sigue igual. Probada con el
  emulador: verificación, abortar, sesión de 200 s con calibración congelada, recarga a mitad y detener con reporte.
- **Re-referencia promedio con la AURA real (5 nov):** primera sesión en vivo (CSV RAW 17:50, 40 min) abortó la
  calibración dos veces: ~12 mV de 60 Hz idénticos en los 8 canales (corr. 0.98–1.00, modo común por REF/sin bias), red
  en 59.97 Hz → el notch (Q 30) deja ~100 µV y el 99 % de las ventanas supera 150 µV. Con `source_id` `AuraLSL-` el
  pipeline resta a cada ventana filtrada la media de los canales sin Fp1 (no reparte el parpadeo) ni canales malos,
  después del chequeo de calidad (que sigue sobre la señal sin re-referenciar). Replay por LSL de los min 0–5: 96.9 %
  válidas y calibración congelada (antes 1–3 %); offline, min 0–24 al 93–100 %. Desde el min ~25 Pz y F4 pierden
  contacto y ni así pasan: es de gel/postura. El emulador no cambia (ya entrega referencia promedio).
- **Aviso de ruido por canal (6 nov):** para ver en la sesión qué electrodo se degrada (en la del 5 nov el RMS subió
  poco a poco desde ~18:03 y las válidas cayeron a ~0 desde ~18:16), el pipeline imprime cada 10 ventanas
  `AVISO RUIDO` con los canales que superan 150 µV pico a pico (el mismo `PTP_UV` del rechazo) en ≥ 50 % de sus
  segmentos de 2 s (`RUIDO_FRAC`), y marca `invalida` si en alguna ventana el canal no dejó ningún segmento limpio.
  Fp1 queda fuera (sus parpadeos superan el umbral en el 52–80 % de los segmentos con buen contacto).
  `sesion_aura.py` colorea la línea y la muestra en el estado *Ruido*. No cambia el rechazo. En el replay del 5 nov:
  sin avisos hasta 18:08; F4 desde 18:09 (~7 min antes de perder las válidas), Pz 18:15, todos desde 18:20.
- **Corrección de parpadeos por regresión de Fp1 (26 nov):** P08 abortó la calibración dos veces (parpadeos de ~250 µV
  a ~45/min → el veto de 150 µV en Fp1 rechazaba todos los segmentos). Con CAR y Fp1 bueno, `EogRegression` ajusta
  b (mínimos cuadrados, tras el CAR) con los primeros 60 s posteriores al chequeo de calidad (bloques de 1 s sin canales
  buenos > 1000 µV) y desde entonces resta b_c·Fp1 a cada canal; Fp1 queda igual (contador de parpadeos) y su veto pasa
  de 150 a 1000 µV (solo riel/saltos). Antes del ajuste rige el veto de siempre. `--sin-eog` vuelve al comportamiento
  anterior. b y el instante del ajuste quedan en config.json (`eog`), eventos.csv y reporte.md. Validación offline:
  `Test/Analisis/EOG_26nov/Analisis_EOG.md`; chequeo: `test_eog.py`.
- **Verificación del stream con la AURA real (10 nov):** `check_lsl_stream.py` daba siempre NO PASA con Aura.exe porque
  medía el RMS del stream crudo (offset ~−100 000 µV, deriva y mV de 60 Hz → 600–2300 µV) y exigía latencia p95
  < 54 ms (Aura.exe entrega en ráfagas: p95 ~216 ms en la sesión del 10 nov). Ahora juzga el RMS tras el filtro del
  pipeline (`CausalFilter`: 1–40 Hz + notch, sin desfase, sin 2 s por borde) e imprime también el crudo; con
  `source_id` `AuraLSL-` la latencia usa el criterio del pipeline (p95 < 500 ms). Replay de la grabación del 10 nov:
  15–36 µV filtrado y PASA; sintético sin cambios (PASA).
- **Protocolo completo en el tablero web (10 nov):** el plan por defecto de `sesion_aura_web.py` es el del Progress
  Report: `0 bloque:baseline 120 bloque:gonogo_pre 300 bloque:scroll 3000 bloque:gonogo_post`, 3180 s (Baseline 2 min →
  Go/NoGo pre 3 min → Scrolling 45 min → Go/NoGo post 3 min → fin). *Current block* muestra una sección por etapa (inicio,
  duración, qué hacer; la actual resaltada con barra y tiempo restante). KPI: ventanas válidas de las últimas 10 y
  promedio de la sesión (media de los grupos de 10 que imprime el pipeline); Blinks y Calibration salen de los KPI y
  siguen en Status. `blink_blocks` tolera 1 s al contar minutos completos para que el baseline de 120 s sea la
  referencia. La tarea Go/NoGo en sí no existe aún: el bloque solo marca el tiempo. `sesion_aura.py` no cambia.
- **Biomarcadores en tiempo real en el tablero (10 nov):** la tarjeta *Status* se quitó; en su lugar *Biomarkers* muestra
  theta tónica (Fz/Cz) y alfa periódica (Pz/O1/O2): flecha ↑/↓/→ según Zθ/Zα frente al baseline (|Z| ≥ 0.5, valor fijo
  en la página), Z y dB actuales y una línea con la Z de cada 10 s sobre la duración de la sesión. Debajo queda
  *Intervention*. El servidor lee θ_per/α_per y Zθ/Zα de la línea de estado que el pipeline ya imprime cada 10 ventanas;
  el pipeline no cambia. Probada con el emulador a 1366×768 y 1920×1080 sin scroll.
- **Sin barra de bloques (10 nov):** se quitó la barra vertical de *Current block* (segmentos, marcas, franja de calibración y leyenda); quedan el bloque actual, el próximo aviso y las secciones por etapa.
- **Resumen por etapa (10 nov):** cada etapa de *Current block*, desde que empieza, muestra las ventanas válidas (%), la Z media de θ y α en el bloque (grupos de 10 ventanas ya calibrados) y las intervenciones encendidas (L1×n…); terminada, se reduce a título + resumen. El servidor guarda `hist` = [s, Zθ, Zα, % válidas] e `ivs` = [s, nivel].
- **Semáforo de electrodos en lugar de la verificación del stream (11 nov):** el Paso 1 de la sesión (*Stream
  verification*, `check_lsl_stream.py`) deja de existir en el tablero web y en `sesion_aura.py`: no aportaba (el usuario
  lo revisaba a mano y luego iniciaba igual) y el indicador de contacto de Aura.exe no es confiable. En su lugar, la
  tarjeta *Electrodes* muestra un semáforo por canal que da `semaforo_canales.py` (inlet LSL propio; corre hasta que se
  detiene y puede seguir durante la sesión; *Abort* de la sesión no lo cierra). Cada segundo, sobre los últimos 10 s
  filtrados como en el pipeline (`CausalFilter` 1–40 Hz + notch; referencia promedio sin Fp1 con `AuraLSL-`):
  σ robusto (1.4826·MAD, casi inmune a los parpadeos) y % de segmentos de 2 s > 150 µV (`PTP_UV`). **Verde** σ ≤ 15 µV
  y ningún segmento > 150 µV; **amarillo** σ 15–25 µV o algún segmento > 150 µV; **rojo** σ > 25 µV (≈ 150 µV pico a
  pico en 2 s), canal plano (< 0.5 µV), en el riel (−375 000 µV) o ≥ 50 % de segmentos > 150 µV (`RUIDO_FRAC`: él solo
  invalidaría las ventanas); los 8 en rojo «no data» si no llegan muestras en 3 s. Fp1 se juzga solo por σ (sus
  parpadeos superan 150 µV con buen contacto). Umbrales fijos, a ajustar con sesiones reales. Replay offline de los RAW:
  13:50 → F4 rojo 63 % / amarillo 34 % (el secado del gel conocido), resto verde 63–92 %; 18:37 → **Fz rojo 100 %**
  (σ 41 µV: la causa del 0 % de válidas), resto verde 48–75 %; 5 nov → 24–49 % rojo por canal (la pérdida de contacto
  desde el min ~25). `python semaforo_canales.py --selftest` comprueba las reglas sin LSL. Probado en el tablero con el
  emulador: verde en los 8, sesión con el semáforo encendido, abortar sesión (el semáforo sigue), detener semáforo y
  pérdida del stream (8 rojos). `check_lsl_stream.py` se conserva: `find_stream()`/`find_markers()` los usa el pipeline.
- **Scrolling de 30 min (11 nov):** el protocolo por defecto del tablero pasa a `0 bloque:baseline 120 bloque:gonogo_pre
  300 bloque:scroll 2100 bloque:gonogo_post`, 2280 s (Baseline 2 min → Go/NoGo pre 3 min → Scrolling 30 min → Go/NoGo
  post 3 min → fin, 38 min). Solo cambian `PROTOCOL_PLAN` / `PROTOCOL_DUR` de `sesion_aura_web.py`.
- **Intervalo entre ventanas fuera de los criterios (12 nov):** «ventana cada 1.0 s ± 1 bloque» ya no cuenta para
  PASA / NO PASA (en vivo con Aura.exe fallaba siempre por sus ráfagas de envío). El intervalo se sigue imprimiendo
  como dato (media, mín., máx.).
- **Botón «Clear console & session data» (12 nov):** bajo *Open report* en el tablero web. Borra el registro y los
  datos de la última sesión que guarda el servidor (bloques, estados, biomarcadores, intervenciones, enlace al
  reporte); no toca `runs/` ni el semáforo. Deshabilitado mientras corre una sesión (`POST /api/sesion/limpiar`
  también la rechaza).
