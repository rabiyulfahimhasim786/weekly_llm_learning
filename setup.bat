@echo off
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 (set "PY=py -3") else (set "PY=python")
%PY% -c "import sys; sys.exit(sys.version_info < (3, 11))"
if errorlevel 1 (
  echo Python 3.11 or newer was not found. Install it from https://www.python.org/downloads/
  echo Tick "Add python.exe to PATH" in the installer, then run setup.bat again.
  pause
  exit /b 1
)
if not exist .venv %PY% -m venv .venv
echo Installing packages. This can take a few minutes.
.venv\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 (
  echo Install failed. See TROUBLESHOOTING.md.
  pause
  exit /b 1
)
.venv\Scripts\python.exe make_env.py
echo.
echo Setup finished. Next: put your API key in .env, then double-click start.bat
pause
