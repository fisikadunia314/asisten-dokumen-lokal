@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo Lingkungan Python belum dibuat. Baca MULAI-DI-SINI.md.
  pause
  exit /b 1
)
.venv\Scripts\python.exe app.py
pause
