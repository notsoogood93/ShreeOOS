# ShreeOOS — Offline Transcription & Proofing Suite

A privacy-first, **fully offline** desktop application for transcribing, proofing,
and exporting audio — built for Windows 10/11 (x64). No cloud, no telemetry,
no internet required after install. User audio never leaves the machine.

> **Status: Walking Skeleton (M0–M1) + Transcription (M2).** The backend and
> frontend are implemented and tested; M2 (transcription engine + job pipeline +
> frontend panel) is implemented and tested against a deterministic fake engine.
> The real Whisper engine must be installed once on your Windows machine (see
> [First run / model setup](#first-run--model-setup)). The Tauri shell is
> scaffolded but **cannot be built in this sandbox** (no Rust toolchain). See
> [Building the Windows installer](#building-the-windows-installer).

## What works today

- FastAPI backend (Python 3.10+) on 127.0.0.1:8765 — offers:
  - `GET  /health/` — health check
  - `GET  /api/v1/audio/metadata?path=…` — duration / sample rate / channels
  - `GET  /api/v1/audio/waveform?path=…&width=…` — downsampled peak data
  - `POST /api/v1/audio/upload` — multipart upload (dev/browser flow)
  - `GET  /api/v1/audio/stream?path=…` — **range-aware media streaming** (real `<audio>` seek)
- React + TypeScript + Vite frontend:
  - Open audio → metadata → waveform → play/pause/seek
  - WAV files work **without ffmpeg** (pure-Python WAV parser); other formats use ffmpeg when present
  - Backend-offline indicator, error banners, running fully offline
- Transcription pipeline (Milestone 2):
  - `POST /api/v1/transcribe/` — create a job (queued)
  - `GET  /api/v1/transcribe/{job_id}` — poll status / progress / result summary
  - `GET  /api/v1/transcribe/{job_id}/transcript` — word-level transcript with timestamps
  - `GET  /api/v1/models/` and `/api/v1/models/status` — model install status
  - Background worker processes one job at a time (persistent SQLite state, WAL mode)
  - Frontend "Transcribe" panel: status pill, progress bar, word list synced to the player
- Verified in-sandbox: 10 pytest tests pass (5 audio + 5 transcription); `tsc` and
  `vite build` clean; full HTTP stack (health → metadata → waveform → 206 range
  streams → transcribe → transcript) exercised end-to-end.

## What is intentionally NOT implemented yet (Milestones 2–6)

- Real Whisper download + transcription on first run — **cannot run here** (Hugging Face
  is unreachable from this sandbox; the downloader script is ready and honest about
  its own failure). Requires one internet connection on your Windows machine.
- Synced editor with confidence colors, DOCX export, installer, Tauri desktop shell —
  scaffolded; **must be built and tested on Windows**
- Native file-dialog bridge (Tauri plugin) — browser dev uses a file picker instead

## Architecture

```
┌────────────────────────── frontend (React + TS, Vite) ─────────────────────────┐
│  OpenFile ── upload ─┐                                                         │
│  WaveformCanvas      │                                                         │
│  PlayerControls      ├── relative /api/* → Vite (dev) / Tauri (prod, absolute) │
└───────────┬──────────────────────────────────────────────────────────────────┘
            │ 127.0.0.1 only (never leaves the machine)
┌───────────▼────────────────────────────────────────────────────────────────────┐
│  FastAPI (Python) — 127.0.0.1:8765                                               │
│  api/v1/audio  engines/audio_engine  (ffprobe / pure-Python WAV)                │
│  database.py  (SQLite, WAL mode, busy timeout)                                  │
└────────────────────────────────────────────────────────────────────────────────┘
```

## Repository layout

| Path | Owner | Notes |
|------|-------|-------|
| `backend/` | Backend | FastAPI, audio engines, SQLite |
| `frontend/` | Frontend | React + TypeScript + Vite |
| `frontend/src-tauri/` | Tauri shell | 2 platforms to wire (Windows) |
| `docs/` | Spec | Full 20-document specification + roadmap |
| `.github/workflows/` | CI | frontend + backend + Windows smoke (no Tauri build) |

## Quick start (development)

Prerequisites: Node.js 20+, Python 3.10+ with venv.

```bash
# 1. Backend (terminal 1)
cd backend
python -m venv .venv
.venv\Scripts\activate          # Windows /  Linux/macOS: .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --host 127.0.0.1 --port 8765

# 2. Frontend (terminal 2)
cd frontend
npm install
npm run dev
```

Open the page the dev server prints (e.g. <http://127.0.0.1:1420>).
WAV files work end-to-end with **no other dependencies**. MP3/FLAC/M4A etc.
need `ffmpeg` + `ffprobe` on PATH (and must be installed separately).

## Tests and lint

```bash
# backend
cd backend && .venv/bin/python -m pytest -q         # 5 tests
cd backend && .venv/bin/ruff check                   # lint

# frontend
cd frontend && npm run typecheck && npm run build
```

## Offline policy (non-negotiable)

- No telemetry, no analytics, no crash reporting, no update checks.
- No outbound network calls in normal operation. The only network paths are:
  Vite dev server (localhost), Tauri shell (localhost backend), and the
  *opt-in, first-use* Whisper model download (never on every launch).
- The frontend talks to the backend via `127.0.0.1` only.

## First run / model setup

Transcription requires one one-time model download. On your Windows machine:

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt -r requirements-model.txt   # model deps (~100 MB)
python scripts/download_model.py                            # downloads Whisper-tiny (~75 MB)
```

After that the app works **fully offline**. Model files land in
`~/.shreeoos/models/whisper-<size>/`. The `tiny` model is the default (small,
fast on CPU); larger sizes (`base`, `small`, `medium`, `large-v3`) are available
via `--model <size>` for higher accuracy on machines with more RAM.

Note: this sandbox cannot reach Hugging Face, so the downloader has not been
exercised here. It fails honestly by design — no partial model is reported as
installed. The deterministic fake engine (`SHREEOOS_TRANSCRIPTION_ENGINE=fake`)
is for development and tests only and is never used in production runs.

## Building the Windows installer

This requires a Windows 10/11 machine with Node.js 20+, Python 3.10+, Rust
(stable), and the Tauri prerequisites (MSVC build tools, WebView2).

```bash
# on Windows, from the repo root
npm run tauri build
```

You will need to:

1. Pin the exact `tauri` / `tauri-build` / plugin versions in
   `frontend/src-tauri/Cargo.toml` (the values in the scaffold are the spec's
   stated floor, not verified by compiling here).
2. Bundle the Python backend (PyInstaller) or ship it as a separate managed process.
3. Bundle ffmpeg + ffprobe binaries.
4. Build the first real icons with `npm run tauri icon`.

The first end-to-end build from a clean clone is a documented Milestone-1 /
Milestone-5 deliverable, not something claimed to be verified yet.

## Spec & reference

The full specification lives in `docs/` (spec.md, plus the roadmap, task
breakdown, and master checklist). Key decisions recorded there:
Tauri + React 18 + FastAPI + SQLite + faster-whisper (local, offline).
