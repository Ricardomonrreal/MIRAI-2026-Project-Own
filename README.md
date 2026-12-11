# Plataforma Neuroadaptativa en Realidad Aumentada (AR) y Procesamiento de Señales EEG

**Proyecto de Investigación e Innovación Tecnológica · MIRAI Innovation Training Program (Japón) / Universidad del Caribe**  
*Detección en tiempo real e intervención en lazo cerrado para la mitigación de la fatiga cognitiva y la pérdida de control inhibitorio inducida por el uso prolongado de video corto (*short-form scrolling*).*

---

## Visión general del proyecto

Este repositorio alberga la investigación, el pipeline de adquisición y procesamiento de señales electroencefalográficas (EEG), la recolección experimental ($n = 13$ sesiones completas, **P01–P13**) y la plataforma neuroadaptativa completa en **lazo cerrado (*closed-loop*)** sobre **Meta Quest 3 (WebXR)** y **diadema EEG AURA**.

A diferencia de aproximaciones basadas en temporizadores estáticos o en la desconexión total del dispositivo, el sistema propone una **Intervención Adaptativa Justo a Tiempo (*JITAI - Just-In-Time Adaptive Intervention*)** en **Realidad Aumentada (AR)** con *passthrough*. El sistema monitorea en tiempo real la dinámica cerebral del usuario (alfa periódica posterior $Z_\alpha$), evalúa su calidad espectral y ocular, y despliega de forma gradual en el visor AR un **halo periférico de conciencia (Nivel 1)** o una **pausa restaurativa guiada por respiración (Nivel 2)** sin bloquear el teléfono.

---

## Marco neurocientífico e hipótesis

El proyecto distingue dos dimensiones neurofisiológicas y conductuales:

1. **Fatiga cognitiva tónica (vigilancia / desenganche):** modulaciones sostenidas asociadas al agotamiento de recursos atencionales y al desenganche mental (*mind-wandering*).
   * **Theta frontal ($Fz, Cz$):** esfuerzo atencional y control ejecutivo compensatorio.
   * **Alfa posterior periódica ($Pz, O1, O2$):** desactivación sensorial y desenganche cortical, cuantificada separando la oscilación periódica del fondo aperiódico $1/f$ (`specparam` / FOOOF).
   * **Monitoreo ocular ($Fp1$):** frecuencia de parpadeo como variable de fatiga, control de artefactos y corrección EOG por regresión/mediana.

2. **Control inhibitorio fásico (capacidad de detención):** capacidad de frenar impulsos automáticos (p. ej., pasar al siguiente video).
   * **Theta frontal medial evocada (ERSP NoGo):** sincronización fásica tras estímulos que exigen frenar la respuesta (tarea Go/NoGo).
   * **Errores de comisión, $d'$ y tiempos de reacción (TR):** desempeño conductual directo del control prefrontal.

### Hipótesis de investigación
* **H1 (marcadores tónicos):** el scrolling continuo de video corto genera un incremento relativo en la potencia theta frontal (**H1b**) y en la alfa periódica posterior (**H1a**) respecto a la línea base.
* **H2 (control inhibitorio fásico):** la exposición prolongada al scrolling disminuye la respuesta theta fásica evocada ante eventos NoGo e incrementa la tasa de errores de comisión.
* **H3 (disociación tónico-fásica):** durante la fatiga atencional se observa elevación de la theta tónica en paralelo con una atenuación de la theta fásica ligada a la inhibición (*Arnau et al., 2021*).
* **H4 (validación de ingeniería en lazo cerrado):** la intervención disparada por estados neurales supera a las intervenciones por temporizador. *Referencia de ingeniería; validada en diseño y arquitectura de lazo cerrado.*

---

## Validación previa y hallazgos experimentales

### 1. Validación previa en datasets públicos

Antes del estudio propio, el método de análisis se contrastó con tres conjuntos de datos públicos:

