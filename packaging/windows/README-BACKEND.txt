ShreeOOS backend - one-time setup
=================================

Requirements:
  - Windows 10/11 (64-bit)
  - Python 3.11 or 3.12 (64-bit) from https://www.python.org/downloads/windows/
    Tick "Add python.exe to PATH" during installation.
  - Internet for this one-time setup (dependencies + Whisper model).

1. Extract this zip into:
     %LOCALAPPDATA%\ShreeOOS

   The folder layout must be:
     %LOCALAPPDATA%\ShreeOOS\backend\main.py
     %LOCALAPPDATA%\ShreeOOS\Setup-Backend.ps1
     %LOCALAPPDATA%\ShreeOOS\Start-Backend.cmd

2. Open PowerShell in %LOCALAPPDATA%\ShreeOOS and run:
     powershell -ExecutionPolicy Bypass -File .\Setup-Backend.ps1

   For a smaller/faster first download:
     powershell -ExecutionPolicy Bypass -File .\Setup-Backend.ps1 -Model tiny

   For better Marathi accuracy (about 0.5 GB):
     powershell -ExecutionPolicy Bypass -File .\Setup-Backend.ps1 -Model small

3. Reopen LibreOffice Writer and open:
     ShreeOOS > Open ShreeOOS Panel

   The panel should say "Backend: connected". It auto-starts the backend from
   %LOCALAPPDATA%\ShreeOOS\backend.

If the panel still says "not installed":
  - Double-click Start-Backend.cmd and leave the window open.
  - Then press Refresh in the Writer panel.
  - If that works, set these user environment variables and restart Writer:
      SHREEOOS_BACKEND_DIR=%LOCALAPPDATA%\ShreeOOS\backend
      SHREEOOS_BACKEND_CMD="%LOCALAPPDATA%\ShreeOOS\backend\.venv\Scripts\python.exe" -m uvicorn main:app --host 127.0.0.1 --port 8765

Audio formats:
  WAV works without extra tools. MP3/M4A/FLAC transcription decodes through
  faster-whisper's bundled PyAV. System ffmpeg is optional (waveform/metadata
  previews and some conversions); install it with: winget install Gyan.FFmpeg

Everything stays on this PC. The backend only listens on 127.0.0.1.
