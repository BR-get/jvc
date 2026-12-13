@echo off
setlocal
if "%JVC_SRC%"=="" set "JVC_SRC=%~dp0.."
set "SCRIPT=%JVC_SRC%\src\jvc_cli.jvav"
if /i "%~1"=="web" (
  set "SCRIPT=%JVC_SRC%\src\jvc_web.jvav"
  shift
  jvav -f "%SCRIPT%" -- --host 127.0.0.1 --port 0 %*
  exit /b %ERRORLEVEL%
)
if "%JAV_PY%"=="" (
  jvav -f "%SCRIPT%" -- %*
) else (
  "%JAV_PY%" -f "%SCRIPT%" -- %*
)