| Dataset | Muestra / condiciones | Hallazgos principales | Relevancia |
|---|---|---|---|
| **ds007537 (OpenNeuro)** | $n = 27$ sujetos válidos; 10 min de smartphone (video corto vs. juegos) | En video corto la **alfa periódica aumentó (+0.43 dB, 10/12 sujetos, $p = 0.04$)** y el exponente $1/f$ se empinó, sin indicios de somnolencia por parpadeo. Theta estable. | Firma de **desenganche cortical** en video corto; la alfa "total" oculta el ritmo periódico por la inclinación del fondo $1/f$. |
| **EEG-SVRec (SIGIR 2024)** | $n = 25$ sujetos válidos; 62 canales a 1000 Hz, ~1200 min de video corto | La alfa periódica covaría negativamente con inmersión y arousal por video ($\rho = -0.108, p = 0.0025$). | La alfa funciona como biomarcador de engagement/desenganche ante contenido audiovisual. |
| **Cao 2019 (Figshare)** | $n = 27$ sujetos, 62 sesiones; 60–90 min de conducción sostenida | **Control positivo:** theta tónica acoplada al log TR ($\rho = +0.50$, 25/27) y a lapsos ($\rho = +0.46$). La theta fásica se mantiene (+0.83 dB, 24/27). | El método detecta theta tónica bajo fatiga prolongada; la caída fásica no se confirma (compensación ejecutiva). |

### 2. Estudio experimental propio con diadema AURA ($n = 13$, P01–P13)

Se recolectaron **13 sesiones completas** bajo el protocolo *baseline 2 min → Go/NoGo pre 3 min → scroll 45 min → Go/NoGo post 3 min* (grupo con bocina **P01–P10** y grupo con audífonos **P11–P13**, documentado en `Test/Analisis/Reporte_Rapido.md` y `Test/Analisis/Sesiones/Analisis_Sesiones_P01-P13.md`):

* **Calidad de señal:** **88–99 % de ventanas válidas** en 12 de 13 sesiones en vivo (con corrección EOG activa en P09–P13: 92.5–99.4 % válidas).
* **H1 (fatiga tónica en el scroll):** sin patrón grupal común; theta tónica sube en **3/13** (P03, P09, P12) y alfa periódica sube en **1/13** (P02). Sin embargo, la alfa periódica del Go/NoGo pre → post aumentó en **8/13**.
* **H2 (control inhibitorio):** en la señal neural, la theta propia del NoGo ($\text{NoGo} - \text{Go}$) disminuyó en **8/12** participantes; en conducta los resultados fueron mixtos (3/12 aumentan comisiones; 5/12 mejoran por práctica).
* **H3 (disociación tónico-fásica):** observada en **2–3/12** participantes evaluables (P03, P12 y débilmente P09).
* **Parpadeos ($Fp1$):** disminuyen del baseline al scroll en **9/13** sesiones y vuelven a subir en el Go/NoGo post en **6/12**.
* **Hallazgo clave para el rediseño del lazo cerrado:** en **11 de 13 sesiones**, la alfa periódica del baseline en reposo quedó por encima de la del scroll (media $Z_\alpha = -1.2$), impidiendo que la calibración v1 disparara el Nivel 1, mientras que la theta no mostró tendencia común y el EMG muscular contaminaba la actividad en sesiones como P13. Esto condujo directamente a:
  1. **Corrección EOG en línea (`EogRegression`)** tras la referencia promedio (CAR).
  2. **Calibración v2 de $Z_\alpha$** usando los primeros 3 min del scroll + mediana móvil de 5 min (en simulaciones sobre P01–P13 elevó las detecciones de N1 de 6/13 a **13/13 sesiones**).
  3. **Motor JITAI de dos niveles alimentado exclusivamente por $Z_\alpha$** con bloqueo por calidad ($\chi$ aperiódico + EMG) y pausa automática en bloques Go/NoGo.

---

## Arquitectura general del sistema

