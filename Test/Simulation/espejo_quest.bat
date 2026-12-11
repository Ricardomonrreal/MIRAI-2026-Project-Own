@echo off
rem Espejo del Quest para el tablero AR (MIRAI 2026, 7 dic) - sin cuenta Meta, por ADB con scrcpy.
rem Uso:
rem   1a vez / tras reiniciar el Quest: Quest por USB-C, doble clic aqui. Pasa el Quest a Wi-Fi y abre la ventana
rem      "Visor Quest"; luego ya se puede quitar el cable. La IP del Quest aparece en esta consola.
rem   Siguientes veces, sin cable:  espejo_quest.bat 192.168.0.XX   (la IP del Quest)
rem En http://localhost:8000/ar-dashboard -> Real view (cast) -> elegir la ventana "Visor Quest".
rem Solo lectura (--no-control): los clics en la ventana no tocan el visor.
setlocal
set "SCR=%~dp0tools\scrcpy-win64-v5.0.1"
if not exist "%SCR%\scrcpy.exe" (
    echo No esta scrcpy en "%SCR%". Descargar scrcpy-win64-v5.0.1.zip de github.com/Genymobile/scrcpy y descomprimir en tools\.
    pause
    exit /b 1
)

rem Calibrar con el visor puesto: recorte a un ojo y rotacion. Vacio = imagen completa (dos ojos).
rem Ejemplo de la comunidad para Quest 3 (sin verificar aqui): --crop=1920:1080:100:600 --angle=22
set "AJUSTE="
rem 7 dic, error "Pending dequeue output buffer request cancelled": la causa eran servidores de scrcpy de intentos
rem anteriores que seguian vivos en el Quest, cada uno con un encoder de video ocupado (llegaron a ser 4); el nuevo ya
rem no conseguia encoder. Por eso antes de cada intento se cierran (pkill). Bajar la resolucion no ayuda.
set OPC=--no-audio --no-control --no-downsize-on-error --max-fps=30 --max-size=1920 --window-title="Visor Quest" %AJUSTE%

if "%~1"=="" goto usb
set "DEV=%~1"
if "%DEV::=%"=="%DEV%" set "DEV=%DEV%:5555"
:otra
"%SCR%\adb.exe" connect %DEV% >nul 2>&1
"%SCR%\adb.exe" -s %DEV% shell pkill -f com.genymobile.scrcpy >nul 2>&1
"%SCR%\scrcpy.exe" --tcpip=+%~1 %OPC%
rem 0 = cerraste la ventana; otro codigo = se cayo la captura -> reintentar (Ctrl+C para salir)
if not errorlevel 1 goto fin
echo Se cayo la transmision. Reintento en 3 s... (Ctrl+C para salir; en el tablero vuelve a elegir "Visor Quest")
ping -n 4 127.0.0.1 >nul
goto otra

:usb

"%SCR%\adb.exe" start-server >nul 2>&1
"%SCR%\adb.exe" devices | findstr /c:"unauthorized" >nul && (
    echo El Quest pide permiso: ponte el visor y acepta "Permitir depuracion USB" ^(marca "Siempre"^). Luego vuelve a abrir este .bat.
    pause
    exit /b 1
)
rem En Windows "adb devices -l" no muestra "usb:"; -d pregunta por el dispositivo USB directamente.
"%SCR%\adb.exe" -d get-state >nul 2>&1 || (
    echo No hay Quest por USB. Conectalo con el cable USB-C, o usa: espejo_quest.bat ^<IP del Quest^>
    pause
    exit /b 1
)
"%SCR%\adb.exe" -d shell pkill -f com.genymobile.scrcpy >nul 2>&1
"%SCR%\scrcpy.exe" -d --tcpip %OPC%

:fin
if errorlevel 1 pause
