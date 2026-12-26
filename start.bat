@echo off
cd /d "%~dp0"
if not exist .venv\Scripts\activate.bat (
  echo Run setup.bat first.
  pause
  exit /b 1
)
echo You are ready to work. Try: python check_setup.py
cmd /k .venv\Scripts\activate.bat
