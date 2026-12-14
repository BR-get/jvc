#Requires -Version 5.1
<#
.SYNOPSIS
JVAV Comments (jvc) installer.
.DESCRIPTION
Installs jvc runtime files and launchers without requiring the user to clone
this repository. Use: irm https://jvc.jvav-with-u.top/install.ps1 | iex
#>
[CmdletBinding()]
param(
    [string]$InstallDir = '',
    [string]$LocalSource = '',
    [string]$Repo = 'BR-get/jvc',
    [string]$Tag = 'main',
    [switch]$NoPath,
    [switch]$Force
)

$ErrorActionPreference = 'Stop'
$BaseUrl = "https://github.com/$Repo/archive/refs/heads/$Tag.zip"
$RuntimeBase = Join-Path $env:LOCALAPPDATA 'JVAV\jvc'
if ($InstallDir) { $RuntimeBase = Split-Path -Parent $InstallDir }
$BinDir = if ($InstallDir) { $InstallDir } else { Join-Path $RuntimeBase 'bin' }
$SourceDir = Join-Path $RuntimeBase 'src'
$WebDir = Join-Path $RuntimeBase 'web'
$DocsDir = Join-Path $RuntimeBase 'docs'

function Write-Step($message) { Write-Host "`n==> $message" -ForegroundColor Cyan }
function Write-Ok($message) { Write-Host $message -ForegroundColor Green }

function Get-Source {
    if ($LocalSource) {
        if (-not (Test-Path (Join-Path $LocalSource 'src\jvc_cli.jvav'))) {
            throw "LocalSource does not look like a jvc repository: $LocalSource"
        }
        return $LocalSource
    }
    $zip = Join-Path ([IO.Path]::GetTempPath()) 'jvc-source.zip'
    $extract = Join-Path ([IO.Path]::GetTempPath()) ('jvc-source-' + [guid]::NewGuid().ToString('N'))
    Write-Step "Downloading jvc source from $BaseUrl"
    Invoke-WebRequest -UseBasicParsing -Uri $BaseUrl -OutFile $zip -TimeoutSec 120
    Expand-Archive -Force -Path $zip -DestinationPath $extract
    $root = Get-ChildItem $extract -Directory | Select-Object -First 1
    return $root.FullName
}

function Install-Launchers($sourceRoot) {
    New-Item -ItemType Directory -Force -Path $BinDir, $SourceDir, $WebDir, $DocsDir | Out-Null
    Copy-Item -Force (Join-Path $sourceRoot 'src\*.jvav') $SourceDir
    if (Test-Path (Join-Path $sourceRoot 'web\index.html')) {
        Copy-Item -Recurse -Force (Join-Path $sourceRoot 'web\*') $WebDir
    }
    if (Test-Path (Join-Path $sourceRoot 'docs')) {
        Copy-Item -Recurse -Force (Join-Path $sourceRoot 'docs\*') $DocsDir
    }

    $cmd = @"
@echo off
setlocal
set "JVC_SRC=$RuntimeBase"
if not "%JVC_SRC%"=="" set "JVC_SRC=$RuntimeBase"
if /i "%~1"=="web" (
  shift
  echo Starting JVAV Comments WebUI. Press Ctrl+C to stop.
  jvav -f "%JVC_SRC%\src\jvc_web.jvav" -- --host 127.0.0.1 --port 0 --web-root "%JVC_SRC%\web" %*
  exit /b %ERRORLEVEL%
)
set "JVC_OUT=%TEMP%\jvc-%RANDOM%-%RANDOM%.out"
jvav -f "%JVC_SRC%\src\jvc_cli.jvav" -- %* > "%JVC_OUT%" 2>&1
set "JVC_CODE=%ERRORLEVEL%"
findstr /V /B /L /C:"[plugin] Loaded plugin:" /C:"[plugin] Failed to load plugin:" /C:"JVC_EXIT_CODE=" "%JVC_OUT%"
for /f "tokens=1,* delims==" %%A in ('findstr /B /L /C:"JVC_EXIT_CODE=" "%JVC_OUT%"') do set "JVC_CODE=%%B"
del "%JVC_OUT%" >nul 2>nul
exit /b %JVC_CODE%
"@
    [IO.File]::WriteAllText((Join-Path $BinDir 'jvc.cmd'), $cmd, [Text.UTF8Encoding]::new($false))
    $sh = @"
#!/usr/bin/env sh
JVC_SRC="`${JVC_SRC:-$($RuntimeBase -replace '\\','/')}"
if [ "`$1" = "web" ]; then
  shift
  exec jvav -f "`$JVC_SRC/src/jvc_web.jvav" -- --host 127.0.0.1 --port 0 --web-root "`$JVC_SRC/web" "`$@"
fi
JVC_OUT="`$(mktemp "`${TMPDIR:-/tmp}/jvc.XXXXXX")"
jvav -f "`$JVC_SRC/src/jvc_cli.jvav" -- "`$@" >"`$JVC_OUT" 2>&1
JVC_CODE=`$?
grep -v -E '^\[plugin\] (Loaded|Failed to load) plugin:|^JVC_EXIT_CODE=' "`$JVC_OUT"
JVC_MARKER="`$(grep -E '^JVC_EXIT_CODE=' "`$JVC_OUT" | tail -n 1 | cut -d= -f2)"
if [ -n "`$JVC_MARKER" ]; then
  JVC_CODE="`$JVC_MARKER"
fi
rm -f "`$JVC_OUT"
exit "`$JVC_CODE"
"@
    [IO.File]::WriteAllText((Join-Path $BinDir 'jvc'), $sh, [Text.UTF8Encoding]::new($false))
}

function Add-PathEntry {
    if ($NoPath) { return }
    $userPath = [Environment]::GetEnvironmentVariable('Path', 'User')
    $normalized = @($userPath -split ';' | Where-Object { $_ } | ForEach-Object { $_.TrimEnd('\','/').ToLowerInvariant() })
    if ($normalized -notcontains $BinDir.TrimEnd('\','/').ToLowerInvariant()) {
        [Environment]::SetEnvironmentVariable('Path', ($userPath.TrimEnd(';') + ';' + $BinDir), 'User')
        Write-Ok "Added to user PATH: $BinDir"
    }
    $env:Path = "$BinDir;$env:Path"
}

Write-Step "Installing JVAV Comments to $RuntimeBase"
$sourceRoot = Get-Source
Install-Launchers $sourceRoot
Add-PathEntry
Write-Ok "Installed jvc. Open a new terminal and run: jvc init"
