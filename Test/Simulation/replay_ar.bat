@echo off
rem Replay de una sesion grabada en el tablero AR (MIRAI 2026, 7 dic) - doble clic = P01; o: replay_ar.bat P07
rem Usa el JITAI y la calibracion del scroll (v2) de hoy: las activaciones se recalculan, no son las de la sesion original.
rem 1. Abre su propio servidor (puerto 8010, base data/replay.db: no toca una sesion real en el 8000) y el tablero
rem    http://localhost:8010/ar-dashboard con la sesion lista y el boton "Play replay" (el EEG aun no corre).
rem 2. Quest: https://<IP>:8453/<clave> (sale en esta consola y en la tarjeta Activations).
rem 3. Transmision: espejo_quest.bat y, en el tablero, Real view -> ventana "Visor Quest".
rem 4. Play replay: corre el EEG en tiempo real; los Continue van solos con los tiempos originales (~55 min con pausas).
rem Ctrl+C en esta ventana cierra todo. La consola es necesaria: el ultimo Continue detiene el pipeline con Ctrl+Break.
setlocal
set "SIM_B=C:\Users\ricar\Documents\Ucaribe\MIRAI 2026\Project\Test\Simulation"
cd /d "%SIM_B%"
set PYTHONIOENCODING=utf-8
set "P=%~1"
if "%P%"=="" set "P=P01"
curl -s -o nul http://localhost:8010/api/estado && (
    echo Ya hay un replay abierto en el puerto 8010. Cierralo antes ^(Ctrl+C en su ventana^).
    pause
    exit /b 1
)
python replay_sesion.py --grabacion %P% --auto --calibracion scroll --lan --esperar
pause
