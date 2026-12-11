# Plan de implementación AR · Meta Quest 3 (MIRAI 2026)

> **7 dic:** la escalera quedó en dos niveles: N1 halo y N2 pausa restaurativa (respiración), disparada por la señal.
> Se quitó la tarjeta "¿Sigues por decisión?"; las menciones de N2 tarjeta / N3 pausa de abajo son del diseño anterior.

3 dic 2026 · Estado: **plan aprobado para empezar; nada construido todavía** (las casillas se marcan conforme avanza).

Objetivo: correr el protocolo completo (AURA + tablero + teléfono + Quest 3) con la escalera JITAI AR (N1 halo,
N2 tarjeta, N3 pausa) mostrada en el visor en passthrough, y registrar qué se mostró, cuándo y qué respondió el
participante.

Ya probado (no hace falta revisarlo de nuevo): el Quest 3 puesto sobre la diadema **no mete ruido** en los
electrodos, ni por la correa ni por la electrónica.

---

## 1. Arquitectura

```
 AURA ──BT──► PC (Aura.exe) ──LSL──► realtime_pipeline.py ──stdout ">>> NIVEL n ON|OFF · …"──┐
                                          ▲                                                  │
                                          │ marcadores ar:* / bloque:* (MIRAI_Behavior)      ▼
                                  behavior_markers.py ◄──stdin── sesion_aura_web.py (Flask, --lan)
                                                                   │   ▲            │   ▲
                                              SSE /api/ar/eventos  │   │ POST       │   │ Go/NoGo
                                                                   ▼   │ respuesta  ▼   │ (ya existe)
                                                          Quest 3 · /ar (WebXR)     Teléfono · /gng
```

- El pipeline **no cambia**: ya imprime cada cambio de nivel y el tablero ya lee esas líneas (`on_line`).
  El tablero solo tiene que reenviarlas al Quest.
- Todo pasa por la red local (Wi-Fi 5 GHz): el Quest **no** recibe LSL ni UDP.
- El JITAI sigue decidiendo en la PC; el Quest solo muestra y devuelve respuestas.

## 2. Lo que ya existe

| Pieza | Dónde |
|---|---|
| Escalera JITAI por Zα (N1/N2/N3, refractarios, pausa en Go/NoGo, bloqueo por calidad) | `jitai.py`, `test_jitai.py` |
| Calibración v1 (baseline) y v2 (primeros 3 min del scroll + base móvil de 5 min) | `calibration.py`, `test_calibracion.py`, selector *Zα calibration* |
| Respuestas del visor → marcadores `ar:continuar`, `ar:pausa`, `ar:salir` | `POST /api/ar/respuesta` en `sesion_aura_web.py` |
| Acceso desde la red con token (tablero) y clave corta (teléfono) | `--lan`, `check_token()` |
| Replay de una sesión grabada por LSL con su propio tablero (puerto 8010) | `replay_sesion.py` |

## 3. Contrato de datos

**Quest ← tablero** · `GET /api/ar/eventos` (Server-Sent Events)

| Evento | `data` (JSON) | Cuándo |
|---|---|---|
| `estado` | `{"activo": 1\|2\|3\|null, "sesion": true\|false}` | Al conectarse (una reconexión no pierde el nivel activo) |
| `nivel` | `{"id": 17, "nivel": 2, "estado": "on"\|"off", "motivo": "…", "prueba": false}` | Cada `>>> NIVEL` del pipeline, o el botón de prueba (`prueba: true`) |
| `ping` | vacío | Cada 10 s sin eventos (el Quest reconecta si pasan 25 s sin nada) |

**Quest → tablero** · `POST /api/ar/respuesta` con `{"respuesta": …, "id": <id del evento>, "prueba": false}`

| `respuesta` | Marcador en `eventos.csv` | Efecto en el JITAI |
|---|---|---|
| `continuar` / `pausa` / `salir` | `ar:continuar` / `ar:pausa` / `ar:salir` | Sí (ya implementado) |
| `mostrado` / `cerrado` (+ `"nivel"`) | `ar:mostrado:<n>` / `ar:cerrado:<n>` | Ninguno (solo registro) |

- Con `"prueba": true` el tablero solo lo anota en su registro: **no manda marcador** y no toca el JITAI.
- Latencia de la intervención = ts(`ar:mostrado:n`) − ts(`nivel:n:on`) en `eventos.csv`.