El sistema completo corre en la PC del laboratorio (`Test/Simulation/`, versión B). Cada módulo opera como un proceso independiente coordinado por el servidor Flask (`sesion_aura_web.py`), exponiendo dos tableros web simultáneos (`/` y `/ar-dashboard`), la tarea móvil Go/NoGo (`/gng`) y el visor WebXR para Meta Quest 3 (`/ar` sobre HTTPS).

### Diagrama 1: Arquitectura completa en lazo cerrado (EEG + Web + Móvil + Meta Quest 3)

```mermaid
flowchart TD
  AURA["Diadema AURA · 8 canales<br/>Fp1, F3, Fz, F4, Cz, Pz, O1, O2 · 250 Hz"]
  EXE["Aura.exe<br/>stream LSL 'AURA' · source_id AuraLSL-"]

  subgraph PC["PC del laboratorio · Test/Simulation/"]
    SEM["semaforo_canales.py<br/>calidad por electrodo cada 1 s"]
    GRAB["grabar_lsl.py<br/>respaldo crudo eeg.csv + marcadores.csv"]
    BEH["behavior_markers.py<br/>LSL MIRAI_Behavior: bloque:* y ar:*"]
    PIPE["realtime_pipeline.py<br/>CAR, EOG, Welch+specparam, Calibración v1/v2, JITAI"]
    WEB["sesion_aura_web.py · Flask --lan<br/>HTTP :8000 (tableros/teléfono) · HTTPS :8443 (Quest WebXR)"]
    DB[("data/mirai.db<br/>sesiones, bloques, ensayos Go/NoGo")]
    RUNS[("runs/&lt;sesión&gt;/<br/>config.json, ventanas.csv, eventos.csv, reporte.md")]
    SCR["espejo_quest.bat · scrcpy<br/>transmisión ADB/Wi-Fi en vivo"]
  end

  DASH["Tablero estándar '/'<br/>sesion_aura.html · protocolo completo + Go/NoGo"]
  ARDASH["Tablero AR '/ar-dashboard'<br/>sesion_ar.html · Zα, activaciones, vista del visor"]
  PHONE["Teléfono · /gng<br/>gonogo.html (tarea SART pre/post)"]
  QUEST["Meta Quest 3 · /ar<br/>ar.html (WebXR immersive-ar + three.js)"]

  AURA -->|"Bluetooth"| EXE
  EXE -->|"LSL AURA"| SEM
  EXE -->|"LSL AURA"| GRAB
  EXE -->|"LSL AURA"| PIPE
  BEH -->|"LSL MIRAI_Behavior"| PIPE
  BEH -->|"ts_lsl"| GRAB

  WEB -->|"lanza y controla"| SEM
  WEB -->|"lanza y controla"| GRAB
  WEB -->|"stdin marcadores"| BEH
  WEB -->|"lanza / Ctrl+Break"| PIPE
  PIPE -->|"stdout biomarcadores y &gt;&gt;&gt; NIVEL n ON/OFF"| WEB
  PIPE --> RUNS

  WEB <-->|"HTTP / SSE"| DASH
  WEB <-->|"HTTP / SSE"| ARDASH
  WEB <-->|"Wi-Fi local, enlace corto"| PHONE
  PHONE -->|"POST ensayos al cerrar bloque"| DB
  WEB -->|"HTTPS :8443 · SSE /api/ar/eventos"| QUEST
  QUEST -->|"POST /api/ar/respuesta (mostrado, cerrado, salir)"| WEB
  QUEST -.->|"cast opcional (getDisplayMedia)"| SCR
  SCR -.->|"ventana 'Visor Quest'"| ARDASH
```

### Diagrama 2: Flujo de procesamiento en tiempo real y ciclo cerrado JITAI → AR

