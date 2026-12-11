# Graph Report - Project  (2026-12-07)

## Corpus Check
- 35 files · ~119,886 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: .bat 4, (none) 2, .pptx 2)

## Summary
- 2686 nodes · 5674 edges · 243 communities (73 shown, 170 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 326 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `51ae5b6f`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- 3. Contenido nuevo de la presentación (v2)
- Session
- three.module.min.js
- numpy
- main
- ei
- os
- run_simulation.py
- SessionApp
- ti
- Script — 2nd Progress Report (7 min)
- kr
- gonogo_db.py
- README: Plataforma Neuroadaptativa AR y procesamiento EEG
- realtime_pipeline.py
- 3. Explicación diapositiva por diapositiva
- Closed-loop neuroadaptive VR platform (v1 general objective)
- 4. Pasos a seguir
- Resumen de sesión MIRAI 2026 (19-21 oct)
- Project Proposal v1: Closed-Loop Neuroadaptive VR Platform for Dopamine Scrolling
- vu
- Plataforma Neuroadaptativa en Realidad Aumentada (AR) y Procesamiento de Señales EEG
- oi
- MIRAI 2026 · ¿La literatura sostiene las hipótesis originales? (22 oct 2026)
- Análisis del Scope v2 y guía de cambios
- Proposal presentation v2 structure (AR title)
- Scope Dopamine Scrolling: biomarcadores de fatiga cognitiva y control inhibitorio
- Configuración de la AURA para MIRAI 2026
- Phasic frontal-midline theta (NoGo-evoked, Fz/FCz)
- Resumen de sesión · MIRAI 2026 (19–21 oct 2026)
- Jitai
- 4. Fases
- .setValues
- Yp
- sesion_aura_web.py
- spectral_features.py
- get
- CLAUDE.md
- BlinkCounter
- MIRAI 2026 · Análisis del scope v2 y guía de cambios a la propuesta
- 5. Intervención: cómo justificar AR/VR (y otras tecnologías) para regular el scrolling
- replay_sesion.py
- cr
- Plan de implementación · App móvil Go/NoGo + base de datos de sesiones
- ts
- ta
- pi
- r
- ii
- i
- nr
- ui
- ch
- bi
- ic
- dp
- _p
- np
- xd
- .setAttribute
- .getAttribute
- ad
- e
- up
- gng
- co
- jp
- as
- cs
- jr
- vl
- _s
- .constructor
- jd
- bd
- ld
- vp
- .multiplyScalar
- .copy
- la
- lr
- cp
- .dispose
- .distanceToPoint
- mu
- ec
- .parseObject
- xm
- zp
- a
- gh
- nh
- oa
- eu
- tr
- .constructor
- $l
- Versión B — criterio de detección del Paso 3 precisado (29 oct 2026)
- fu
- ou
- au
- ai
- .subscribe_
- ya
- .fromArray
- tu
- .constructor
- yh
- .constructor
- hd
- t
- hp
- yi
- setValue
- Kn
- zh
- MIRAI 2026 · Guía de estudio para la exposición de avances (22 oct 2026)
- am
- .addEventListener
- .push
- ml
- es
- jh
- im
- ap
- od
- hh
- xs
- mh
- dh
- .constructor
- qh
- ga
- .applyMatrix4
- nu
- .clone
- bc
- .updateMatrices
- ri
- pp
- vd
- rp
- qd
- qu
- qp
- ru
- wh
- id
- zc
- bind
- el
- unbind
- ih
- ko
- oh
- pu
- uc

## God Nodes (most connected - your core abstractions)
1. `ti` - 90 edges
2. `ui` - 76 edges
3. `ei` - 73 edges
4. `cs` - 54 edges
5. `cr` - 49 edges
6. `nr` - 48 edges
7. `ii()` - 40 edges
8. `kr` - 38 edges
9. `Session` - 37 edges
10. `oi()` - 35 edges

## Surprising Connections (you probably didn't know these)
- `Closed-loop AR JITAI neuroadaptive platform` --semantically_similar_to--> `Closed-loop neuroadaptive VR platform (v1 general objective)`  [INFERRED] [semantically similar]
  README.md → Documentación/Project Proposal MIRAI Ricardo_Monrreal (1).pdf
- `Tonic up / phasic down theta dissociation with time-on-task` --semantically_similar_to--> `Tonic theta baseline rise vs loss of phasic FM-theta bursts`  [INFERRED] [semantically similar]
  Documentación/Analisis_Scope_v2.md → Documentación/Scope_Dopamine_Scrolling.pdf
- `Tonic posterior alpha (8-13 Hz, Pz/O1/O2)` --semantically_similar_to--> `Posterior alpha rises with accumulated fatigue (O1, O2, Pz)`  [INFERRED] [semantically similar]
  Documentación/Analisis_Scope_v2.md → Documentación/Scope_Dopamine_Scrolling.pdf
- `[x] Paso 5: Calibración Individual Congelada — cerrado 30 oct 2026 con la versión B` --references--> `load_file()`  [INFERRED]
  Test/Protocolo/Protocolo_Simulacion_Pipeline.md → Test/Simulation/mock_lsl_streamer.py
- `Just-In-Time Adaptive Intervention (JITAI; Nahum-Shani 2018)` --semantically_similar_to--> `Active Inhibitory Engagement`  [INFERRED] [semantically similar]
  Documentación/Analisis_Scope_v2.md → Documentación/Project Proposal MIRAI Ricardo_Monrreal (1).pdf

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **JITAI intervention mechanisms per detected state** — documentaci_n_analisis_scope_v2_intervention_ladder, documentaci_n_analisis_scope_v2_attention_restoration, documentaci_n_analisis_scope_v2_friction_nudge, documentaci_n_analisis_scope_v2_inhibitory_control_training, documentaci_n_analisis_scope_v2_jitai [EXTRACTED 1.00]
- **Public-dataset H1 validation (ds007537, EEG-SVRec, Cao 2019)** — documentaci_n_resumen_sesion_21_10_ds007537_h1_results, readme_svrec_result, readme_cao2019_result, documentaci_n_analisis_scope_v2_ds007537, documentaci_n_analisis_scope_v2_eeg_svrec, documentaci_n_analisis_scope_v2_cao_2019 [EXTRACTED 1.00]
- **Tonic/phasic hypothesis framework H1-H3** — documentaci_n_analisis_scope_v2_h1, documentaci_n_analisis_scope_v2_h2, documentaci_n_analisis_scope_v2_h3, documentaci_n_analisis_scope_v2_tonic_theta, documentaci_n_analisis_scope_v2_posterior_alpha, documentaci_n_analisis_scope_v2_phasic_fm_theta [EXTRACTED 1.00]

## Communities (243 total, 170 thin omitted)

### Community 1 - "3. Contenido nuevo de la presentación (v2)"
Cohesion: 0.20
Nodes (10): 3. Contenido nuevo de la presentación (v2), Slide 10 · Technologies, Slide 11 · Innovation factor, Slide 12 · Gantt (12 semanas; ajusta las fechas a tu calendario), Slide 3 · Scope v2, Slide 5 · Objectives, Slide 6 · State of the Art + Competitor analysis, Slide 7 · System Pipeline (+2 more)

### Community 3 - "three.module.min.js"
Cohesion: 0.03
Nodes (74): _a, aa, ac, ar, bh, bp, br, bs (+66 more)

### Community 4 - "numpy"
Cohesion: 0.09
Nodes (17): [ ] Paso 7: Benchmarking de Latencia y Validación Extremo a Extremo (`run_simulation.py`), add_blink(), inject(), load_aura_csv(), load_file(), load_source(), main(), make_outlet() (+9 more)

### Community 5 - "main"
Cohesion: 0.08
Nodes (14): [x] Paso 4: Descomposición Espectral y Extracción con `specparam` — cerrado 30 oct 2026 con la versión B, blink_match(), main(), emit_jitai(), on_window(), mem_mb(), OfflineInlet, OfflineMarkers (+6 more)

### Community 8 - "os"
Cohesion: 0.14
Nodes (6): etiquetas(), main(), main(), revisar(), main(), evento()

### Community 14 - "Script — 2nd Progress Report (7 min)"
Cohesion: 0.12
Nodes (16): 10 · Next Steps — 30 s (6:15 → 6:45), 11 · References + closing — 15 s (6:45 → 7:00), 1 · Cover — 15 s (0:00 → 0:15), 2 · Hypotheses — 35 s (0:15 → 0:50), 3 · Updated Gantt Diagram — 30 s (0:50 → 1:20), 4 · Real-Time Pipeline Design — 45 s (1:20 → 2:05), 5 · LSL Simulation Results — 60 s (2:05 → 3:05), 6 · Live AURA Recordings — 60 s (3:05 → 4:05) (+8 more)

### Community 15 - "kr"
Cohesion: 0.06
Nodes (7): fi(), gi(), jn(), kr, om, qn(), Yn()

### Community 17 - "gonogo_db.py"
Cohesion: 0.11
Nodes (10): bloque(), conn(), _filtro(), init(), registros(), resumen(), secuencia(), sesion() (+2 more)

### Community 19 - "README: Plataforma Neuroadaptativa AR y procesamiento EEG"
Cohesion: 0.16
Nodes (16): Arnau et al. (2021) inverse time-on-task effects on theta, Cao et al. (2019) sustained-attention driving EEG dataset (Figshare 6427334), EEG-SVRec dataset (Zhang et al., SIGIR 2024), Tonic up / phasic down theta dissociation with time-on-task, Yu, Mückschel & Beste (2022) time-on-task theta, Pending: EEG-SVRec pilot, Cao 2019 positive control, pre-registration, own experiment, Real-time proof of concept via eyes-closed alpha (Berger effect), Cao 2019 positive control: tonic theta ~ log RT (rho=+0.50), phasic theta preserved (+8 more)

### Community 20 - "realtime_pipeline.py"
Cohesion: 0.14
Nodes (12): [x] Paso 2: Búfer Circular Continuo y Filtrado Causal (`realtime_pipeline.py`) — implementado 28 oct 2026, main(), channel_meta(), find_markers(), find_stream(), main(), blink_blocks(), CausalFilter (+4 more)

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
Cohesion: 0.16
Nodes (13): 12-week Gantt (F1-F8), Ahmed (2019) Gen Z smartphone and social media survey, Four-phase development plan and 11-week Gantt, Project Proposal v1: Closed-Loop Neuroadaptive VR Platform for Dopamine Scrolling, Innovation factor v1: closed-loop therapeutic intervention in immersive VR, Digital mental health market ($45B by 2030; 83% Gen Z), Neuroadaptive VR with Focus Index EEG feedback (ISMAR NeuroXR), Generational dopamine-scrolling prevalence statistics (+5 more)

### Community 26 - "vu"
Cohesion: 0.20
Nodes (5): su, _u(), vu(), wu(), yu()

### Community 28 - "Plataforma Neuroadaptativa en Realidad Aumentada (AR) y Procesamiento de Señales EEG"
Cohesion: 0.13
Nodes (15): 1. Clonar el repositorio, 2. Configurar el entorno virtual de Python, 3. Ejecutar los pipelines de análisis, 4. Lanzar el Visor Interactivo de Señales, 🛠️ Arquitectura Tecnológica y Lazo Cerrado, 👤 Autor e Institución, 📊 Avances y Validación Empírica en Datasets Públicos, Brecha Identificada en el Estado del Arte (+7 more)

### Community 32 - "MIRAI 2026 · ¿La literatura sostiene las hipótesis originales? (22 oct 2026)"
Cohesion: 0.25
Nodes (8): 1. Theta y alfa tónicos aumentan con el tiempo en tarea → **respaldado**, 2. Theta fásico ↓ con fatiga (control inhibitorio) → **respaldo moderado, literatura mixta**, 3. Matices que explican tus resultados (y que la teoría ya predecía), 4. ¿Aplica al scrolling? → **plausible, pero es el hueco de la literatura**, 5. Contraste con tus resultados, 6. Corrección a la reformulación v3, 7. Referencias (verificar páginas/DOI antes de citar en la propuesta), MIRAI 2026 · ¿La literatura sostiene las hipótesis originales? (22 oct 2026)

### Community 33 - "Análisis del Scope v2 y guía de cambios"
Cohesion: 0.22
Nodes (12): Recommended AURA 8-channel montage (Fz FCz F3 F4 Pz O1 O2 Fp1), Baseline normalization (dB / % vs subject baseline), Cognitive Load EEG Dataset (Arithmetic/Stroop, Mendeley kt38js3jv7), Demo_processing.py offline EEG viewer, Análisis del Scope v2 y guía de cambios, Du et al. (2025) short-video polarized content EEG, Hamann & Carstengerdes (2023) simulated-flight mental fatigue EEG-fNIRS, Individual Alpha Frequency (IAF) band definition (+4 more)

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

### Community 44 - "4. Fases"
Cohesion: 0.11
Nodes (15): 1. Arquitectura, 2. Lo que ya existe, 3. Contrato de datos, 4. Fases, 5. Protocolo de sesión con el Quest, 6. Riesgos y decisiones abiertas, Fase 0 · Quest y red (Ricardo) · hecha 3 dic, Fase 2 · Página del Quest (Claude, `web/ar.html` + `web/vendor/`) · hecha 3 dic (+7 more)

### Community 45 - ".setValues"
Cohesion: 0.13
Nodes (4): cd, dd, fl, ud

### Community 48 - "sesion_aura_web.py"
Cohesion: 0.09
Nodes (18): abortar(), act(), ar_prueba(), ar_respuesta(), bloque_siguiente(), certificado(), en(), gng_sync() (+10 more)

### Community 50 - "spectral_features.py"
Cohesion: 0.08
Nodes (11): bad_channels(), Calibration, iaf_from(), rho_sum(), _stats(), band_per(), bands(), fit_roi() (+3 more)

### Community 51 - "get"
Cohesion: 0.09
Nodes (13): Fase 1 · Servidor (Claude, `sesion_aura_web.py`) · hecha 3 dic, ar_app(), ar_dashboard(), ar_eventos(), eventos(), gng_app(), gng_eventos(), gng_registros() (+5 more)

### Community 64 - "BlinkCounter"
Cohesion: 0.12
Nodes (4): blink_peaks(), BlinkCounter, EogRegression, Paso 6 — motor JITAI (30 oct, cerrado con excepciones)

### Community 66 - "MIRAI 2026 · Análisis del scope v2 y guía de cambios a la propuesta"
Cohesion: 0.22
Nodes (9): 0. Estado actual de `/Tests`, 1. Objetivo central 1: datasets EEG de scrolling / video corto, 2.1 Veredicto general, 2.2 Qué está bien sustentado ✅, 2.3 Qué hay que corregir ⚠️, 2.4 Implicaciones para `Demo_processing.py`, 2. Objetivo central 2: revisión de la teoría, 6. Bibliografía (APA 7) (+1 more)

### Community 67 - "5. Intervención: cómo justificar AR/VR (y otras tecnologías) para regular el scrolling"
Cohesion: 0.25
Nodes (8): 5.1 La idea clave: el EEG justifica la tecnología, no al revés, 5.2 Cada evento detectado activa un mecanismo distinto, 5.3 Por qué AR para la intervención en el momento (y no VR), 5.4 Escalera de intervención en lazo cerrado, 5.5 El experimento que justifica la tecnología (Estudio 2), 5.6 Alternativas sin XR (válidas para presentar), 5.7 Diapositiva nueva · "Neuroadaptive Intervention", 5. Intervención: cómo justificar AR/VR (y otras tecnologías) para regular el scrolling

### Community 75 - "replay_sesion.py"
Cohesion: 0.15
Nodes (12): api(), control(), grabacion(), main(), mmss(), originales(), Stream, sync() (+4 more)

### Community 80 - "cr"
Cohesion: 0.07
Nodes (3): cr, fc, nl()

### Community 81 - "Plan de implementación · App móvil Go/NoGo + base de datos de sesiones"
Cohesion: 0.12
Nodes (16): 1. Qué se va a construir, 2. Cómo se logra la precisión de tiempo, 3.1 Qué dice la literatura de respaldo (revisado el 16 nov), 3. La tarea (valores definitivos), 4. Base de datos, 5. Cambios en el dashboard, 6.1 Resultado de la Fase 2 (16 nov, navegador de la PC a 60 Hz), 6.2 Resultado de la Fase 3 (16 nov) (+8 more)

### Community 82 - "ts"
Cohesion: 0.15
Nodes (3): rc, ts, i()

### Community 84 - "ta"
Cohesion: 0.05
Nodes (10): bl, _d(), hl(), j(), q(), W(), ta, Tl() (+2 more)

### Community 94 - "r"
Cohesion: 0.33
Nodes (5): da(), r(), fh, r(), Nd

### Community 121 - "bi"
Cohesion: 0.10
Nodes (7): bi, ci(), ia, nc, ph, rh, uh

### Community 135 - "xd"
Cohesion: 0.15
Nodes (4): md(), sd, xd, yd

### Community 139 - "e"
Cohesion: 0.32
Nodes (3): c(), e(), zd

### Community 140 - "up"
Cohesion: 0.12
Nodes (3): St(), mp, up

### Community 141 - "gng"
Cohesion: 0.24
Nodes (5): gng(), gng_bloque_sync(), gng_ensayos(), gng_iniciar(), fn()

### Community 142 - "co"
Cohesion: 0.16
Nodes (22): ao, bo(), co(), Do(), fo(), go(), ho(), jo() (+14 more)

### Community 145 - "cs"
Cohesion: 0.06
Nodes (8): cs, ds, fs, gs, hs, ms, ps, us

### Community 147 - "vl"
Cohesion: 0.18
Nodes (22): s(), A(), B(), F(), H(), O(), P(), V() (+14 more)

### Community 150 - "jd"
Cohesion: 0.17
Nodes (3): jd, lp, op

### Community 153 - "bd"
Cohesion: 0.14
Nodes (5): bd, ed(), pd(), rd, td

### Community 154 - "ld"
Cohesion: 0.21
Nodes (3): fd(), ld, wd

### Community 157 - ".copy"
Cohesion: 0.07
Nodes (17): Ea(), n(), Xt(), kd, ma, A(), qs, ra (+9 more)

### Community 161 - ".dispose"
Cohesion: 0.13
Nodes (11): E(), i(), ka(), i(), li, qa(), C(), R() (+3 more)

### Community 164 - "ec"
Cohesion: 0.10
Nodes (4): ec, em, pa(), Xn()

### Community 168 - "a"
Cohesion: 0.20
Nodes (8): l(), c(), a(), o(), a(), wa, a(), o()

### Community 169 - "gh"
Cohesion: 0.17
Nodes (3): gh, lm, zm

### Community 173 - "tr"
Cohesion: 0.09
Nodes (4): ah, Sc, tr, xc()

### Community 174 - ".constructor"
Cohesion: 0.13
Nodes (10): K(), bt(), Ft(), kt(), Qt(), Rt(), $t(), kl() (+2 more)

### Community 176 - "Versión B — criterio de detección del Paso 3 precisado (29 oct 2026)"
Cohesion: 0.08
Nodes (21): 🏗️ 1. Arquitectura del Lazo Cerrado Simulado, 📋 2. Pasos de Implementación y Validación Técnica, 📁 3. Estructura de Código a Implementar, 🎧 Adaptación a la diadema AURA, Flujo actual (28 oct 2026: Paso 1 implementado), 🗺️ Flujo actual y flujo esperado (qué archivos se ejecutan), Flujo esperado (Pasos 2–7), Protocolo Técnico de Simulación y Pipeline en Tiempo Real (MIRAI 2026) (+13 more)

### Community 177 - "fu"
Cohesion: 0.18
Nodes (6): bu(), fu(), hu, ku(), l(), zu()

### Community 178 - "ou"
Cohesion: 0.17
Nodes (4): ju, lu, ou, xu()

### Community 180 - "ai"
Cohesion: 0.33
Nodes (4): ai(), mi, vi, m()

### Community 182 - "ya"
Cohesion: 0.22
Nodes (9): v(), g(), y(), ya(), f(), p(), u(), x() (+1 more)

### Community 183 - ".fromArray"
Cohesion: 0.10
Nodes (3): _h, jc, kh

### Community 190 - "t"
Cohesion: 0.25
Nodes (7): t(), ba(), c(), n(), l(), o(), a()

### Community 194 - "setValue"
Cohesion: 0.27
Nodes (4): il, A(), ol(), setValue()

### Community 195 - "Kn"
Cohesion: 0.18
Nodes (3): Kn(), lh(), ss()

### Community 197 - "MIRAI 2026 · Guía de estudio para la exposición de avances (22 oct 2026)"
Cohesion: 0.25
Nodes (8): 0. La idea en 30 segundos (apréndela de memoria), 1. Conceptos clave (glosario para no confundirte), 2. Qué pasó en esta sesión (para que no te confundas con versiones viejas), 4. Cómo argumentar "mis exploraciones me dicen qué hacer" (el razonamiento completo), 5. Hoja de cifras (memorízalas), 6. Preguntas difíciles y respuestas cortas, 7. Pendientes antes de presentar, MIRAI 2026 · Guía de estudio para la exposición de avances (22 oct 2026)

### Community 198 - "am"
Cohesion: 0.38
Nodes (3): am(), rm, sm()

### Community 200 - ".addEventListener"
Cohesion: 0.20
Nodes (6): Hn, ja(), s(), ql, b(), T()

### Community 202 - ".push"
Cohesion: 0.15
Nodes (7): cl(), s(), gu(), r(), s(), p(), si()

### Community 203 - "ml"
Cohesion: 0.29
Nodes (6): dl(), gl(), ll(), ml(), rl(), ul()

### Community 209 - "hh"
Cohesion: 0.11
Nodes (7): bm, fm, hh, nm, wm, xh, ym()

### Community 217 - ".applyMatrix4"
Cohesion: 0.15
Nodes (6): c(), Jt(), Yt(), zt(), I(), E()

### Community 219 - ".clone"
Cohesion: 0.15
Nodes (7): h(), tc, Ys(), zl(), h(), l(), zs

## Knowledge Gaps
- **221 isolated node(s):** `e`, `n`, `Vn`, `ni`, `hi` (+216 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1028 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **170 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ui` connect `ui` to `cp`, `.distanceToPoint`, `three.module.min.js`, `.dot`, `nr`, `tr`, `.constructor`, `as`, `jr`, `.getX`, `ic`, `.multiplyScalar`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._
- **What connects `e`, `n`, `Vn` to the rest of the system?**
  _221 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Session` be split into smaller, more focused modules?**
  _Cohesion score 0.08672699849170437 - nodes in this community are weakly interconnected._
- **Why does `ti` connect `ti` to `three.module.min.js`, `xd`, `.setAttribute`, `.getAttribute`, `ad`, `up`, `vl`, `.constructor`, `.getX`, `ld`, `.copy`, `.dispose`, `nh`, `oa`, `eu`, `.setValues`, `.constructor`, `tr`, `.fromArray`, `hd`, `yi`, `.addEventListener`, `jh`, `cr`, `od`, `dh`, `.constructor`, `.clampLength`, `.clone`, `rp`, `bi`?**
  _High betweenness centrality (0.037) - this node is a cross-community bridge._
- **Should `three.module.min.js` be split into smaller, more focused modules?**
  _Cohesion score 0.02531645569620253 - nodes in this community are weakly interconnected._
- **Why does `nr` connect `nr` to `three.module.min.js`, `.parseObject`, `.addEventListener`, `a`, `.push`, `tr`, `.constructor`, `.applyMatrix4`, `t`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **Should `numpy` be split into smaller, more focused modules?**
  _Cohesion score 0.08710801393728224 - nodes in this community are weakly interconnected._