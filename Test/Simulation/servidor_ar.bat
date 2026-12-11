@echo off
rem Sesion AURA con el Quest (MIRAI 2026, 4 dic) - doble clic para usarla.
rem Igual que servidor_web.bat (mismo servidor, mismo puerto 8000, siempre --lan), pero abre el tablero AR:
rem http://localhost:8000/ar-dashboard (Za, activaciones y vista del visor; sin Go/NoGo ni etapas).
rem Si el servidor ya estaba encendido (p. ej. con servidor_web.bat), solo abre la pagina: los dos tableros
rem son la misma sesion y pueden estar abiertos a la vez.
rem La consola es necesaria: Detener manda Ctrl+Break al pipeline a traves de ella.
rem Para apagar todo: cerrar esa ventana o Ctrl+C en ella.
rem La direccion del Quest (https://<IP>:8443/<clave>) aparece en la tarjeta Activaciones mientras no haya uno conectado.
rem Si se mueve el proyecto, actualizar SIM_B. Los argumentos extra se pasan a sesion_aura_web.py.
setlocal
set "SIM_B=C:\Users\ricar\Documents\Ucaribe\MIRAI 2026\Project\Test\Simulation"
cd /d "%SIM_B%"
set PYTHONIOENCODING=utf-8
set URL=http://localhost:8000

curl -s -o nul %URL%/api/estado && goto revisar

start "Servidor sesion AURA (cerrar = apagar)" /d "%SIM_B%" /min cmd /k python "%SIM_B%\sesion_aura_web.py" --lan %*

rem Espera hasta 20 s a que responda (la primera vez Flask tarda un poco).
for /l %%i in (1,1,20) do (
    rem ~1 s de espera (timeout falla si la entrada no es un teclado)
    ping -n 2 127.0.0.1 >nul
    curl -s -o nul %URL%/api/estado && goto revisar
)
echo El servidor no respondio en 20 s. Revisa la ventana "Servidor sesion AURA".
pause
exit /b 1

:revisar
rem Un servidor encendido antes del 4 dic no tiene el tablero AR: hay que cerrarlo y volver a abrir este .bat.
curl -s -f -o nul %URL%/ar-dashboard && goto abrir
echo El servidor que esta encendido es de una version anterior y no tiene el tablero AR.
echo Cierra la ventana "Servidor sesion AURA" (sin sesion en curso) y vuelve a abrir servidor_ar.bat.
pause
exit /b 1

:abrir
start "" %URL%/ar-dashboard