```mermaid
flowchart LR
  IN["Entrada LSL AURA<br/>pull_chunk 250 Hz"] --> FILT["CausalFilter<br/>Butterworth 1–40 Hz + Notch 60 Hz"]
  FILT --> WIN["Ventanas de 6 s<br/>avance (hop) de 1 s"]
  WIN --> QC["Chequeo de calidad (10 s)<br/>descarta canales 0.05–5× mediana σ"]
  QC --> CAR["CAR (AURA real)<br/>re-ref sin Fp1 + invierte Fp1"]
  CAR --> EOG["EogRegression (60 s)<br/>mediana b_c en parpadeos ≥ 80 µV<br/>veto Fp1: 150 → 1000 µV"]
  EOG --> REJ["Rechazo de artefactos<br/>9 segmentos de 2 s > 150 µV<br/>+ EMG 25–40 Hz medido"]
  REJ --> SPEC["spectral_features.py<br/>Welch + specparam 2–30 Hz<br/>bandas IAF ± 2 Hz (R² ≥ 0.75)"]
  SPEC --> CAL["calibration.py<br/>v1 baseline (90 s)<br/>v2 scroll (180 s + mediana móvil 300 s)<br/>EWMA → Zθ, Zα y χ"]

  CAL --> JIT{"jitai.py<br/>Zα ≥ 1.5 (on) / < 1.0 (off)<br/>Bloqueo si χ < μ−3σ y EMG alto<br/>Pausa en gonogo_*"}

  JIT -->|"Zα ≥ 1.5 por 5 s<br/>refractario 60 s"| N1["Nivel 1 · Quest WebXR<br/>Halo naranja periférico en cada ojo<br/>(sin texto, no obstruye el teléfono)"]
  JIT -->|"Zα ≥ 1.5 por 60 s<br/>o N1 repetido en 5 min<br/>máx. 3 / sesión · refr. 300 s"| N2["Nivel 2 · Quest WebXR<br/>Orbe de respiración 2 min (6/min)<br/>botón 'Salir' al alcance de la mano"]

  N1 -->|"ar:mostrado:1 / cerrado:1"| LOG["eventos.csv + Tablero AR<br/>medición de latencia (ms)"]
  N2 -->|"ar:mostrado:2 / ar:salir"| LOG
  LOG -->|"ar:salir vía MIRAI_Behavior"| JIT
```

---

## Módulos y funcionalidades implementadas

### 1. Protocolos de sesión
* **Protocolo completo (`/` — Tablero estándar, 3180 s):**
  | Bloque | Inicio | Duración | Descripción |
  |---|---|---|---|
  | `baseline` | 0 s | 2 min | Ojos abiertos, mirada fija. Calibración de calidad (10 s) y línea base (90 s). |
  | `gonogo_pre` | 120 s | 3 min | Tarea Go/NoGo (SART) en el teléfono del laboratorio. JITAI en pausa. |
  | `scroll` | 300 s | 45 min | Scrolling libre de video corto. Calibración v2 (primeros 3 min) + escalera AR activa. |
  | `gonogo_post` | 3000 s | 3 min | Tarea Go/NoGo (SART) post-exposición. JITAI en pausa. |
* **Protocolo AR directo (`/ar-dashboard` — Tablero AR, 2820 s):** `0 bloque:baseline 120 bloque:scroll` (2 min baseline + 45 min scroll) para pruebas centradas en el ciclo cerrado EEG → Meta Quest 3 (configurable mediante `AR_PLAN` / `AR_DUR` en `web/sesion_ar.html`).
* **Control manual de bloques:** cada bloque avanza pulsando *Continue* desde el tablero, insertando `bloque:pausa` entre etapas para respetar descansos o ajustes sin desfasar los marcadores.

