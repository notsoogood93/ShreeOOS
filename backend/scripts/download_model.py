#!/usr/bin/env python3
"""One-shot model downloader for the real Whisper engine.

Run once on the target machine with internet access (e.g. your Windows PC):

    python scripts/download_model.py [--model tiny] [--force]

Downloads the Whisper model into settings.models_dir (default: ~/.shreeoos/models/whisper-<model>)
using faster-whisper's official snapshot downloader. After this the app works fully offline.

Requires internet only for this one download.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

_BACKEND = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_BACKEND))

from config import settings  # noqa: E402

MODEL_SIZES = ["tiny", "tiny.en", "base", "base.en", "small", "small.en",
               "medium", "medium.en", "large-v3", "large-v3-turbo", "large"]


def model_dir(model_size: str) -> Path:
    return settings.models_dir / f"whisper-{model_size}"


def is_installed(model_size: str) -> bool:
    d = model_dir(model_size)
    if not d.exists():
        return False
    return any(d.glob("*.bin")) or (d / "config.json").exists()


def main() -> int:
    parser = argparse.ArgumentParser(description="Download the Whisper model for offline transcription.")
    parser.add_argument("--model", default="tiny", choices=MODEL_SIZES,
                        help="Model size (default: tiny — small download, fast on CPU)")
    parser.add_argument("--force", action="store_true", help="Re-download even if installed")
    parser.add_argument("--hf-token", default=None, help="HF token (only needed for gated models)")
    args = parser.parse_args()

    if is_installed(args.model) and not args.force:
        print(f"Model '{args.model}' is already installed at {model_dir(args.model)}")
        print("Use --force to re-download.")
        return 0

    try:
        from faster_whisper.utils import download_model
    except ImportError:
        print("ERROR: faster-whisper is not installed.")
        print("Install it first: pip install -r requirements-model.txt")
        return 2

    target = model_dir(args.model)
    target.mkdir(parents=True, exist_ok=True)
    print(f"Downloading Whisper model '{args.model}' -> {target}")
    if args.hf_token:
        import os

        os.environ["HF_TOKEN"] = args.hf_token

    try:
        download_model(args.model, output_dir=str(target))
    except Exception as exc:
        print(f"ERROR: model download failed: {exc}")
        print("Check your internet connection and retry. No partial files are recorded as installed.")
        return 2

    if not is_installed(args.model):
        print("ERROR: download completed but the model files are missing.")
        print(f"Expected files in: {target} (model.bin + config.json + tokenizer.json ...)")
        return 3

    total_kb = sum(f.stat().st_size for f in target.rglob("*") if f.is_file()) // 1024
    print(f"Model ready: {target} ({total_kb:,} KB)")
    print("You can now transcribe fully offline.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