## 4. Fases

### Fase 0 · Quest y red (Ricardo) · hecha 3 dic
- [x] Modo desarrollador en el Quest (app Meta Horizon → dispositivo → Modo desarrollador; pide una organización de desarrollador gratuita).
- [x] Router de 5 GHz dedicado, sin aislamiento de clientes. PC con IP fija; regla de entrada en el firewall de Windows para el puerto 8000 (y 8010 para el replay).
- [x] Quest: suspensión automática al máximo, seguimiento de manos activado, límite estacionario (sentado).
- [x] `python sesion_aura_web.py --lan` y abrir el enlace con token desde el navegador del Quest.

**Listo cuando:** el navegador del Quest abre el tablero por la red.

### Fase 1 · Servidor (Claude, `sesion_aura_web.py`) · hecha 3 dic
- [x] `S.ar_subs` + `GET /api/ar/eventos` reutilizando `sse()`; en `on_line`, cada `>>> NIVEL n ON|OFF · nombre · motivo` se reenvía como evento `nivel` y actualiza `S.ar_activo`.
- [x] Clave corta del Quest (`quest.txt` en `data/`, como `telefono.txt`): enlace `<IP>:<puerto>/<clave>` que solo abre `/ar`, `/api/ar/*` y los archivos de la página.
- [x] `POST /api/ar/respuesta`: aceptar `mostrado` / `cerrado` (marcador `ar:mostrado:<n>`) y `prueba` (sin marcador).
- [x] Tablero: estado *Quest: conectado / sin conexión* y botón *Probar AR* (N1, N2, N3, apagar) → `POST /api/ar/prueba`, desactivado mientras corre el pipeline (toda la sesión: no ensucia el baseline).
- [x] `replay_sesion.py`: pasar `--lan` a su tablero para que el Quest se conecte al 8010.
- [x] `test_ar.py`: una línea `>>> NIVEL 1 ON …` produce el evento SSE; `mostrado` manda marcador; `prueba` no.

**Listo cuando:** `test_ar.py` pasa y el botón de prueba llega a un navegador conectado a `/api/ar/eventos`. ✔ Probado en el navegador: N1, N2 → *Pausa* → N3, *Salir*, *Off* y reconexión que recupera el nivel activo.
Además: `web/ar.html` en versión 2D (halo, tarjeta, respiración) ya sirve en el navegador del Quest con su enlace corto; la Fase 2 le agrega WebXR. `replay_sesion.py` acepta `--lan` y `--calibracion scroll`.

### Fase 2 · Página del Quest (Claude, `web/ar.html` + `web/vendor/`) · hecha 3 dic
- [x] **HTTPS** (WebXR solo corre en contexto seguro): con `--lan` el servidor abre además un puerto HTTPS solo para el Quest, **puerto + 443** (8443 en sesión, 8453 en el replay), con un certificado autofirmado que crea solo en `data/cert.pem` / `data/key.pem` (válido para localhost y las IPs de la PC; se rehace si cambia la IP). El tablero y el teléfono siguen en HTTP. Plan B si el Quest no lo acepta: `adb reverse tcp:8000 tcp:8000` o `chrome://flags` → *Insecure origins treated as secure*.
- [x] **Firewall (Ricardo):** dos reglas de entrada TCP más, 8443 y 8453, perfil Privado.
- [x] three.js 0.160.0 servido desde `web/vendor/three.module.min.js` (sin internet en la sesión).
- [x] Botón *Entrar en AR* → sesión `immersive-ar` con passthrough y seguimiento de manos; si no hay HTTPS o WebXR, la página lo dice y sigue en 2D.
- [x] **N1:** contorno naranja dibujado en la pantalla de cada ojo (no en el espacio): franja sólida en los bordes superior, inferior y exterior, sin el borde nasal, y resplandor hacia dentro; tramado contra bandas; pulso suave de 4 s; sin texto.
- [x] **N2:** tarjeta (pregunta, subtítulo, dos botones de 14 × 6.5 cm y una barra que se vacía en 60 s) a 40 cm y 20 cm bajo los ojos (al alcance de la mano), frente a donde mira al aparecer; *Continuar* / *Pausa* con la punta del índice, pellizco a distancia o gatillo; el botón se ilumina y crece un poco con el dedo encima.
- [x] **N3:** orbe luminoso a 0.8 m que crece al inhalar y se encoge al exhalar (10 s por ciclo = 6/min), anillo guía del tamaño máximo, «Inhala / Exhala» y cuenta atrás de 2 min; *Salir de la pausa* aparte, al alcance de la mano.
- [x] **Correcciones tras la primera prueba en el Quest (3 dic):** el halo vibraba (plano pegado a la cámara con un cuadro de retraso y bandas del degradado) y no quedaba en el borde → ahora va en la pantalla de cada ojo; los botones eran difíciles de usar con los dedos y *Salir* (pequeño, a 1 m) no respondía → botones grandes al alcance del índice. Un botón recién mostrado no responde hasta que el dedo se aleja y pasan 0.9 s (el toque de *Pausa* no salta a *Salir*). Perillas en `AJUSTE` de `web/ar.html`: ancho y opacidad del halo, distancia y altura de los botones.
- [x] Manda `mostrado` / `cerrado`; reconexión automática del SSE que recupera el nivel activo.
- [x] `test_ar.py` también revisa el certificado. Probado en el navegador de la PC: HTTPS, clave del Quest, three.js y la vista 2D.