### 2. Procesamiento EEG en tiempo real (`realtime_pipeline.py`, `spectral_features.py`, `calibration.py`)
* **Descubrimiento local cerrado (`lsl_api.cfg`):** `ResolveScope = machine` y selección por nombre + prefijo `source_id` (`AuraLSL-` para AURA real, `mirai-sim-` para emulador).
* **Preprocesamiento causal y CAR:** filtro pasa-banda Butterworth 1–40 Hz (orden 4) + notch 60 Hz ($Q = 30$) con estado entre bloques; re-referencia promedio sin `Fp1` ni canales malos para cancelar el modo común de 60 Hz, e inversión de `Fp1`.
* **Corrección EOG adaptativa (`EogRegression`):** ajusta los coeficientes $b_c$ tras el CAR usando los primeros 60 s limpios y la mediana del cociente canal/`Fp1` en parpadeos con prominencia $\ge 80\ \mu\text{V}$ (umbral de veto en `Fp1` sube de 150 a 1000 µV; desactivable con `--sin-eog`).
* **Separación periódica/aperiódica:** periodograma de Welch por segmentos de 2 s (paso 0.5 s) en ventanas de 6 s (avance 1 s), ajustado con `specparam` en 2–30 Hz ($R^2 \ge 0.75$) sobre las ROI `Fz, Cz` (theta) y `Pz, O1, O2` (alfa).
* **Calibración v1 vs. v2:** **v1 `baseline`** congela $\mu, \sigma_Z$ e IAF al inicio; **v2 `scroll`** recalibra $Z_\alpha$ en los primeros 180 s del scroll y actualiza $\mu_\alpha$ con la mediana móvil de los últimos 300 s suavizados (EWMA $\tau_\alpha = 5\text{ s}$, $\tau_\theta = 60\text{ s}$).
* **Contador de parpadeos (`BlinkCounter`):** filtrado sin desfase (1–10 Hz) sobre `Fp1` crudo con umbral de prominencia recalculado cada 7 min (`--parpadeo-periodo`).

### 3. Motor JITAI y Visor AR en Meta Quest 3 (`jitai.py`, `web/ar.html`, `web/sesion_ar.html`)
* **Escalera AR de dos niveles (`jitai.py`):** histéresis $Z_\alpha \ge 1.5$ / $< 1.0$, prioridad `2 > 1`, pausa automática en `bloque:gonogo_*` y bloqueo de seguridad cuando el exponente aperiódico $\chi < \mu_\chi - 3\sigma_\chi$ coincide con EMG alto.
* **Servidor HTTPS autofirmado (`--lan`):** `sesion_aura_web.py` levanta automáticamente HTTPS (`puerto + 443`: `8443` en sesión normal, `8453` en replay) con certificado local en `data/cert.pem` / `data/key.pem` (generado vía `cryptography`) requerido por **WebXR**.
* **Acceso seguro por clave corta:** `data/quest.txt` genera una URL dedicada para el visor (`https://<IP>:8443/<clave>`) limitada exclusivamente a `/ar`, `/api/ar/*` y `vendor/`.
* **Escena WebXR `immersive-ar` (`web/ar.html` + `three.module.min.js`):**
  * **N1 (Halo periférico):** contorno naranja (`#ff8a1f`) renderizado en la pantalla de cada ojo (bordes superior, inferior y exterior, sin tapar el centro ni el teléfono), con pulso suave de 4 s y sin texto.
  * **N2 (Pausa restaurativa):** orbe luminoso a 0.8 m con animación de respiración (6 ciclos/min = 10 s/ciclo), anillo guía, cuenta regresiva de 2 min y botón *Salir* al alcance de la mano (interacción por índice, pellizco o gatillo, con guarda anti-rebote de 0.9 s).
* **Tablero AR (`/ar-dashboard`, `servidor_ar.bat`):** muestra en una sola pantalla la vista simulada del visor (`ar.html?espejo=1`) o la **vista real por transmisión (`Real view (cast)` via `espejo_quest.bat` / `scrcpy`)**, el biomarcador $Z_\alpha$ en vivo con su curva y umbrales, la lista de activaciones con latencia medida (`ts(ar:mostrado) - ts(nivel:on)`), controles de sesión, semáforo de electrodos y registro.

