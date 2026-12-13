@echo off
setlocal
if "%JVC_SRC%"=="" set "JVC_SRC=D:\Doc\jvc"
set "SCRIPT=%JVC_SRC%\src\jvc_cli.jvav"
if /i "%~1"=="web" (
  shift
  echo Starting JVAV Comments WebUI. Press Ctrl+C to stop.
  jvav -f "%JVC_SRC%\src\jvc_web.jvav" -- --host 127.0.0.1 --port 0 %*
  exit /b %ERRORLEVEL%
)
jvav -f "%SCRIPT%" -- %*
