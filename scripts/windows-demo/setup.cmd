@echo off
setlocal EnableExtensions DisableDelayedExpansion
rem Windows 10/11 x64. Run from the extracted kit, with an optional empty target folder.
if /i not "%PROCESSOR_ARCHITECTURE%"=="AMD64" if /i not "%PROCESSOR_ARCHITEW6432%"=="AMD64" (
  echo Windows x64 is required.
  exit /b 1
)
set "MP_ROOT=%LOCALAPPDATA%\MatPilot\demo-14-12-v1"
if not "%~1"=="" set "MP_ROOT=%~f1"
set "MP_KIT=%~dp0"
set "MP_PY=%MP_ROOT%\tools\python.exe"
set "MP_NUGET=%MP_ROOT%\python.3.12.10.nupkg"
set "MP_HASH=0eb85c2dfccccf1b17352de4c397f69194035b7d37149eacc16f1147d93de3b8"
set "MP_CURL=%SystemRoot%\System32\curl.exe"
set "MP_TAR=%SystemRoot%\System32\tar.exe"
set "MP_PS=%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe"
if not exist "%MP_CURL%" goto missing
if not exist "%MP_TAR%" goto missing
if not exist "%MP_ROOT%\" mkdir "%MP_ROOT%"
if not exist "%MP_ROOT%\" exit /b 1
if not exist "%MP_ROOT%\matpilot-demo-v1.marker" (
  dir /a /b "%MP_ROOT%" 2>nul | "%SystemRoot%\System32\findstr.exe" . >nul
  if not errorlevel 1 (
    echo Refusing to write into an unrelated directory. Specify an empty target.
    exit /b 1
  )
  >"%MP_ROOT%\matpilot-demo-v1.marker" echo MatPilot demo dev14
)
if exist "%MP_ROOT%\python.ready" if exist "%MP_PY%" goto prepare
if exist "%MP_NUGET%" call :verify
if exist "%MP_NUGET%" if not errorlevel 1 goto unpack
echo Downloading the private Python runtime from NuGet...
call :download https://api.nuget.org/v3-flatcontainer/python/3.12.10/python.3.12.10.nupkg
if errorlevel 1 call :download https://globalcdn.nuget.org/packages/python.3.12.10.nupkg
if errorlevel 1 (
  echo Could not obtain a verified Python runtime from NuGet.
  exit /b 1
)
:unpack
call :verify
if errorlevel 1 exit /b 1
"%MP_TAR%" -xf "%MP_NUGET%" -C "%MP_ROOT%" tools
if errorlevel 1 exit /b 1
"%MP_PY%" -I -c "import pip,ssl,sys; assert sys.version_info[:3]==(3,12,10)"
if errorlevel 1 exit /b 1
>"%MP_ROOT%\python.ready" echo 3.12.10
:prepare
"%MP_PY%" -I -X utf8 "%MP_KIT%prepare.py" "%MP_ROOT%"
exit /b %errorlevel%
:download
"%MP_CURL%" --disable --fail --silent --show-error --location --proto "=https" --proto-redir "=https" --connect-timeout 12 --max-time 150 --retry 1 -o "%MP_NUGET%" "%~1"
if errorlevel 1 exit /b 1
:verify
"%MP_PS%" -NoProfile -NonInteractive -Command "$ErrorActionPreference='Stop'; $h=[Security.Cryptography.SHA256]::Create(); if ([BitConverter]::ToString($h.ComputeHash([IO.File]::ReadAllBytes($env:MP_NUGET))).Replace('-','') -ne $env:MP_HASH) { exit 1 }"
exit /b %errorlevel%
:missing
echo Requires Windows x64 with the built-in curl.exe and tar.exe.
exit /b 1