### 4. Semáforo de electrodos, Go/NoGo, Grabación y Replay
* **Semáforo de electrodos (`semaforo_canales.py`):** mide cada 1 s sobre los últimos 10 s filtrados la $\sigma$ robusta ($1.4826 \cdot \text{MAD}$) y el % de segmentos $> 150\ \mu\text{V}$ (verde $\le 15\ \mu\text{V}$, amarillo $15\text{–}25\ \mu\text{V}$, rojo $> 25\ \mu\text{V}$, plano, riel o $\ge 50\%$ ruido).
* **Tarea Go/NoGo (`web/gonogo.html`, `gonogo_db.py`):** paradigma SART (dígitos 1–9, NoGo = 3, 144 ensayos por bloque en 180 s) ejecutado en el teléfono vía enlace corto, con sincronización tipo NTP al reloj LSL y almacenamiento en SQLite (`data/mirai.db`).
* **Grabación sincronizada (`grabar_lsl.py`):** guarda la señal cruda en `runs/<fecha>_grabacion_<código>/eeg.csv` y `marcadores.csv` con reloj LSL compartido.
* **Replay y auditoría AR (`replay_sesion.py`, `replay_ar.bat`, `revisar_ar.py`):** reproduce grabaciones reales en vivo por LSL en un servidor aislado (puerto `8010` / HTTPS `8453`, base `data/replay.db`) para evaluar calibración v2, latencia de activación hacia el Quest y desconexiones (`PASA` si todas las intervenciones se muestran con $p95 < 1000\text{ ms}$).

---

## Estructura del repositorio

```text
Project/
├── AURA/                                   # SDK y software de la diadema (fuera de git)
├── Documentación/                          # Propuesta, reportes, presentación final y planeación
│   ├── Final Presentation MIRAI Ricardo_Monrreal.pdf   # Presentación final del proyecto
│   ├── Plan_Avances.md                     # Plan metodológico y estrategia de validación
│   ├── Revision_Literatura_Hipotesis.md    # Justificación teórica y referencias
│   ├── Script_2nd_Progress_Report.md       # Guion del 2.º reporte de avance
│   ├── Analisis_Scope_v2.md · Resumen_Sesion_21_10.md · Scope_Dopamine_Scrolling.pdf
│   └── Project Proposal / Progress Report / 2nd Progress Report (.pdf / .pptx)
├── Test/
│   ├── Simulation/                         # Plataforma principal en tiempo real (versión B)
│   │   ├── sesion_aura_web.py              # Servidor Flask (HTTP :8000 + HTTPS :8443 para Quest)
│   │   ├── servidor_web.bat                # Arranque rápido del tablero estándar (/)
│   │   ├── servidor_ar.bat                 # Arranque rápido del tablero AR (/ar-dashboard)
│   │   ├── espejo_quest.bat                # Transmisión en vivo del visor Quest vía scrcpy (ADB/Wi-Fi)
│   │   ├── replay_ar.bat                   # Arranque rápido de replay en puerto 8010/8453
│   │   ├── realtime_pipeline.py            # Pipeline en tiempo real (Pasos 2–7, EOG, blink, reporte)
│   │   ├── spectral_features.py            # Welch + ajuste specparam por ROI
│   │   ├── calibration.py                  # Chequeo de calidad y calibración v1 / v2 (Zα)
│   │   ├── jitai.py                        # Escalera AR de dos niveles (N1 halo, N2 pausa)
│   │   ├── semaforo_canales.py             # Semáforo de calidad por canal cada 1 s
│   │   ├── behavior_markers.py             # Marcadores bloque:* y ar:* por LSL (MIRAI_Behavior)
│   │   ├── grabar_lsl.py                   # Grabación sincronizada eeg.csv + marcadores.csv
│   │   ├── check_lsl_stream.py             # Descubrimiento LSL local (find_stream, find_markers)
│   │   ├── mock_lsl_streamer.py            # Emulador LSL (sintético y replay de datasets/CSV)
│   │   ├── replay_sesion.py                # Replay en vivo de sesiones grabadas en tablero propio
│   │   ├── replay_offline.py               # Validación offline de rechazo y equivalencia
│   │   ├── revisar_ar.py                   # Auditoría de latencia y respuesta AR en eventos.csv
│   │   ├── run_simulation.py               # Benchmark y lanzador automatizado (Paso 7)
│   │   ├── gonogo_db.py                    # Base SQLite (mirai.db) de ensayos Go/NoGo
│   │   ├── sesion_aura.py                  # Interfaz de escritorio anterior (Tkinter)
│   │   ├── test_ar.py · test_calibracion.py · test_eog.py · test_jitai.py · test_gonogo.py
│   │   ├── PLAN_AR_QUEST.md                # Plan de arquitectura y fases AR en Meta Quest 3
│   │   ├── VERSION_B.md                    # Bitácora técnica de validación (Pasos 2–7)
│   │   ├── web/
│   │   │   ├── sesion_aura.html            # Tablero estándar (/)
│   │   │   ├── sesion_ar.html              # Tablero AR (/ar-dashboard)
│   │   │   ├── ar.html                     # Visor WebXR immersive-ar y espejo 3D (/ar)
│   │   │   ├── gonogo.html                 # Tarea Go/NoGo móvil (/gng)
│   │   │   └── vendor/three.module.min.js  # three.js 0.160.0 local (sin internet)
│   │   ├── lsl_api.cfg                     # Descubrimiento LSL limitado a la máquina local
│   │   ├── requirements.txt                # Dependencias Python (incluye flask y cryptography)
│   │   ├── tools/                          # scrcpy para espejo del Quest (fuera de git)
│   │   ├── data/                           # mirai.db, claves y certificados HTTPS (fuera de git)
│   │   └── runs/                           # Registros por sesión y grabaciones (fuera de git)
│   ├── Datasets/                           # Scripts de análisis de datasets públicos
│   │   ├── ds007537/                       # h1_ds007537.py (también lo usa spectral_features.py)
│   │   ├── EEG-SVRec/                      # h1_svrec.py
│   │   ├── Cao2019/                        # h1b_cao2019.py
│   │   └── EEG Dataset 9-10/               # Visor interactivo y guía de canales 10-20
│   ├── Analisis/                           # Reportes y scripts de análisis P01–P13 (fuera de git)
│   │   ├── Reporte_Rapido.md               # Resumen ejecutivo de hipótesis (n = 13)
│   │   ├── Sesiones/                       # analisis_sesiones.py y Analisis_Sesiones_P01-P13.md
│   │   └── EOG_26nov/ · P07_25nov/ · P10_27nov/
│   └── Protocolo/                          # Protocolo y operación
│       ├── Protocolo_Simulacion_Pipeline.md
│       ├── AURA_Configuracion.md
│       └── Plan_App_GoNoGo.md
├── graphify-out/                           # Grafo de conocimiento del repositorio
├── CLAUDE.md
└── README.md
```

