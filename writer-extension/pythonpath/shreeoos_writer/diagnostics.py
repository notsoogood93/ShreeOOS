"""Small, local-only trace of the panel's UI plumbing.

LibreOffice can deliver UNO calls and paint events very differently depending
on whether its event loop is busy. When the panel stops repainting, the only
useful question is which link in the chain stopped: the HTTP poll, the async
callback, the tick, the label update, or the repaint. This writes one line per
event to the user's temporary directory; nothing leaves the machine.
"""

from __future__ import annotations

import os
import tempfile
import threading
import time
import traceback

PATH = os.path.join(tempfile.gettempdir(), "shreeoos-writer.log")
_LOCK = threading.Lock()
_COUNTS: dict[str, int] = {}


def reset() -> None:
    try:
        with open(PATH, "w", encoding="utf-8") as handle:
            handle.write(f"# ShreeOOS Writer diagnostics {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
    except Exception:
        pass


def log(event: str, **fields) -> None:
    try:
        detail = " ".join(f"{key}={value}" for key, value in fields.items())
        line = f"{time.strftime('%H:%M:%S')} [{threading.current_thread().name}] {event}"
        if detail:
            line += " " + detail
        with _LOCK:
            with open(PATH, "a", encoding="utf-8") as handle:
                handle.write(line + "\n")
    except Exception:
        pass


def log_every(key: str, every: int, event: str, **fields) -> None:
    with _LOCK:
        _COUNTS[key] = _COUNTS.get(key, 0) + 1
        count = _COUNTS[key]
    if count == 1 or count % max(1, every) == 0:
        log(event, n=count, **fields)


def exception(event: str) -> None:
    try:
        log(event, error=traceback.format_exc().replace("\n", " | ")[-600:])
    except Exception:
        pass
