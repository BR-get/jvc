@echo off
setlocal
if "%JVC_SRC%"=="" set "JVC_SRC=D:\Doc\jvc"
set "SCRIPT=%JVC_SRC%\src\jvc_cli.jvav"
if /i "%~1"=="web" (
  shift
  start "" /b cmd /c jvav -f "%JVC_SRC%\src\jvc_web.jvav" -- --host 127.0.0.1 --port 0 %*
  echo JVAV Comments WebUI is starting in a separate window.
  exit /b 0
)
jvav -f "%SCRIPT%" -- %*