---

## Instalación y uso

### 1. Entorno de Python
Python 3.10 o superior (probado con Python 3.14 y `pylsl` 1.18):
```bash
pip install -r Test/Simulation/requirements.txt
pip install pandas matplotlib specparam
```
`specparam` y `pandas` son necesarios para el ajuste espectral de `spectral_features.py` y los análisis de sesiones. `cryptography` (incluido en `requirements.txt`) habilita el servidor HTTPS necesario para WebXR en Meta Quest 3.

### 2. Sesión estándar con AURA y Go/NoGo
1. Abrir `Aura.exe`, conectar la diadema y comprobar la publicación del stream `AURA` (ver `Test/Protocolo/AURA_Configuracion.md`).
2. Ejecutar `Test/Simulation/servidor_web.bat` (o en terminal):
   ```bash
   python Test/Simulation/sesion_aura_web.py --lan
   ```
3. Abrir `http://localhost:8000`, encender el semáforo de electrodos (*Electrodes*), introducir el código del participante, abrir en el teléfono el enlace corto de Go/NoGo y pulsar *Start session*.

### 3. Sesión AR en lazo cerrado con Meta Quest 3
1. Iniciar el servidor con tablero AR haciendo doble clic en `Test/Simulation/servidor_ar.bat` (abre `http://localhost:8000/ar-dashboard`).
2. En el navegador del **Meta Quest 3**, abrir la URL HTTPS mostrada en la tarjeta *Activations* (`https://<IP>:8443/<clave>`), aceptar el certificado local y pulsar **Entrar en AR**.
3. *(Opcional)* Para visualizar en el tablero la transmisión real del passthrough del visor sin cuenta Meta, ejecutar `Test/Simulation/espejo_quest.bat` (por USB-C la primera vez o indicando la IP del Quest) y usar el botón **Real view (cast)** seleccionando la ventana `Visor Quest`.
4. Seleccionar la calibración `v2 · First 3 min of scroll + moving base` e iniciar la sesión.