- [x] **Correcciones tras la segunda prueba en el Quest (3 dic):**
  - **Malla roja y azul al entrar en AR:** el bucle no dibujaba los primeros cuadros de la sesión (esperaba a que three.js la marcara como activa) y el visor mostraba ese búfer sin inicializar; ahora dibuja en todos los cuadros. *Pendiente de confirmar en el Quest*; si sigue, puede ser algo del sistema del visor (límite o escaneo del espacio).
  - **N1 poco visible:** franja sólida naranja (#ff8a1f) en el borde y resplandor más largo.
  - **Letras borrosas:** búfer a 1.5× la resolución recomendada, foveación apagada (three.js la deja al máximo y emborrona fuera del centro), texturas de texto a ~7000 px/m con mipmaps y anisotropía máxima.
  - **Diseño de N2 y N3:** los descritos arriba. Perillas nuevas en `AJUSTE`: `resolucion`, `haloBorde`, `haloAncho`, `haloAlfa`, `tarjeta_s`, `pausa_s`, `ciclo_s`.

**Listo cuando:** en el Quest, por `https://<IP>:8443/<clave>`, *Entrar en AR* abre el passthrough y los botones Test N1/N2/N3 del tablero se ven y se responden con pellizco y con el control. ✔ Funciona en el Quest (3 dic); las correcciones de interfaz se probaron en la PC (dibujo y toques simulados del índice: N2 → *Pausa* → N3 → *Salir*).
Si WebXR no aguanta la Fase 3, el plan B es una app Unity (Meta XR SDK) con el mismo contrato de la sección 3.

### Fase 3 · Pruebas sin participante (juntos) · herramientas listas 3 dic, falta correrla con el Quest
Herramientas (Claude, 3 dic):
- El tablero mide la latencia de cada evento real: desde que manda `nivel` por SSE hasta que el Quest responde `mostrado` (línea `[ar] … · N ms` del Log; mediana, p95 y n en la fila *AR headset*). Las conexiones y desconexiones del Quest van al Log y, con la sesión corriendo, a `eventos.csv` (`ar:conectado` / `ar:desconectado`).
- `replay_sesion.py --grabacion runs/<…_grabacion_PXX>` reproduce una grabación de `grabar_lsl.py`. El plan y los tiempos salen de `marcadores.csv`. Con `--auto`, Continue espera al inicio original de cada bloque, así las pausas duran lo mismo que en la sesión real. `--original` ahora es opcional.
- `revisar_ar.py runs/<corrida>` revisa `eventos.csv`:
  - empareja cada `nivel:n:on` con su `ar:mostrado:n` (latencia decisión → visor);
  - lista los eventos que no se mostraron;
  - cuenta las respuestas de N2 y N3 y las desconexiones;
  - imprime PASA / NO PASA. Su chequeo sintético está en `test_ar.py`.
- Prueba corta del replay de P12 (3 dic): el baseline entra a +2.3 s del original y Go/NoGo pre a +0.5 s, respetando la pausa de 96 s.

Pasos con el Quest:
1. Antes, en el Quest: cargado al 100 %; *Ajustes › Sistema › Energía*: apagado de pantalla al máximo. Si se va a dejar el visor quieto en la mesa (sin cabeza), tapar el sensor de proximidad o desactivarlo desde el modo desarrollador (Meta Quest Developer Hub). Si no, el visor se suspende y la sesión WebXR termina.
2. En la PC (cerrar antes el tablero del 8000 si usa el mismo AURA; el replay no lo necesita):
   `python replay_sesion.py --grabacion runs/20261201_113422_grabacion_P12 --auto --calibracion scroll --lan`
   La consola imprime `Visor AR (Quest): https://<IP>:8453/<clave>`.
3. En el Quest: abrir esa URL, aceptar el certificado, pulsar *Entrar en AR* y anotar la batería y la hora.
- [ ] Ida y vuelta: antes de que el replay pulse el primer Continue (~30 s), *Probar AR* N1 desde el tablero (http://localhost:8010) → se ve en el visor. Las respuestas de prueba no van a `eventos.csv`.
- [ ] Ida y vuelta real: con la v2, P12 dispara N1 unas 4 veces durante el scroll. Cada una debe verse en el visor y en el Log con `· N ms`.
- [ ] Aguante: los 56 min del replay (45 de scroll) sin que el Quest se suspenda ni pierda la conexión. Anotar la batería al final.
4. Al terminar: `python revisar_ar.py` (sin argumento toma la corrida más reciente; o `runs/<…AuraLSL-replay-…>`).

**Listo cuando:** `revisar_ar.py` da PASA (p95 < 1 s, ningún evento sin `mostrado`), 0 desconexiones y batería suficiente para una sesión completa con margen (sesión real ≈ 60 min con la colocación).

### Tablero AR (4 dic) · `http://localhost:<puerto>/ar-dashboard`
Segundo tablero para las sesiones con el Quest (`web/sesion_ar.html`); el de siempre (`/`) no cambia y los dos pueden
estar abiertos a la vez (es el mismo servidor y la misma sesión).
- Se queda: encabezado (reloj, ventanas válidas, ruido), sesión con la calibración de Zα (v1 / v2), semáforo y registro.
- Nuevo:
  - **Zα (alfa periódica)**, el biomarcador que mueve al JITAI: valor, zona respecto a los umbrales (≥ 1.5 enciende N1, < 1.0 apaga) y curva de la sesión con las activaciones marcadas.
  - **Activaciones**: una fila por cada una (hora, nivel, motivo, ms hasta que el Quest la dibujó, respuesta, duración y por qué terminó); contadores N1/N2/N3 sin las pruebas.
  - **Vista del visor**: `ar.html?espejo=1`, la misma escena 3D que dibuja el Quest (cámara fija al frente, campo 4:3) sobre un passthrough simulado. No es una captura del visor: WebXR no deja leer la cámara del passthrough. Sigue al Quest en tiempo real porque recibe los mismos eventos y cierra en cuanto el Quest responde. No cuenta como Quest conectado ni manda respuestas.
- 7 dic, layout 2 (visor protagonista, elegido entre 5 propuestas):
  - La vista del visor ocupa toda la columna izquierda.
  - A la derecha, de arriba abajo: Zα (valor a la izquierda, curva a la derecha), Activaciones y una tarjeta con pestañas Session / Electrodes / Log.
  - Encima de las pestañas siempre se ven el bloque actual y *Continue*.
  - La pestaña Electrodes lleva el peor color del semáforo y se marca en coral si un canal se pone rojo con otra pestaña abierta. Log se marca con un aviso o error nuevo.
  - Sin el cronómetro del encabezado.
  - Cabe sin scroll en 1920×1080 y 1366×768.
- 7 dic, **vista real del visor** (botón *Real view (cast)*): lo mismo que ve el participante, passthrough incluido.
  1. En la PC, en Chrome o Edge, abrir otra pestaña en `horizon.meta.com/casting` e iniciar sesión con la cuenta Meta del Quest. La PC y el Quest deben estar en la misma red.
  2. En el Quest: *Cámara → Transmitir (Cast) → Computadora*.
  3. En el tablero AR, abierto en esta PC como `http://localhost:8000/ar-dashboard`, pulsar *Real view (cast)* y elegir la pestaña de la transmisión.
  4. *Simulated view*, o dejar de compartir, vuelve al espejo simulado.

  Notas:
  - La captura usa la función del navegador para compartir pantalla (`getDisplayMedia`). Solo funciona en la PC del tablero, no desde otro equipo por `http://IP`.
  - No se graba nada.
  - Mientras se transmite con passthrough, el Quest enciende una luz blanca parpadeante hacia fuera (aviso de Meta para quien esté alrededor). Mencionarlo al participante.
  - La página WebXR no puede leer la cámara del passthrough por sí sola: el navegador del Quest no ofrece `camera-access` en immersive-ar. Por eso se usa la transmisión de Meta.
- Fuera: etapas, Go/NoGo y θ. El plan que manda *Start session* es `0 bloque:baseline 120 bloque:scroll`, 2820 s (2 + 45 min). Para volver a poner Go/NoGo en la sesión con Quest, cambiar `AR_PLAN`/`AR_DUR` en `sesion_ar.html`.

### Fase 4 · Piloto (Ricardo o un colega)
- [ ] Sesión completa con el protocolo de la sección 5 y la calibración v2.
- [ ] Revisar: lectura y scroll cómodos a través del passthrough; Go/NoGo en el teléfono con el visor puesto; que el halo se note sin molestar; posición de la tarjeta.
- [ ] Ajustar opacidad del halo y posición de la tarjeta; dejar los valores en `web/ar.html`.

**Listo cuando:** el piloto termina sin quitar el visor y sin fallas de conexión.

### Fase 5 · Análisis (Claude, `Test/Analisis/Sesiones/analisis_sesiones.py`)
- [ ] Grupo `AR` en la lista de sesiones, aparte de bocina (P01–P10) y audífonos (P11–P15).
- [ ] Por sesión: N1/N2/N3 mostrados, latencia, respuestas en N2 (continuar / pausa / sin respuesta), pausas terminadas o con *Salir*.
- [ ] Efecto inmediato: Zα de −60 a +120 s alrededor de cada N1 y tiempo hasta Zα < 1.0.
- [ ] Comparación: esos mismos episodios en P01–P13, donde no hubo intervención (dónde habría disparado la v2), como referencia de cuánto baja Zα sola.

## 5. Protocolo de sesión con el Quest

| Paso | Duración | Qué pasa |
|---|---|---|
| Montaje | ~15 min | Gel y AURA; semáforo en verde; Quest encima de la diadema; abrir `/ar` y *Entrar*; en la PC, tablero AR (`/ar-dashboard`) con *AR headset connected* |
| Instrucciones | 2 min | Guion de abajo; prueba rápida de pellizco con el botón *Probar AR* (antes de iniciar la sesión) |
| Baseline | 2 min | Reposo con el visor puesto (mismas condiciones que el resto); IAF, θ y χ |
| Go/NoGo pre | 3 min | En el teléfono, a través del passthrough; JITAI en pausa |
| Scroll 0–3 min | 3 min | v2 calibra Zα; sin intervenciones |
| Scroll 3–45 min | 42 min | Escalera AR activa |
| Go/NoGo post | 3 min | JITAI en pausa |

- El visor se pone **antes** del baseline y no se toca hasta el final: quitarlo a la mitad movería la diadema.
- Cargar el Quest al 100 % entre participantes.

**Guion para el participante (neutral):** «Mientras usas el teléfono puede que veas una luz suave en el borde de tu
vista; no tienes que hacer nada. A veces aparecerá una esfera que crece y se encoge: es una pausa de 2 minutos;
respira a su ritmo, o sal cuando quieras con un pellizco sobre el botón *Salir de la pausa*.»

## 6. Riesgos y decisiones abiertas

| Riesgo | Plan |
|---|---|
| WebXR no corre por falta de HTTPS | Prueba de la Fase 2 con tres opciones; si ninguna sirve, Unity |
| El Quest se suspende o el navegador cierra la sesión inmersiva | Fase 3 de aguante; ajustes de energía; si falla, Unity |
| Leer el teléfono por el passthrough cambia la experiencia del scroll | Las sesiones con AR forman un grupo aparte; no se mezclan con P01–P13 |
| Pocas intervenciones por sesión | La v2 activó N1 en 13 de 13 sesiones simuladas (2–11 por sesión) |
| Wi-Fi saturado o caído | Router dedicado; el tablero muestra la conexión del Quest; el EEG no depende del Wi-Fi |
| Consentimiento | Añadir el uso del visor y las intervenciones al consentimiento informado |

Fuera de alcance por ahora: seguimiento ocular (el Quest 3 no tiene) y anclar la tarjeta al teléfono real.
