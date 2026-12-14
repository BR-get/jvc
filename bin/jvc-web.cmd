@echo off
setlocal
if "%JVC_SRC%"=="" set "JVC_SRC=%~dp0.."
jvav -f "%JVC_SRC%\src\jvc_web.jvav" -- --host 127.0.0.1 --port 0 --web-root "%JVC_SRC%\web" %*