### 4. Replay de sesiones grabadas, auditoría AR y pruebas
* **Replay completo en el tablero AR (puerto 8010 / HTTPS 8453):**
  ```bash
  Test/Simulation/replay_ar.bat P01
  ```
  o manualmente:
  ```bash
  python Test/Simulation/replay_sesion.py --grabacion P12 --auto --calibracion scroll --lan --esperar
  ```
* **Auditoría de latencia y eventos AR sobre una corrida:**
  ```bash
  python Test/Simulation/revisar_ar.py
  ```
* **Pipeline directo o con emulador sin hardware:**
  ```bash
  python Test/Simulation/mock_lsl_streamer.py
  python Test/Simulation/realtime_pipeline.py --name AURA --source-id mirai-sim-
  python Test/Simulation/realtime_pipeline.py --offline "<ruta>/AURA_RAW___<fecha>.csv"
  ```
* **Pruebas unitarias y de integración del sistema:**
  ```bash
  python Test/Simulation/test_calibracion.py
  python Test/Simulation/test_jitai.py
  python Test/Simulation/test_eog.py
  python Test/Simulation/test_ar.py
  python Test/Simulation/test_gonogo.py
  ```

---

## Logros del proyecto (Hoja de ruta)

- [x] **Fase 1 · Marco teórico y validación en datasets públicos:** análisis completo de `ds007537`, `EEG-SVRec` y control positivo en `Cao 2019` (tónico y fásico).
- [x] **Fase 2 · Pipeline EEG en tiempo real (Versión B):** emulador LSL, filtrado causal, referencia promedio (CAR), corrección EOG por mediana/regresión (`EogRegression`), ajuste `specparam` 2–30 Hz, calibración congelada v1 y adaptativa v2 (`scroll`), contador de parpadeos en `Fp1` y generación automática de `reporte.md`.
- [x] **Fase 3 · Tablero web, semáforo y recolección experimental ($n = 13$):** tablero web en tiempo real (`sesion_aura_web.py`), semáforo por canal (`semaforo_canales.py`), grabador sincronizado (`grabar_lsl.py`) y 13 sesiones completas registradas y analizadas (**P01–P13**).
- [x] **Fase 4 · Tarea Go/NoGo integrada de extremo a extremo:** aplicación móvil (`gonogo.html`), sincronización temporal con reloj LSL, base SQLite (`mirai.db`), exportación CSV y ejecución completa dentro del protocolo experimental P01–P13.
- [x] **Fase 5 · Prototipo AR en lazo cerrado sobre Meta Quest 3:** motor JITAI de 2 niveles por $Z_\alpha$ (`jitai.py`), servidor HTTPS/SSE (`sesion_aura_web.py`), escena WebXR `immersive-ar` con passthrough (`web/ar.html` + `three.js`), tablero AR dedicado (`/ar-dashboard`), espejo en vivo vía `scrcpy` (`espejo_quest.bat`), sistema de replay (`replay_sesion.py`) y auditoría de latencia (`revisar_ar.py`). *Listo para fase piloto/comparativa de eficacia en participantes con visor AR.*

---

## Autor e institución

* **Ricardo Monrreal Pool**  
  *Ingeniería en Datos e Inteligencia Organizacional* — **Universidad del Caribe** (Cancún, México)  
  *Participante del MIRAI Innovation Training Program* (Osaka / Tokio, Japón)
