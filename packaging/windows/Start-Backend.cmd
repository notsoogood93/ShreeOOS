@echo off
setlocal
cd /d "%~dp0backend"
if not exist ".venv\Scripts\python.exe" (
  echo Backend is not set up yet. Run Setup-Backend.ps1 first.
  pause
  exit /b 1
)
echo Starting ShreeOOS backend on http://127.0.0.1:8765
echo Keep this window open while using Writer. Close it to stop the backend.
".venv\Scripts\python.exe" -m uvicorn main:app --host 127.0.0.1 --port 8765
pause
