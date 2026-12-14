@echo off
setlocal
if "%JVC_SRC%"=="" set "JVC_SRC=D:\Doc\jvc"
set "SCRIPT=%JVC_SRC%\src\jvc_cli.jvav"
if /i "%~1"=="web" goto :jvc_web
set "JVC_OUT=%TEMP%\jvc-%RANDOM%-%RANDOM%.out"
jvav -f "%SCRIPT%" -- %* > "%JVC_OUT%" 2>&1
set "JVC_CODE=%ERRORLEVEL%"
findstr /V /B /L /C:"[plugin] Loaded plugin:" /C:"[plugin] Failed to load plugin:" /C:"JVC_EXIT_CODE=" "%JVC_OUT%"
for /f "tokens=1,* delims==" %%A in ('findstr /B /L /C:"JVC_EXIT_CODE=" "%JVC_OUT%"') do set "JVC_CODE=%%B"
del "%JVC_OUT%" >nul 2>nul
exit /b %JVC_CODE%

:jvc_web
shift
set "JVC_WEB_ARGS="
:jvc_web_collect
if "%~1"=="" goto :jvc_web_run
set "JVC_WEB_ARGS=%JVC_WEB_ARGS% %1"
shift
goto :jvc_web_collect
:jvc_web_run
echo Starting JVAV Comments WebUI. Press Ctrl+C to stop.
jvav -f "%JVC_SRC%\src\jvc_web.jvav" -- --host 127.0.0.1 --port 0 --web-root "%JVC_SRC%\web" %JVC_WEB_ARGS%
exit /b %ERRORLEVEL%
