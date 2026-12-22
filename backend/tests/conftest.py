"""Test fixtures: env-isolated data dir, fake engine, worker disabled."""
from __future__ import annotations

import os
import sys
import tempfile
from pathlib import Path

_BACKEND = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_BACKEND))

# Set env BEFORE importing any app modules (settings reads env at import time).
_TEST_DATA = Path(tempfile.gettempdir()) / "shreeoos-test-data"
_TEST_DATA.mkdir(parents=True, exist_ok=True)
os.environ["SHREEOOS_DATA_DIR"] = str(_TEST_DATA)
os.environ["SHREEOOS_TRANSCRIPTION_ENGINE"] = "fake"
os.environ["SHREEOOS_DISABLE_WORKER"] = "1"
