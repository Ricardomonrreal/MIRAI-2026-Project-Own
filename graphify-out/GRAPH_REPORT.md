# Graph Report - Project  (2026-12-02)

## Corpus Check
- 37 files · ~162,763 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: .bat 3, (none) 2, .pptx 2)

## Summary
- 914 nodes · 1601 edges · 115 communities (42 shown, 73 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 109 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `7e39eeff`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Demo_processing.py
- 3. Contenido nuevo de la presentación (v2)
- Session
- Versión B — criterio de detección del Paso 3 precisado (29 oct 2026)
- Reporte H1 · Validación en OpenNeuro ds007537
- .refresh_biomarkers
- h1_ds007537.py
- EEGViewer
- replay_offline.py
- replay_sesion.py
- h1b_cao2019.py
- h1_svrec.py
- SessionApp
- Plan de implementación · App móvil Go/NoGo + base de datos de sesiones
- Script — 2nd Progress Report (7 min)
- numpy
- pylsl
- gonogo_db.py
- get
- README: Plataforma Neuroadaptativa AR y procesamiento EEG
- realtime_pipeline.py
- 3. Explicación diapositiva por diapositiva
- Closed-loop neuroadaptive VR platform (v1 general objective)
- 4. Pasos a seguir
- Resumen de sesión MIRAI 2026 (19-21 oct)
- Project Proposal v1: Closed-Loop Neuroadaptive VR Platform for Dopamine Scrolling
- BlinkCounter
- gng
- Plataforma Neuroadaptativa en Realidad Aumentada (AR) y Procesamiento de Señales EEG
- Guía de Uso: Nuevos Canales, Modulación Automática y Datasets EEG
- Reporte H1 · EEG-SVRec (Fase C)
- MIRAI 2026 · Guía de estudio para la exposición de avances (22 oct 2026)
- MIRAI 2026 · ¿La literatura sostiene las hipótesis originales? (22 oct 2026)
- Análisis del Scope v2 y guía de cambios
- Proposal presentation v2 structure (AR title)
- Scope Dopamine Scrolling: biomarcadores de fatiga cognitiva y control inhibitorio
- Configuración de la AURA para MIRAI 2026
- Phasic frontal-midline theta (NoGo-evoked, Fz/FCz)
- Resumen de sesión · MIRAI 2026 (19–21 oct 2026)
- init
- Jitai
- sesion_aura_web.py
- spectral_features.py
- CLAUDE.md
- sys
- grabar_lsl.py
- json
- time
- check_token

## God Nodes (most connected - your core abstractions)
1. `Session` - 33 edges
2. `Análisis del Scope v2 y guía de cambios` - 24 edges
3. `EEGViewer` - 23 edges
4. `main()` - 23 edges
5. `Project Proposal v1: Closed-Loop Neuroadaptive VR Platform for Dopamine Scrolling` - 19 edges
6. `SessionApp` - 18 edges
7. `README: Plataforma Neuroadaptativa AR y procesamiento EEG` - 18 edges
8. `find_stream()` - 16 edges
9. `main()` - 16 edges
10. `CausalFilter` - 15 edges

## Surprising Connections (you probably didn't know these)
- `Closed-loop AR JITAI neuroadaptive platform` --semantically_similar_to--> `Closed-loop neuroadaptive VR platform (v1 general objective)`  [INFERRED] [semantically similar]
  README.md → Documentación/Project Proposal MIRAI Ricardo_Monrreal (1).pdf
- `Tonic up / phasic down theta dissociation with time-on-task` --semantically_similar_to--> `Tonic theta baseline rise vs loss of phasic FM-theta bursts`  [INFERRED] [semantically similar]
  Documentación/Analisis_Scope_v2.md → Documentación/Scope_Dopamine_Scrolling.pdf
- `Tonic posterior alpha (8-13 Hz, Pz/O1/O2)` --semantically_similar_to--> `Posterior alpha rises with accumulated fatigue (O1, O2, Pz)`  [INFERRED] [semantically similar]
  Documentación/Analisis_Scope_v2.md → Documentación/Scope_Dopamine_Scrolling.pdf
- `[x] Paso 5: Calibración Individual Congelada — cerrado 30 oct 2026 con la versión B` --references--> `iaf()`  [INFERRED]
  Test/Protocolo/Protocolo_Simulacion_Pipeline.md → Test/Datasets/ds007537/h1_ds007537.py
- `Flujo esperado (Pasos 2–7)` --references--> `periodic()`  [INFERRED]
  Test/Protocolo/Protocolo_Simulacion_Pipeline.md → Test/Datasets/ds007537/h1_ds007537.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **JITAI intervention mechanisms per detected state** — documentaci_n_analisis_scope_v2_intervention_ladder, documentaci_n_analisis_scope_v2_attention_restoration, documentaci_n_analisis_scope_v2_friction_nudge, documentaci_n_analisis_scope_v2_inhibitory_control_training, documentaci_n_analisis_scope_v2_jitai [EXTRACTED 1.00]
- **Public-dataset H1 validation (ds007537, EEG-SVRec, Cao 2019)** — documentaci_n_resumen_sesion_21_10_ds007537_h1_results, readme_svrec_result, readme_cao2019_result, documentaci_n_analisis_scope_v2_ds007537, documentaci_n_analisis_scope_v2_eeg_svrec, documentaci_n_analisis_scope_v2_cao_2019 [EXTRACTED 1.00]
- **Tonic/phasic hypothesis framework H1-H3** — documentaci_n_analisis_scope_v2_h1, documentaci_n_analisis_scope_v2_h2, documentaci_n_analisis_scope_v2_h3, documentaci_n_analisis_scope_v2_tonic_theta, documentaci_n_analisis_scope_v2_posterior_alpha, documentaci_n_analisis_scope_v2_phasic_fm_theta [EXTRACTED 1.00]

## Communities (115 total, 73 thin omitted)

### Community 0 - "Demo_processing.py"
Cohesion: 0.11
Nodes (8): bids_downloaded(), draw_electrode_map(), is_bids(), main(), numeric_sort_key(), preprocess(), repair_artifacts(), main()

### Community 1 - "3. Contenido nuevo de la presentación (v2)"
Cohesion: 0.07
Nodes (27): 0. Estado actual de `/Tests`, 1. Objetivo central 1: datasets EEG de scrolling / video corto, 2.1 Veredicto general, 2.2 Qué está bien sustentado ✅, 2.3 Qué hay que corregir ⚠️, 2.4 Implicaciones para `Demo_processing.py`, 2. Objetivo central 2: revisión de la teoría, 3. Contenido nuevo de la presentación (v2) (+19 more)

### Community 3 - "Versión B — criterio de detección del Paso 3 precisado (29 oct 2026)"
Cohesion: 0.05
Nodes (25): 🏗️ 1. Arquitectura del Lazo Cerrado Simulado, 📋 2. Pasos de Implementación y Validación Técnica, 📁 3. Estructura de Código a Implementar, 🎧 Adaptación a la diadema AURA, Flujo actual (28 oct 2026: Paso 1 implementado), 🗺️ Flujo actual y flujo esperado (qué archivos se ejecutan), Flujo esperado (Pasos 2–7), [ ] Paso 7: Benchmarking de Latencia y Validación Extremo a Extremo (`run_simulation.py`) (+17 more)

### Community 4 - "Reporte H1 · Validación en OpenNeuro ds007537"
Cohesion: 0.08
Nodes (25): 10. Próximos pasos, 11. Archivos, 1. Resumen, 2. Hipótesis evaluada, 3. Dataset, 4.1 Preprocesado (por sujeto), 4.2 Medidas espectrales (por minuto), 4.3 Marcadores de activación (control de somnolencia) (+17 more)

### Community 5 - ".refresh_biomarkers"
Cohesion: 0.11
Nodes (10): alpha_channels(), band_filter(), band_powers(), biomarker_summary(), cognitive_indices(), compute_psd(), _metrics_from_bp(), PSDWindow (+2 more)

### Community 6 - "h1_ds007537.py"
Cohesion: 0.19
Nodes (12): is_downloaded(), main(), markers(), normalize(), plot(), questionnaires(), report(), slopes() (+4 more)

### Community 8 - "replay_offline.py"
Cohesion: 0.12
Nodes (8): blink_peaks(), Rejector, Windower, eeg_blinks(), equivalence(), et_blinks(), main(), score()

### Community 9 - "replay_sesion.py"
Cohesion: 0.18
Nodes (11): api(), control(), main(), mmss(), originales(), Stream, sync(), tel_bloque() (+3 more)

### Community 10 - "h1b_cao2019.py"
Cohesion: 0.13
Nodes (12): analyse(), epochs(), lapse_fraction(), main(), measures(), phasic(), phasic_report(), plot() (+4 more)

### Community 11 - "h1_svrec.py"
Cohesion: 0.11
Nodes (16): across(), download(), epochs_psd(), holm(), load_session(), main(), measures(), per_video() (+8 more)

### Community 13 - "Plan de implementación · App móvil Go/NoGo + base de datos de sesiones"
Cohesion: 0.12
Nodes (16): 1. Qué se va a construir, 2. Cómo se logra la precisión de tiempo, 3.1 Qué dice la literatura de respaldo (revisado el 16 nov), 3. La tarea (valores definitivos), 4. Base de datos, 5. Cambios en el dashboard, 6.1 Resultado de la Fase 2 (16 nov, navegador de la PC a 60 Hz), 6.2 Resultado de la Fase 3 (16 nov) (+8 more)

### Community 14 - "Script — 2nd Progress Report (7 min)"
Cohesion: 0.12
Nodes (16): 10 · Next Steps — 30 s (6:15 → 6:45), 11 · References + closing — 15 s (6:45 → 7:00), 1 · Cover — 15 s (0:00 → 0:15), 2 · Hypotheses — 35 s (0:15 → 0:50), 3 · Updated Gantt Diagram — 30 s (0:50 → 1:20), 4 · Real-Time Pipeline Design — 45 s (1:20 → 2:05), 5 · LSL Simulation Results — 60 s (2:05 → 3:05), 6 · Live AURA Recordings — 60 s (3:05 → 4:05) (+8 more)

### Community 15 - "numpy"
Cohesion: 0.16
Nodes (10): band_db(), clean(), detect_blinks(), epoch_psd(), et_window(), eyetrack(), iaf(), periodic() (+2 more)

### Community 16 - "pylsl"
Cohesion: 0.21
Nodes (7): [x] Paso 2: Búfer Circular Continuo y Filtrado Causal (`realtime_pipeline.py`) — implementado 28 oct 2026, channel_meta(), find_markers(), find_stream(), main(), CausalFilter, Contador de parpadeos en Fp1 (2 nov)

### Community 17 - "gonogo_db.py"
Cohesion: 0.13
Nodes (8): bloque(), conn(), _filtro(), registros(), resumen(), secuencia(), sesion(), sync()

### Community 18 - "get"
Cohesion: 0.11
Nodes (10): estado(), eventos(), gng_app(), gng_eventos(), gng_exportar(), gng_registros(), gng_resumen(), index() (+2 more)

### Community 19 - "README: Plataforma Neuroadaptativa AR y procesamiento EEG"
Cohesion: 0.16
Nodes (16): Arnau et al. (2021) inverse time-on-task effects on theta, Cao et al. (2019) sustained-attention driving EEG dataset (Figshare 6427334), EEG-SVRec dataset (Zhang et al., SIGIR 2024), Tonic up / phasic down theta dissociation with time-on-task, Yu, Mückschel & Beste (2022) time-on-task theta, Pending: EEG-SVRec pilot, Cao 2019 positive control, pre-registration, own experiment, Real-time proof of concept via eyes-closed alpha (Berger effect), Cao 2019 positive control: tonic theta ~ log RT (rho=+0.50), phasic theta preserved (+8 more)

### Community 20 - "realtime_pipeline.py"
Cohesion: 0.17
Nodes (6): blink_blocks(), blink_gain(), blink_match(), main(), open_run(), write_report_md()

### Community 21 - "3. Explicación diapositiva por diapositiva"
Cohesion: 0.13
Nodes (15): 10 · System Pipeline, 11 · Robust to Negative Results — **la diapositiva más importante para defender el proyecto**, 12 · Gantt, 13 · Next Steps, 14 · References, 1 · Portada — *Closed-Loop Neuroadaptive AR Platform for Dopamine Scrolling*, 2 · Objectives, 3. Explicación diapositiva por diapositiva (+7 more)

### Community 22 - "Closed-loop neuroadaptive VR platform (v1 general objective)"
Cohesion: 0.15
Nodes (16): Attention Restoration Theory restorative micro-break, Enriquez-Geppert et al. (2014) FM-theta neurofeedback, Inhibitory control training + FM-theta neurofeedback (VR Scroll-NoGo), Closed-loop intervention ladder (levels 0-3, refractory 5 min), Just-In-Time Adaptive Intervention (JITAI; Nahum-Shani 2018), Jones et al. (2016) inhibitory control training meta-analysis, Kim et al. (2018) VR craving in internet gaming disorder, Nahum-Shani et al. (2018) JITAI design principles (+8 more)

### Community 23 - "4. Pasos a seguir"
Cohesion: 0.17
Nodes (12): 1. Estado actual, 2. Narrativa de la presentación, 3.1 Separar las dos contribuciones, 3.2 Escenarios y qué hacer en cada uno, 3.3 Recomendaciones para blindar el proyecto, 3. ¿Qué pasa si los resultados son negativos?, 4. Pasos a seguir, Fase 1 · Cerrar la validación ✅ casi completa (+4 more)

### Community 24 - "Resumen de sesión MIRAI 2026 (19-21 oct)"
Cohesion: 0.21
Nodes (16): Drowsiness control with KSS and time of day, OpenNeuro ds007537 (Mishra, Gandhi & Gandhi 2026) smartphone EEG dataset, H1 tonic fatigue hypothesis, Jensen & Mazaheri (2010) alpha gating by inhibition, Tonic posterior alpha (8-13 Hz, Pz/O1/O2), Tonic frontal theta (4-8 Hz, Fz) fatigue marker, Tran et al. (2020) mental fatigue meta-analysis, Wascher et al. (2014) frontal theta and mental fatigue (+8 more)

### Community 25 - "Project Proposal v1: Closed-Loop Neuroadaptive VR Platform for Dopamine Scrolling"
Cohesion: 0.15
Nodes (14): 12-week Gantt (F1-F8), Sharpe & Spooner (2025) Dopamine-scrolling public health, Ahmed (2019) Gen Z smartphone and social media survey, Four-phase development plan and 11-week Gantt, Project Proposal v1: Closed-Loop Neuroadaptive VR Platform for Dopamine Scrolling, Innovation factor v1: closed-loop therapeutic intervention in immersive VR, Digital mental health market ($45B by 2030; 83% Gen Z), Neuroadaptive VR with Focus Index EEG feedback (ISMAR NeuroXR) (+6 more)

### Community 27 - "gng"
Cohesion: 0.24
Nodes (5): gng(), gng_bloque_sync(), gng_ensayos(), gng_iniciar(), fn()

### Community 28 - "Plataforma Neuroadaptativa en Realidad Aumentada (AR) y Procesamiento de Señales EEG"
Cohesion: 0.13
Nodes (15): 1. Clonar el repositorio, 2. Configurar el entorno virtual de Python, 3. Ejecutar los pipelines de análisis, 4. Lanzar el Visor Interactivo de Señales, 🛠️ Arquitectura Tecnológica y Lazo Cerrado, 👤 Autor e Institución, 📊 Avances y Validación Empírica en Datasets Públicos, Brecha Identificada en el Estado del Arte (+7 more)

### Community 29 - "Guía de Uso: Nuevos Canales, Modulación Automática y Datasets EEG"
Cohesion: 0.20
Nodes (9): 1. Canales Objetivo y su Función Neurocientífica, 2. Modulación Automática de Canales, 3. Representación Visual del Montaje 10-20 en la Interfaz, 4. Cómo Buscar y Limpiar Nuevos Datasets, A. Para los archivos actuales de Stroop (`raw_data/Stroop_Data`):, B. Para nuevos datasets limpios (6 canales o con encabezados):, Dónde buscar:, Guía de Uso: Nuevos Canales, Modulación Automática y Datasets EEG (+1 more)

### Community 30 - "Reporte H1 · EEG-SVRec (Fase C)"
Cohesion: 0.22
Nodes (9): 1. Muestra, 2. Resultados, 3. Lectura frente a H1, 4. Implicaciones para MIRAI, 5. Limitaciones, A · Dentro de la sesión (pruebas primarias, Holm), B · Entre sesiones (exploratorio, confundido con el tipo de feed), C · Por video (exploratorio, 11 pruebas) (+1 more)

### Community 31 - "MIRAI 2026 · Guía de estudio para la exposición de avances (22 oct 2026)"
Cohesion: 0.25
Nodes (8): 0. La idea en 30 segundos (apréndela de memoria), 1. Conceptos clave (glosario para no confundirte), 2. Qué pasó en esta sesión (para que no te confundas con versiones viejas), 4. Cómo argumentar "mis exploraciones me dicen qué hacer" (el razonamiento completo), 5. Hoja de cifras (memorízalas), 6. Preguntas difíciles y respuestas cortas, 7. Pendientes antes de presentar, MIRAI 2026 · Guía de estudio para la exposición de avances (22 oct 2026)

### Community 32 - "MIRAI 2026 · ¿La literatura sostiene las hipótesis originales? (22 oct 2026)"
Cohesion: 0.25
Nodes (8): 1. Theta y alfa tónicos aumentan con el tiempo en tarea → **respaldado**, 2. Theta fásico ↓ con fatiga (control inhibitorio) → **respaldo moderado, literatura mixta**, 3. Matices que explican tus resultados (y que la teoría ya predecía), 4. ¿Aplica al scrolling? → **plausible, pero es el hueco de la literatura**, 5. Contraste con tus resultados, 6. Corrección a la reformulación v3, 7. Referencias (verificar páginas/DOI antes de citar en la propuesta), MIRAI 2026 · ¿La literatura sostiene las hipótesis originales? (22 oct 2026)

### Community 33 - "Análisis del Scope v2 y guía de cambios"
Cohesion: 0.24
Nodes (11): Recommended AURA 8-channel montage (Fz FCz F3 F4 Pz O1 O2 Fp1), Baseline normalization (dB / % vs subject baseline), Cognitive Load EEG Dataset (Arithmetic/Stroop, Mendeley kt38js3jv7), Demo_processing.py offline EEG viewer, Análisis del Scope v2 y guía de cambios, Du et al. (2025) short-video polarized content EEG, Hamann & Carstengerdes (2023) simulated-flight mental fatigue EEG-fNIRS, Individual Alpha Frequency (IAF) band definition (+3 more)

### Community 35 - "Proposal presentation v2 structure (AR title)"
Cohesion: 0.20
Nodes (11): Competitor analysis v2 (app blockers, one sec, Muse), Friction / agency intervention (one sec), Grüning et al. (2023) one sec self-nudge app (PNAS), H4 EEG-triggered vs timer-triggered intervention, Kosmyna et al. (2021) AttentivU AR attention BCI, Lukoff et al. (2021) YouTube design and sense of agency, Nguyen et al. (2025) short-form video meta-analysis, Proposal presentation v2 structure (AR title) (+3 more)

### Community 36 - "Scope Dopamine Scrolling: biomarcadores de fatiga cognitiva y control inhibitorio"
Cohesion: 0.25
Nodes (11): Ego depletion / resource-depletion model (failed replication, Hagger 2016), Frontal Alpha Asymmetry (FAA, exploratory approach-motivation index), Harmon-Jones & Gable (2018) frontal asymmetry motivation, Opportunity cost model of effort (Kurzban et al., 2013), Posterior alpha rises with accumulated fatigue (O1, O2, Pz), Scope Dopamine Scrolling: biomarcadores de fatiga cognitiva y control inhibitorio, FAA as inferred gratification 'hook' (left < right frontal alpha), Joint biomarker evolution and inhibitory-control collapse zone (+3 more)

### Community 37 - "Configuración de la AURA para MIRAI 2026"
Cohesion: 0.29
Nodes (6): 1. Ajustes de la interfaz (de arriba a abajo), 2. Semáforo de electrodos (antes de cada sesión), 3. Prueba rápida de calidad: efecto Berger (2 min), 4. Lo que muestra el CSV de prueba (enero 2026, configuración desconocida), 5. Replay del CSV con el emulador, Configuración de la AURA para MIRAI 2026

### Community 38 - "Phasic frontal-midline theta (NoGo-evoked, Fz/FCz)"
Cohesion: 0.22
Nodes (9): Cavanagh & Frank (2014) frontal theta cognitive control, Experimental validation plan (35 min scrolling vs documentary), H2 phasic inhibition hypothesis, H3 tonic-phasic dissociation hypothesis, Pre/post Go/NoGo or Stop-Signal inhibitory probe, Nigbur et al. (2011) theta and cognitive interference, Phasic frontal-midline theta (NoGo-evoked, Fz/FCz), Embedded Scroll-NoGo web feed with LSL markers (+1 more)

### Community 39 - "Resumen de sesión · MIRAI 2026 (19–21 oct 2026)"
Cohesion: 0.33
Nodes (6): 1. Documentos y resultados generados, 2. Decisiones clave, 3. Resultados de H1 en ds007537 (27 sujetos, 10 min de smartphone), 4. Entorno preparado, 5. Pendientes, Resumen de sesión · MIRAI 2026 (19–21 oct 2026)

### Community 40 - "init"
Cohesion: 0.50
Nodes (3): init(), guardado(), main()

### Community 41 - "Jitai"
Cohesion: 0.09
Nodes (4): chi_flat(), Jitai, EogRegression, Paso 6 — motor JITAI (30 oct, cerrado con excepciones)

### Community 48 - "sesion_aura_web.py"
Cohesion: 0.15
Nodes (12): abortar(), act(), bloque_siguiente(), en(), gng_sync(), keep_token(), reporte_abrir(), semaforo_detener() (+4 more)

### Community 50 - "spectral_features.py"
Cohesion: 0.07
Nodes (14): [x] Paso 4: Descomposición Espectral y Extracción con `specparam` — cerrado 30 oct 2026 con la versión B, bad_channels(), Calibration, iaf_from(), rho_sum(), emit_jitai(), on_window(), mem_mb() (+6 more)

### Community 64 - "sys"
Cohesion: 0.20
Nodes (9): add_blink(), inject(), load_aura_csv(), load_file(), load_source(), main(), make_outlet(), montage_1005() (+1 more)

### Community 101 - "json"
Cohesion: 0.48
Nodes (3): main(), selftest(), semaforo()

### Community 107 - "time"
Cohesion: 0.33
Nodes (3): main(), latest_report(), main()

## Knowledge Gaps
- **175 isolated node(s):** `graphify`, `0. La idea en 30 segundos (apréndela de memoria)`, `1. Conceptos clave (glosario para no confundirte)`, `2. Qué pasó en esta sesión (para que no te confundas con versiones viejas)`, `1 · Portada — *Closed-Loop Neuroadaptive AR Platform for Dopamine Scrolling*` (+170 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 447 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **73 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Session` connect `Session` to `sesion_aura_web.py`?**
  _High betweenness centrality (0.056) - this node is a cross-community bridge._
- **What connects `graphify`, `0. La idea en 30 segundos (apréndela de memoria)`, `1. Conceptos clave (glosario para no confundirte)` to the rest of the system?**
  _175 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Demo_processing.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11462450592885376 - nodes in this community are weakly interconnected._
- **Why does `SessionApp` connect `SessionApp` to `Demo_processing.py`?**
  _High betweenness centrality (0.023) - this node is a cross-community bridge._
- **Should `3. Contenido nuevo de la presentación (v2)` be split into smaller, more focused modules?**
  _Cohesion score 0.07407407407407407 - nodes in this community are weakly interconnected._
- **Why does `EEGViewer` connect `EEGViewer` to `Demo_processing.py`, `.refresh_biomarkers`?**
  _High betweenness centrality (0.022) - this node is a cross-community bridge._
- **Should `Session` be split into smaller, more focused modules?**
  _Cohesion score 0.10253699788583509 - nodes in this community are weakly interconnected._