"""LibreOffice Writer dialogs for ShreeOOS.

The main dialog is modeless so it can stay open beside the document while audio
plays. All network work happens on worker threads; UI updates are drained by a
UNO timer on the main thread (UNO is not thread-safe): 250 ms while idle,
50 ms while audio plays so the karaoke highlight keeps up with fast speech.
"""

from __future__ import annotations

import queue
import threading
import time
import traceback

import unohelper
from com.sun.star.view import XSelectionChangeListener

from . import __version__
from . import diagnostics as diag
from . import uno_ui as ui
from .api_client import ApiClient
from .backend_launcher import ensure_backend
from .config import Config, load_config, save_config
from .document_convert import ALL_FORMATS, format_label, is_transcript_format
from .document_ops import (
    apply_font,
    apply_page_margins,
    block_transcript,
    convert_legacy_document,
    convert_selection_legacy,
    cursor_word,
    export_document,
    get_document,
    get_range_backgrounds,
    insert_transcript,
    latest_block,
    restore_range_background,
    save_transcript,
    scroll_range_into_view,
    set_embed_fonts,
    set_range_background,
    transliterate_selection,
    word_range,
)
from .errors import ConflictError, NotFoundError, OfflineError, ShreeOOSError
from .fonts import font_choices, font_family_name, install_font_file
from .formatting import LANGUAGES, format_timestamp, language_label
from .layout import InsertOptions
from .legacy_fonts import available_fonts, load_custom_mapping
from .player import NullPlayer, PlaybackError, Player, UnoMediaPlayer, create_external_player, create_player
from .sync import PlaybackClock, PlaybackSync
from .transcript import Transcript, from_api, load_file

_OPEN_DIALOGS: dict[object, object] = {}

# Approximate one-time download sizes, used only for the status message.
MODEL_DOWNLOAD_GB = {
    "tiny": 0.08,
    "base": 0.15,
    "small": 0.5,
    "medium": 1.5,
    "large-v3": 3.0,
    "large-v3-turbo": 1.6,
}


class _SelectionListener(unohelper.Base, XSelectionChangeListener):
    def __init__(self, callback):
        self.callback = callback

    def selectionChanged(self, event):
        try:
            self.callback()
        except Exception:
            pass

    def disposing(self, event):
        pass


def show_main_dialog(ctx, frame) -> MainDialog | None:
    key = id(frame)
    existing = _OPEN_DIALOGS.get(key)
    if existing is not None:
        try:
            existing.dialog.setVisible(True)
            existing.dialog.toFront()
            return existing
        except Exception:
            _OPEN_DIALOGS.pop(key, None)
    try:
        dialog = MainDialog(ctx, frame)
        _OPEN_DIALOGS[key] = dialog
        return dialog
    except Exception as exc:
        ui.error(ctx, frame.getContainerWindow() if frame else None, f"Could not open ShreeOOS:\n{exc}")
        traceback.print_exc()
        return None


def show_tools_dialog(ctx, frame) -> ToolsDialog | None:
    key = ("tools", id(frame))
    existing = _OPEN_DIALOGS.get(key)
    if existing is not None:
        try:
            existing.dialog.setVisible(True)
            existing.dialog.toFront()
            return existing
        except Exception:
            _OPEN_DIALOGS.pop(key, None)
    try:
        dialog = ToolsDialog(ctx, frame, load_config(), None, None)
        dialog._registry_key = key
        _OPEN_DIALOGS[key] = dialog
        return dialog
    except Exception as exc:
        ui.error(ctx, frame.getContainerWindow() if frame else None, f"Could not open ShreeOOS Tools:\n{exc}")
        traceback.print_exc()
        return None


class MainDialog:
    def __init__(self, ctx, frame):
        self.ctx = ctx
        self.frame = frame
        self.doc = get_document(frame)
        self.config = load_config()
        self.api = ApiClient(self.config.api_url)
        self.transcript: Transcript | None = None
        self.block: dict | None = None
        self.jobs: list[dict] = []
        self.audio_path = ""
        self.job_id = ""
        self.player: Player | None = None
        self.sync: PlaybackSync | None = None
        self.active_word_index: int | None = None
        self._previous_color = None
        self._previous_highlight = None
        self._clock = PlaybackClock()
        self._fallback_tried = False
        self._stall_warned = False
        self._queue: queue.Queue = queue.Queue()
        self._poll_stop = threading.Event()
        self._poll_thread: threading.Thread | None = None
        self._selection_listener = None
        self._selection_suppress = False
        self._last_position = 0.0
        self._duration = 0.0
        self._closed = False
        self._active_word_in_segment = -1
        self._silent_mode = False
        self._silent_start = 0.0
        self._silent_offset = 0.0
        self._model_download_stop = threading.Event()
        self._model_download_thread: threading.Thread | None = None
        self._last_job_status = ""
        self._job_started = 0.0
        self.active_jobs: list[dict] = []

        self.dialog, model = ui.create_dialog(ctx, "ShreeOOS Writer", 486, 632)
        self._build(model)
        self._bind()
        diag.reset()
        diag.log("panel.open", version=__version__)
        self._load_fonts()
        self._restore_document_state()
        ui.on_close(self.dialog, self.dispose)
        self._timer_idle = 0.25
        self._timer_playing = 0.05
        self.timer = ui.Timer(ctx, 250, self._tick, window=self.dialog)
        self.timer.start()
        self.dialog.setVisible(True)
        try:
            self.timer.capture_window()
        except Exception:
            diag.exception("timer.capture")
        if ui.checked(self.dialog, "chk_follow"):
            self._toggle_follow()
        self._refresh_jobs_async()

    # ------------------------------------------------------------------ UI
    def _build(self, model) -> None:
        ui.add_label(model, "heading", f"ShreeOOS Writer {__version__}", 10, 8, 460, 14, bold=True)
        ui.add_label(model, "connection", "Backend: checking…", 10, 24, 460, 12)

        ui.add_group(model, "g_jobs", "Completed transcriptions", 8, 40, 466, 126)
        ui.add_listbox(model, "jobs", [], 16, 54, 448, 74)
        ui.add_button(model, "btn_refresh", "Refresh", 16, 136, 92, 16)
        ui.add_button(model, "btn_load", "Load selected", 114, 136, 112, 16)
        ui.add_button(model, "btn_open", "Open transcript file…", 232, 136, 160, 16)

        ui.add_group(model, "g_job", "Transcribe audio", 8, 172, 466, 136)
        ui.add_textfield(model, "audio_field", "", 16, 186, 340, 16, readonly=True)
        ui.add_button(model, "btn_audio", "Audio file…", 362, 186, 104, 16)
        ui.add_label(model, "lbl_model", "Model", 16, 210, 44, 12)
        ui.add_combo(
            model,
            "model",
            ["tiny", "base", "small", "medium", "large-v3-turbo", "large-v3"],
            62,
            208,
            96,
            16,
            self.config.model_size,
        )
        ui.add_label(model, "lbl_lang", "Language", 172, 210, 62, 12)
        lang_codes = (
            "auto",
            "mr",
            "sa",
            "hi",
            "en",
            "gu",
            "bn",
            "ta",
            "te",
            "kn",
            "ml",
            "pa",
            "ur",
            "ne",
            "ar",
            "zh",
            "ja",
            "ko",
            "ru",
            "fr",
            "de",
            "es",
        )
        self.lang_codes = [k for k in lang_codes if k in LANGUAGES]
        lang_items = [LANGUAGES[k] for k in self.lang_codes]
        default_lang = (
            self.lang_codes.index(self.config.language) if self.config.language in self.lang_codes else 0
        )
        ui.add_combo(model, "language", lang_items, 238, 208, 228, 16, lang_items[default_lang])
        ui.add_button(model, "btn_start", "Start transcription", 16, 234, 138, 16)
        ui.add_button(model, "btn_cancel", "Cancel", 160, 234, 82, 16)
        ui.add_progress(model, "progress", 16, 256, 448, 10)
        ui.add_label(model, "job_status", "Ready.", 16, 270, 448, 22)

        ui.add_group(model, "g_insert", "Insert into document", 8, 314, 466, 190)
        ui.add_checkbox(model, "chk_title", "Title", 16, 328, 74, 14, self.config.include_title)
        ui.add_checkbox(model, "chk_metadata", "Metadata", 98, 328, 100, 14, self.config.include_metadata)
        ui.add_checkbox(
            model, "chk_timestamps", "Timestamps", 206, 328, 116, 14, self.config.include_timestamps
        )
        ui.add_checkbox(
            model, "chk_confidence", "Confidence", 330, 328, 120, 14, self.config.include_confidence
        )
        ui.add_label(model, "lbl_font", "Font", 16, 352, 30, 12)
        ui.add_combo(model, "font", font_choices(), 50, 350, 248, 16, self.config.font_family, readonly=False)
        ui.add_label(model, "lbl_size", "Size", 306, 352, 28, 12)
        ui.add_number(model, "size", self.config.font_size, 338, 350, 54, 16, 1, 6.0, 72.0)
        ui.add_button(model, "btn_font", "Load…", 400, 350, 66, 16)
        ui.add_button(model, "btn_insert", "Insert transcript", 16, 376, 150, 16)
        ui.add_checkbox(model, "chk_at_cursor", "Insert at cursor", 178, 376, 140, 14, False)
        ui.add_label(model, "lbl_title", "Title", 16, 400, 34, 12)
        ui.add_textfield(model, "title", "", 54, 398, 410, 16)
        ui.add_label(model, "lbl_spacing", "Line spacing", 16, 426, 74, 12)
        ui.add_number(model, "spacing", self.config.line_spacing, 96, 424, 54, 16, 2, 0.8, 3.0)
        ui.add_checkbox(
            model,
            "chk_margins",
            "Apply page margins (set in Tools)",
            170,
            426,
            264,
            14,
            self.config.apply_page_margins,
        )
        ui.add_label(
            model,
            "insert_hint",
            "Tip: select Devanagari text and use Tools → Transliterate.",
            16,
            446,
            448,
            28,
        )

        ui.add_group(model, "g_play", "Playback & sync", 8, 510, 466, 90)
        ui.add_button(model, "btn_play", "Play", 16, 524, 84, 16)
        ui.add_button(model, "btn_stop", "Stop", 106, 524, 66, 16)
        ui.add_button(model, "btn_seek", "Seek to cursor", 178, 524, 120, 16)
        ui.add_label(model, "time", "00:00 / 00:00", 306, 526, 150, 12)
        ui.add_checkbox(
            model, "chk_follow", "Click in a word to seek", 16, 546, 230, 14, self.config.follow_playback
        )
        ui.add_checkbox(
            model,
            "chk_scroll",
            "Follow highlighting",
            252,
            546,
            180,
            14,
            getattr(self.config, "follow_highlight_scroll", True),
        )
        ui.add_label(model, "play_status", "Load a transcript to enable playback.", 16, 564, 448, 22)

        ui.add_button(model, "btn_tools", "Tools…", 8, 608, 110, 18)
        ui.add_button(model, "btn_help", "Help", 124, 608, 80, 18)
        ui.add_button(model, "btn_close", "Close", 374, 608, 100, 18)

    def _bind(self) -> None:
        ui.bind_action(self.dialog, "btn_refresh", lambda e: self._refresh_jobs_now())
        ui.bind_action(self.dialog, "btn_load", lambda e: self._load_selected_job_async())
        ui.bind_action(self.dialog, "btn_open", lambda e: self._open_transcript_file())
        ui.bind_action(self.dialog, "btn_audio", lambda e: self._pick_audio())
        ui.bind_action(self.dialog, "btn_start", lambda e: self._start_job())
        ui.bind_action(self.dialog, "btn_cancel", lambda e: self._cancel_job())
        ui.bind_action(self.dialog, "btn_insert", lambda e: self._insert())
        ui.bind_action(self.dialog, "btn_font", lambda e: self._load_font())
        ui.bind_action(self.dialog, "btn_play", lambda e: self._toggle_play())
        ui.bind_action(self.dialog, "btn_stop", lambda e: self._stop_playback())
        ui.bind_action(self.dialog, "btn_seek", lambda e: self._seek_cursor())
        ui.bind_action(
            self.dialog,
            "btn_tools",
            lambda e: ToolsDialog(
                self.ctx, self.frame, self.config, self.transcript, self.block, self.dialog.getPeer()
            ),
        )
        ui.bind_action(self.dialog, "btn_help", lambda e: self._help())
        ui.bind_action(self.dialog, "btn_close", lambda e: self.dispose())
        ui.bind_item(self.dialog, "chk_follow", lambda e: self._toggle_follow())

    def _load_fonts(self) -> None:
        ui.set_items(self.dialog, "font", font_choices())
        ui.set_text(self.dialog, "font", self.config.font_family)

    def _restore_document_state(self) -> None:
        try:
            block = latest_block(self.doc)
            if not block:
                return
            transcript = block_transcript(self.doc, block)
            if transcript is None:
                return
            self.block = block
            self.transcript = transcript
            self.job_id = str(block.get("job_id", ""))
            self.audio_path = str(block.get("audio_path", ""))
            self._duration = float(block.get("duration", 0.0) or 0.0)
            self.sync = PlaybackSync(transcript)
            ui.set_text(self.dialog, "audio_field", self.audio_path)
            ui.set_text(self.dialog, "title", str(block.get("title") or transcript.title))
            ui.set_text(self.dialog, "job_status", f"Restored {transcript.name} from the document.")
            ui.set_text(self.dialog, "play_status", "Press Play to review. Click a word to seek if enabled.")
            ui.set_text(self.dialog, "font", str(block.get("font_family", self.config.font_family)))
            if block.get("font_size"):
                ui.set_number(self.dialog, "size", float(block["font_size"]))
            if block.get("line_spacing"):
                ui.set_number(self.dialog, "spacing", float(block["line_spacing"]))
            if isinstance(block.get("page_margins"), dict):
                self.config.page_margins = dict(block["page_margins"])
            if "apply_page_margins" in block:
                ui.set_checked(self.dialog, "chk_margins", bool(block["apply_page_margins"]))
        except Exception:
            pass

    # ------------------------------------------------------------- threading
    def _run(self, work, on_ok, on_error=None):
        def worker():
            try:
                result = work()
            except Exception as exc:  # noqa: BLE001
                self._queue.put(("error", on_error, exc))
            else:
                self._queue.put(("ok", on_ok, result))

        threading.Thread(target=worker, name="shreeoos-writer-io", daemon=True).start()

    def _tick(self) -> None:
        if self._closed:
            return
        diag.log_every("tick", 4, "ui.tick", q=self._queue.qsize())
        for _ in range(50):
            try:
                kind, callback, payload = self._queue.get_nowait()
            except queue.Empty:
                break
            try:
                if kind == "ok" and callback:
                    callback(payload)
                elif kind == "error":
                    if callback:
                        callback(payload)
                    else:
                        self._show_error(payload)
                elif kind == "job":
                    self._on_job_update(payload)
                elif kind == "model_download":
                    self._on_model_download_update(payload)
                elif kind == "model_ready":
                    self._create_job(payload)
            except Exception:
                traceback.print_exc()
        self._update_playback()

    def _show_error(self, exc: Exception) -> None:
        message = getattr(exc, "message", str(exc))
        ui.error(self.ctx, self.dialog.getPeer(), message)

    # ---------------------------------------------------------------- jobs
    def _refresh_jobs_async(self) -> None:
        ui.set_text(self.dialog, "connection", "Backend: connecting…")
        self._run(self._list_jobs_with_autostart, self._on_jobs, self._on_api_error)

    def _refresh_jobs_now(self) -> None:
        """Refresh on the UI thread.

        This is the escape hatch when the office has stopped delivering the
        async timer callback: a button click still runs, so read the backend
        directly and repaint instead of queueing work that may never run.
        """
        diag.log("refresh.now")
        try:
            data = self._list_jobs_with_autostart()
        except Exception as exc:  # noqa: BLE001
            diag.exception("refresh.now.error")
            self._on_api_error(exc)
            return
        self._on_jobs(data)
        if self.job_id and self._last_job_status not in (
            "complete",
            "completed",
            "failed",
            "cancelled",
        ):
            try:
                self._on_job_update(self.api.get_job(self.job_id))
            except Exception as exc:  # noqa: BLE001
                self._on_api_error(exc)

    def _list_jobs_with_autostart(self) -> dict:
        try:
            return self.api.list_jobs()
        except OfflineError as exc:
            if not self.config.auto_start_backend:
                raise
            status = ensure_backend(self.config.api_url, self.config.backend_command)
            if not status.running:
                raise OfflineError(status.message) from exc
            return self.api.list_jobs()

    def _on_jobs(self, data: dict) -> None:
        all_jobs = data.get("jobs") or []
        self.active_jobs = [j for j in all_jobs if j.get("status") in ("queued", "processing")]
        self.jobs = [j for j in all_jobs if j.get("status") in ("complete", "completed")]
        items = []
        for job in self.jobs:
            lang = language_label(job.get("detected_language") or job.get("language"))
            model = job.get("model_size") or "?"
            items.append(f"{job.get('name') or job.get('job_id')}  —  {lang}, {model}")
        ui.set_items(self.dialog, "jobs", items)
        if items:
            try:
                self.dialog.getControl("jobs").selectItemPos(0, True)
            except Exception:
                pass
        ui.set_text(self.dialog, "connection", f"Backend: connected ({len(self.jobs)} completed)")
        diag.log("jobs.update", active=len(self.active_jobs), completed=len(self.jobs), job=self.job_id[:8])
        if self.job_id and self._last_job_status not in ("complete", "completed", "failed", "cancelled"):
            # Refresh is also a status check for the current job.
            self._run(
                lambda: self.api.get_job(self.job_id),
                self._on_job_update,
                lambda exc: ui.set_text(
                    self.dialog, "job_status", f"Could not read job status: {getattr(exc, 'message', exc)}"
                ),
            )
        elif not self.job_id and self.active_jobs:
            # A panel opened while a job is already running should attach to
            # it, not claim there is nothing to show.
            job = next(
                (j for j in self.active_jobs if j.get("status") == "processing"),
                self.active_jobs[0],
            )
            self.job_id = job.get("job_id", "")
            self.audio_path = job.get("audio_path", self.audio_path)
            if self.audio_path:
                ui.set_text(self.dialog, "audio_field", self.audio_path)
            self._last_job_status = job.get("status", "")
            self._job_started = time.monotonic()
            self._on_job_update(job)
            self._start_polling(self.job_id)
        else:
            ui.set_text(self.dialog, "job_status", "Select a completed transcription, or start a new one.")

    def _on_api_error(self, exc: Exception) -> None:
        message = getattr(exc, "message", str(exc))
        if "not installed" in message or "not found" in message:
            ui.set_text(self.dialog, "connection", "Backend: not installed (see Help)")
        else:
            ui.set_text(self.dialog, "connection", f"Backend: offline — {message[:90]}")
        ui.set_text(self.dialog, "job_status", message)

    def _load_selected_job_async(self) -> None:
        idx = ui.selected_index(self.dialog, "jobs")
        if idx < 0 or idx >= len(self.jobs):
            ui.warn(self.ctx, self.dialog.getPeer(), "Select a completed transcription first.")
            return
        job = self.jobs[idx]
        self.job_id = job["job_id"]
        self.audio_path = job.get("audio_path", "")
        ui.set_text(self.dialog, "audio_field", self.audio_path)
        ui.set_text(self.dialog, "job_status", "Loading transcript…")
        self._run(
            lambda: self.api.get_transcript(self.job_id),
            self._on_transcript,
            self._show_error,
        )

    def _on_transcript(self, data: dict) -> None:
        try:
            transcript = from_api(data)
        except Exception as exc:
            self._show_error(exc)
            return
        self._set_transcript(transcript)
        ui.set_text(
            self.dialog,
            "job_status",
            f"Loaded {transcript.name}: {transcript.word_count} words, {transcript.segment_count} segments.",
        )

    def _set_transcript(self, transcript: Transcript) -> None:
        # A block/highlight left over from a previously inserted transcript
        # must not be reused for this one: word indices would point into
        # the wrong document text and the highlight would land on the
        # wrong words. Insertion (or reopening the document) rebinds it.
        self._clear_highlight()
        self.block = None
        self.transcript = transcript
        self.sync = PlaybackSync(transcript)
        self._duration = transcript.effective_duration()
        self._last_position = 0.0
        self._playback_clock().reset(0.0)
        self._fallback_tried = False
        self._stall_warned = False
        if transcript.audio_path:
            self.audio_path = transcript.audio_path
            ui.set_text(self.dialog, "audio_field", self.audio_path)
        self._close_player()
        ui.set_text(self.dialog, "title", transcript.title)
        ui.set_text(
            self.dialog,
            "play_status",
            "Ready. Press Play — the active word is highlighted live here and, "
            "once inserted, in the document.",
        )
        ui.set_text(self.dialog, "time", f"00:00 / {format_timestamp(self._duration, 'MM:SS')}")
        # Detect the script and suggest a font if the current one is Latin-only.
        ui.set_text(
            self.dialog,
            "insert_hint",
            f"{transcript.segment_count} segments · {language_label(transcript.detected_language or transcript.language)} · {transcript.model_size or 'model ?'}",
        )

    def _pick_audio(self) -> None:
        path = ui.pick_file(self.ctx, self.dialog.getPeer(), "Choose audio", ui.AUDIO_FILTERS)
        if not path:
            return
        self.audio_path = path
        ui.set_text(self.dialog, "audio_field", path)
        self._close_player()
        ui.set_text(
            self.dialog, "play_status", "Audio selected. Transcribe it or insert an existing transcript."
        )

    def _start_job(self) -> None:
        if not self.audio_path:
            ui.warn(self.ctx, self.dialog.getPeer(), "Choose an audio file first.")
            return
        model = ui.text(self.dialog, "model") or self.config.model_size
        self._stop_polling()
        self._stop_model_download()
        ui.set_progress(self.dialog, "progress", 0.0)
        ui.set_text(self.dialog, "job_status", f"Checking model {model}…")
        self._run(
            lambda: self._model_installed(model),
            lambda installed: self._on_model_checked(model, installed),
            self._show_error,
        )

    def _model_installed(self, model: str) -> bool:
        data = self.api.list_models()
        for item in data.get("models", []) if isinstance(data, dict) else []:
            if item.get("model") == model:
                return bool(item.get("installed"))
        return False

    def _on_model_checked(self, model: str, installed: bool) -> None:
        if installed:
            self._create_job(model)
            return
        if not self.config.auto_download_models:
            self._show_error(
                ShreeOOSError(
                    f"Model '{model}' is not installed. Download it once with "
                    f"python backend/scripts/download_model.py --model {model}, "
                    "or enable automatic model downloads.",
                    code="model_missing",
                )
            )
            return
        approximate = MODEL_DOWNLOAD_GB.get(model, 0.5)
        ui.set_text(
            self.dialog,
            "job_status",
            f"Model {model} is not installed. Downloading once (~{approximate:g} GB; "
            "the backend needs internet for this step)…",
        )
        self._run(
            lambda: self.api.start_model_download(model),
            lambda data: self._poll_model_download(model, data),
            self._on_model_download_error,
        )

    def _on_model_download_error(self, exc: Exception) -> None:
        if isinstance(exc, NotFoundError):
            self._show_error(
                ShreeOOSError(
                    "This backend build cannot download models. Update ShreeOOS, or "
                    "run python backend/scripts/download_model.py once.",
                    code="download_unavailable",
                )
            )
            return
        self._show_error(exc)

    def _poll_model_download(self, model: str, data: dict) -> None:
        if data.get("status") == "complete":
            self._create_job(model)
            return
        job_id = data.get("job_id")
        if not job_id:
            self._show_error(ShreeOOSError("The backend did not return a download id."))
            return
        self._model_download_stop.clear()

        def poll() -> None:
            while not self._model_download_stop.is_set():
                try:
                    state = self.api.model_download_status(model, job_id)
                except Exception as exc:  # noqa: BLE001
                    self._queue.put(("error", self._on_model_download_error, exc))
                    return
                self._queue.put(("model_download", None, (model, state)))
                if state.get("status") == "complete":
                    self._queue.put(("model_ready", None, model))
                    return
                if state.get("status") == "failed":
                    self._queue.put(
                        (
                            "error",
                            self._show_error,
                            ShreeOOSError(state.get("error") or f"Could not download model '{model}'."),
                        )
                    )
                    return
                if self._model_download_stop.wait(1.0):
                    return

        self._model_download_thread = threading.Thread(target=poll, name="shreeoos-writer-model", daemon=True)
        self._model_download_thread.start()

    def _on_model_download_update(self, payload: tuple[str, dict]) -> None:
        model, state = payload
        if state.get("status") == "running":
            ui.set_text(self.dialog, "job_status", f"Downloading model {model}…")
            ui.set_progress(self.dialog, "progress", 0.02)

    def _stop_model_download(self) -> None:
        self._model_download_stop.set()
        self._model_download_thread = None

    def _create_job(self, model: str) -> None:
        idx = ui.selected_index(self.dialog, "language")
        if idx < 0:
            idx = 0
        language = self.lang_codes[idx] if 0 <= idx < len(self.lang_codes) else "auto"
        ui.set_progress(self.dialog, "progress", 0.0)
        ui.set_text(self.dialog, "job_status", f"Queuing {model} / {language_label(language)}…")
        self._run(
            lambda: self.api.create_job(self.audio_path, model_size=model, language=language),
            self._on_job_created,
            self._show_error,
        )

    def _on_job_created(self, data: dict) -> None:
        self.job_id = data.get("job_id", "")
        if not self.job_id:
            ui.set_text(self.dialog, "job_status", "The backend did not return a job id.")
            return
        self._last_job_status = "queued"
        self._job_started = time.monotonic()
        ui.set_text(self.dialog, "job_status", "Queued. Waiting for the worker…")
        self._start_polling(self.job_id)

    def _start_polling(self, job_id: str) -> None:
        self._poll_stop.clear()

        def poll():
            while not self._poll_stop.is_set():
                try:
                    job = self.api.get_job(job_id)
                except Exception as exc:  # noqa: BLE001
                    diag.exception("poll.error")
                    self._queue.put(("error", self._show_error, exc))
                    return
                diag.log_every(
                    "poll",
                    4,
                    "poll.job",
                    status=job.get("status"),
                    pct=round(float(job.get("progress") or 0.0) * 100, 1),
                )
                self._queue.put(("job", job))
                self.timer.wake()
                if job.get("status") in ("complete", "failed", "cancelled"):
                    return
                if self._poll_stop.wait(0.7):
                    return

        self._poll_thread = threading.Thread(target=poll, name="shreeoos-writer-jobs", daemon=True)
        self._poll_thread.start()

    def _stop_polling(self) -> None:
        self._poll_stop.set()
        self._poll_thread = None

    def _on_job_update(self, job: dict) -> None:
        status = job.get("status", "")
        diag.log(
            "job.update",
            job=(job.get("job_id") or "")[:8],
            status=status,
            pct=round(float(job.get("progress") or 0.0) * 100, 1),
        )
        self._last_job_status = status
        progress = float(job.get("progress", 0.0) or 0.0)
        if progress > 1.0:
            progress /= 100.0
        progress = max(0.0, min(progress, 1.0))
        ui.set_progress(self.dialog, "progress", progress)
        if status in ("queued", "processing"):
            elapsed = int(max(0.0, time.monotonic() - getattr(self, "_job_started", 0.0)))
            if status == "processing" and elapsed:
                ui.set_text(
                    self.dialog,
                    "job_status",
                    f"Processing… {int(progress * 100)}% ({elapsed}s; CPU may take several minutes)",
                )
            elif status == "queued" and self._blocking_job(job):
                blocker = self._blocking_job(job)
                name = (blocker.get("name") or blocker.get("job_id") or "another job")[:48]
                bpct = int(float(blocker.get("progress") or 0.0) * 100)
                ui.set_text(
                    self.dialog,
                    "job_status",
                    f"Queued behind “{name}” (processing {bpct}%). "
                    f"Waited {elapsed}s; starts when that job finishes.",
                )
            else:
                ui.set_text(
                    self.dialog,
                    "job_status",
                    f"{status.title()}… {int(progress * 100)}%" + (f" ({elapsed}s)" if elapsed else ""),
                )
            return
        if status in ("complete", "completed"):
            ui.set_progress(self.dialog, "progress", 1.0)
            ui.set_text(self.dialog, "job_status", "Complete. Loading transcript…")
            self.audio_path = job.get("audio_path", self.audio_path)
            self._run(
                lambda: self.api.get_transcript(job["job_id"]),
                self._on_transcript,
                self._show_error,
            )
            return
        if status == "cancelled":
            ui.set_text(self.dialog, "job_status", "Cancelled.")
            return
        ui.set_text(self.dialog, "job_status", f"Failed: {job.get('error') or 'unknown error'}")

    def _blocking_job(self, job: dict) -> dict | None:
        for other in self.active_jobs:
            if other.get("status") == "processing" and other.get("job_id") != job.get("job_id"):
                return other
        return None

    def _cancel_job(self) -> None:
        if not self.job_id:
            return
        self._run(
            lambda: self.api.cancel_job(self.job_id),
            lambda job: ui.set_text(self.dialog, "job_status", f"Job {job.get('status')}."),
            self._on_cancel_error,
        )

    def _on_cancel_error(self, exc: Exception) -> None:
        if isinstance(exc, ConflictError):
            # The job already reached a terminal state. Show that state (and
            # the backend's error) instead of a misleading modal.
            self._run(
                lambda: self.api.get_job(self.job_id),
                self._on_job_update,
                self._show_error,
            )
            return
        self._show_error(exc)

    def _open_transcript_file(self) -> None:
        path = ui.pick_file(self.ctx, self.dialog.getPeer(), "Open transcript", ui.TRANSCRIPT_FILTERS)
        if not path:
            return
        try:
            transcript = load_file(path, duration=self._duration)
        except Exception as exc:
            self._show_error(exc)
            return
        self._set_transcript(transcript)
        ui.set_text(self.dialog, "job_status", f"Imported {transcript.name} ({transcript.source}).")

    # ---------------------------------------------------------------- insert
    def _insert_options(self) -> InsertOptions:
        return InsertOptions(
            include_title=ui.checked(self.dialog, "chk_title"),
            title=ui.text(self.dialog, "title"),
            include_metadata=ui.checked(self.dialog, "chk_metadata"),
            include_timestamps=ui.checked(self.dialog, "chk_timestamps"),
            timestamp_format=self.config.timestamp_format,
            include_confidence=ui.checked(self.dialog, "chk_confidence"),
            confidence_threshold=self.config.confidence_threshold,
            font_family=ui.text(self.dialog, "font") or self.config.font_family,
            font_size=ui.number(self.dialog, "size", self.config.font_size),
            line_spacing=ui.number(self.dialog, "spacing", self.config.line_spacing),
            page_margins=dict(self.config.page_margins),
            apply_page_margins=ui.checked(self.dialog, "chk_margins"),
            rtl_mode=self.config.rtl_mode,
            highlight_color=self.config.highlight_color,
            embed_fonts=self.config.embed_fonts,
        )

    def _insert(self) -> None:
        if self.transcript is None:
            ui.warn(self.ctx, self.dialog.getPeer(), "Load or transcribe something first.")
            return
        options = self._insert_options()
        try:
            insert_transcript(
                self.doc,
                self.transcript,
                options,
                font_family=options.font_family,
                font_size=options.font_size,
                at_cursor=ui.checked(self.dialog, "chk_at_cursor"),
            )
            self.block = latest_block(self.doc)
            rebuilt = block_transcript(self.doc, self.block) if self.block else None
            if rebuilt is not None:
                self.sync = PlaybackSync(rebuilt)
            self._save_settings()
            ui.set_text(
                self.dialog,
                "job_status",
                f"Inserted {self.transcript.word_count} words. Press Play to review.",
            )
            ui.set_text(
                self.dialog, "play_status", "Live highlighting is on. Click a word to seek if enabled."
            )
        except Exception as exc:
            self._show_error(exc)

    def _save_settings(self) -> None:
        try:
            self.config.model_size = ui.text(self.dialog, "model") or self.config.model_size
            idx = ui.selected_index(self.dialog, "language")
            if 0 <= idx < len(self.lang_codes):
                self.config.language = self.lang_codes[idx]
            self.config.font_family = ui.text(self.dialog, "font") or self.config.font_family
            self.config.font_size = ui.number(self.dialog, "size", self.config.font_size)
            self.config.line_spacing = ui.number(self.dialog, "spacing", self.config.line_spacing)
            self.config.apply_page_margins = ui.checked(self.dialog, "chk_margins")
            self.config.include_title = ui.checked(self.dialog, "chk_title")
            self.config.include_metadata = ui.checked(self.dialog, "chk_metadata")
            self.config.include_timestamps = ui.checked(self.dialog, "chk_timestamps")
            self.config.include_confidence = ui.checked(self.dialog, "chk_confidence")
            self.config.follow_playback = ui.checked(self.dialog, "chk_follow")
            self.config.follow_highlight_scroll = ui.checked(self.dialog, "chk_scroll")
            save_config(self.config)
        except Exception:
            pass

    def _load_font(self) -> None:
        path = ui.pick_file(self.ctx, self.dialog.getPeer(), "Load a font file", ui.FONT_FILTERS)
        if not path:
            return
        try:
            installed = install_font_file(path)
            family = font_family_name(installed) or installed.stem
            ui.set_items(self.dialog, "font", font_choices([family]))
            ui.set_text(self.dialog, "font", family)
            ui.info(
                self.ctx,
                self.dialog.getPeer(),
                f"Installed '{family}'.\n\nIf it does not appear in the font box, restart "
                "LibreOffice once so the font list refreshes.",
            )
        except Exception as exc:
            self._show_error(exc)

    # -------------------------------------------------------------- playback
    def _ensure_player(self) -> Player | None:
        if self.transcript is None:
            ui.warn(self.ctx, self.dialog.getPeer(), "Load a transcript first.")
            return None
        if self.player is not None and not isinstance(self.player, NullPlayer):
            return self.player
        if not self.audio_path:
            ui.warn(self.ctx, self.dialog.getPeer(), "No audio file is associated with this transcript.")
            return None
        self._close_player()
        try:
            self.player = create_player(self.ctx, self.audio_path, self._duration)
            ui.set_text(self.dialog, "play_status", f"Audio: {self.player.backend}")
        except PlaybackError as exc:
            self.player = None
            ui.set_text(self.dialog, "play_status", "Audio unavailable. Highlighting follows the clock.")
            ui.warn(self.ctx, self.dialog.getPeer(), str(exc))
            return None
        return self.player

    def _playback_clock(self) -> PlaybackClock:
        clock = getattr(self, "_clock", None)
        if clock is None:
            clock = PlaybackClock()
            self._clock = clock
        return clock

    def _set_fast_timer(self, fast: bool) -> None:
        """Tick at 50 ms while playing so short words are not skipped.

        The old fixed 250 ms tick (when the AsyncCallback was delivered at
        all) jumped over fast-spoken words and made the highlight lag or
        freeze on short utterances.
        """
        timer = getattr(self, "timer", None)
        if timer is None:
            return
        timer.interval = getattr(self, "_timer_playing", 0.05) if fast else getattr(self, "_timer_idle", 0.25)
        if fast:
            try:
                timer.wake()
            except Exception:
                pass

    def _is_playing_now(self) -> bool:
        if getattr(self, "_silent_mode", False):
            return True
        if self.player is not None and not isinstance(self.player, NullPlayer):
            try:
                return bool(self.player.is_playing())
            except Exception:
                return False
        return False

    def _begin_playback_ui(self) -> None:
        self._fallback_tried = False
        self._stall_warned = False
        self._set_fast_timer(True)
        ui.set_text(self.dialog, "btn_play", "Pause")
        # Highlight the first word immediately instead of waiting one tick.
        self._update_playback()

    def _toggle_play(self) -> None:
        if self._is_playing_now():
            self._pause_playback()
            return
        if getattr(self, "_silent_mode", False):
            # Resume the silent clock from where it was paused.
            self._silent_start = time.monotonic()
            self._silent_offset = self._last_position
            self._begin_playback_ui()
            return
        player = self._ensure_player()
        if player is None:
            # Silent review mode: advance the sync clock without sound.
            self._silent_play()
            return
        try:
            pos = player.position()
            if self._duration and pos >= self._duration - 0.2:
                pos = 0.0
            self._playback_clock().seek(pos, time.monotonic())
            player.play(pos)
        except PlaybackError as exc:
            self._show_error(exc)
            return
        self._begin_playback_ui()

    def _pause_playback(self) -> None:
        self._last_position = self._position()
        if getattr(self, "_silent_mode", False):
            self._silent_mode = False
            self.player = None
        elif self.player is not None:
            try:
                self.player.pause()
            except Exception:
                pass
        self._playback_clock().reset(self._last_position, now=time.monotonic())
        self._set_fast_timer(False)
        ui.set_text(self.dialog, "btn_play", "Play")
        ui.set_text(self.dialog, "play_status", "Paused. Press Play to resume.")

    def _silent_play(self) -> None:
        self._silent_start = time.monotonic()
        self._silent_offset = self._last_position
        self.player = NullPlayer()
        self._silent_mode = True
        self._begin_playback_ui()
        ui.set_text(
            self.dialog,
            "play_status",
            "Silent review (no audio backend): " + self._caption(self._last_position),
        )

    def _caption(self, position: float) -> str:
        if self.sync is None:
            return ""
        try:
            return self.sync.caption_at(position)
        except Exception:
            return ""

    def _stop_playback(self) -> None:
        if self.player is not None:
            try:
                self.player.stop()
            except Exception:
                pass
        self._clear_highlight()
        self._last_position = 0.0
        self._silent_mode = False
        self._playback_clock().reset(0.0, now=time.monotonic())
        self._fallback_tried = False
        self._stall_warned = False
        self._set_fast_timer(False)
        ui.set_text(self.dialog, "btn_play", "Play")
        ui.set_text(self.dialog, "time", f"00:00 / {format_timestamp(self._duration, 'MM:SS')}")
        ui.set_text(self.dialog, "play_status", "Stopped. Press Play to review the audio.")
        if self.sync is not None:
            self.sync.reset()

    def _close_player(self) -> None:
        if self.player is not None:
            try:
                self.player.close()
            except Exception:
                pass
        self.player = None
        self._silent_mode = False
        self._playback_clock().reset(self._last_position, now=time.monotonic())
        self._set_fast_timer(False)

    def _position(self) -> float:
        if getattr(self, "_silent_mode", False):
            return min(
                self._duration or 1e12,
                self._silent_offset + (time.monotonic() - self._silent_start),
            )
        if self.player is not None and not isinstance(self.player, NullPlayer):
            try:
                reported = self.player.position()
            except Exception:
                return self._last_position
            # Trust the backend while it advances; if its position freezes
            # (silent/broken LibreOffice media backend), synthesise from
            # the wall clock so highlighting keeps pace with the audio.
            return self._playback_clock().observe(reported, time.monotonic(), playing=True)
        return self._last_position

    def _update_playback(self) -> None:
        if self.sync is None:
            return
        if not self._is_playing_now():
            # An external player reports "not playing" the moment it exits
            # at the end of the file, before we get a final position tick.
            # Treat that as end-of-audio so the last highlight clears.
            if (
                self.player is not None
                and not isinstance(self.player, NullPlayer)
                and self._duration
                and self._last_position >= self._duration - 0.1
                and self.sync.current is not None
            ):
                self._stop_playback()
            return
        position = self._position()
        self._last_position = position
        clock = self._playback_clock()
        if clock.stalled and not getattr(self, "_fallback_tried", False):
            self._fallback_tried = True
            self._try_external_fallback(position)
        word = self.sync.tick(position)
        if word is not None:
            self._highlight_word(word.segment_index, word.word_index)
        else:
            # Pause between sentences: no word is being pronounced, so no
            # word stays highlighted (previously the last word froze lit).
            self._clear_highlight()
        ui.set_text(
            self.dialog,
            "time",
            f"{format_timestamp(position, 'MM:SS')} / {format_timestamp(self._duration, 'MM:SS')}",
        )
        # Live Shorts-style caption in the panel: visible immediately on
        # Play and even before the transcript is inserted into the doc.
        caption = self._caption(position)
        if caption:
            prefix = ""
            if clock.stalled and not getattr(self, "_stall_warned", False):
                self._stall_warned = True
                prefix = "Audio position stalled — highlighting by clock. "
            elif clock.stalled:
                prefix = "Highlighting by clock (audio position stalled). "
            ui.set_text(self.dialog, "play_status", prefix + caption)
        if self._duration and position >= self._duration:
            self._stop_playback()

    def _try_external_fallback(self, position: float) -> None:
        """Swap a frozen LibreOffice media player for an external one."""
        if not isinstance(self.player, UnoMediaPlayer) or not self.audio_path:
            return
        external = create_external_player(self.audio_path, self._duration)
        if external is None:
            return
        try:
            old = self.player
            old.close()
        except Exception:
            pass
        self.player = external
        self._playback_clock().seek(position, time.monotonic())
        try:
            external.play(position)
        except Exception:
            pass

    def _highlight_word(self, segment_index: int, word_index: int) -> None:
        if self.block is None:
            # Not inserted yet: the panel caption (updated by
            # _update_playback) is the live highlight preview.
            return
        if (segment_index, word_index) == (
            self.active_word_index,
            getattr(self, "_active_word_in_segment", -1),
        ):
            return
        segment_changed = self.active_word_index != segment_index
        self._clear_highlight()
        cursor = word_range(self.doc, self.block, segment_index, word_index)
        if cursor is None:
            return
        self._previous_color, self._previous_highlight = get_range_backgrounds(cursor)
        set_range_background(cursor, self.config.highlight_color)
        self.active_word_index = segment_index
        self._active_word_in_segment = word_index
        # Keep the speaking word on screen as playback crosses into a new
        # paragraph, without moving the caret on every single word.
        if segment_changed and self._follow_scroll_enabled():
            self._selection_suppress = True
            try:
                scroll_range_into_view(self.doc, cursor)
            finally:
                self._selection_suppress = False

    def _follow_scroll_enabled(self) -> bool:
        try:
            return bool(ui.checked(self.dialog, "chk_scroll"))
        except Exception:
            return bool(getattr(self.config, "follow_highlight_scroll", True))

    def _clear_highlight(self) -> None:
        segment = self.active_word_index
        word_in_segment = getattr(self, "_active_word_in_segment", -1)
        # Always reset the bookkeeping, even when there is nothing (left)
        # to repaint — stale state previously made the next highlight of
        # the same word compare equal and get skipped.
        self.active_word_index = None
        self._active_word_in_segment = -1
        if segment is None or self.block is None or word_in_segment < 0:
            self._previous_color = None
            self._previous_highlight = None
            return
        try:
            cursor = word_range(self.doc, self.block, segment, word_in_segment)
            if cursor is not None:
                restore_range_background(
                    cursor,
                    self._previous_color if self._previous_color is not None else -1,
                    self._previous_highlight if self._previous_highlight is not None else -1,
                )
        except Exception:
            pass
        self._previous_color = None
        self._previous_highlight = None

    def _seek_cursor(self) -> None:
        if self.block is None:
            return
        found = cursor_word(self.doc, self.block)
        if not found:
            ui.set_text(self.dialog, "play_status", "Place the cursor inside an inserted segment first.")
            return
        seg, word = found
        rebuilt = block_transcript(self.doc, self.block)
        if rebuilt is None or self.sync is None:
            return
        # Find the global word at (seg, word).
        target = None
        for item in rebuilt.words:
            if item.segment_index == seg and item.word_index == word:
                target = item
                break
        if target is None:
            return
        self._last_position = max(0.0, target.start - 0.05)
        if self.player is not None and not isinstance(self.player, NullPlayer):
            try:
                self.player.seek(self._last_position)
            except Exception:
                pass
        self._playback_clock().seek(self._last_position, time.monotonic())
        if getattr(self, "_silent_mode", False):
            self._silent_start = time.monotonic()
            self._silent_offset = self._last_position
        self.sync.tick(self._last_position)
        self._highlight_word(seg, word)
        caption = self._caption(self._last_position)
        if caption:
            ui.set_text(self.dialog, "play_status", caption)
        try:
            self.timer.wake()
        except Exception:
            pass

    def _toggle_follow(self) -> None:
        controller = self.doc.getCurrentController()
        if ui.checked(self.dialog, "chk_follow"):
            if self._selection_listener is None:
                self._selection_listener = _SelectionListener(self._on_selection)
                try:
                    controller.addSelectionChangeListener(self._selection_listener)
                except Exception:
                    pass
        else:
            if self._selection_listener is not None:
                try:
                    controller.removeSelectionChangeListener(self._selection_listener)
                except Exception:
                    pass
                self._selection_listener = None

    def _on_selection(self) -> None:
        if self._selection_suppress or not ui.checked(self.dialog, "chk_follow"):
            return
        if self.block is None:
            return
        found = cursor_word(self.doc, self.block)
        if not found:
            return
        seg, word = found
        rebuilt = block_transcript(self.doc, self.block)
        if rebuilt is None:
            return
        for item in rebuilt.words:
            if item.segment_index == seg and item.word_index == word:
                self._selection_suppress = True
                try:
                    target = max(0.0, item.start - 0.05)
                    self._last_position = target
                    self._playback_clock().seek(target, time.monotonic())
                    if getattr(self, "_silent_mode", False):
                        self._silent_start = time.monotonic()
                        self._silent_offset = target
                    elif self.player is not None and not isinstance(self.player, NullPlayer):
                        self.player.seek(target)
                    # Show the clicked word at once, even while paused.
                    if self.sync is not None:
                        self.sync.tick(target)
                    self._highlight_word(seg, word)
                finally:
                    self._selection_suppress = False
                break

    def _help(self) -> None:
        ui.info(
            self.ctx,
            self.dialog.getPeer(),
            "ShreeOOS Writer\n\n"
            "1. Install the ShreeOOS backend once (needs Python 3.10+). This panel starts an "
            "installed backend automatically; it cannot install Python, ffmpeg, or Whisper itself.\n"
            "   In the backend folder: python -m venv .venv; .venv\\Scripts\\pip install "
            "-r requirements.txt -r requirements-model.txt; python scripts/download_model.py "
            "--model small. Then reopen this panel.\n"
            "2. Marathi/Sanskrit: choose the language hint and a multilingual model (small or larger is more accurate than tiny).\n"
            "3. Press Play: the word being pronounced is highlighted live in this panel, "
            "and in the document once you insert the transcript. Nothing is highlighted during pauses. "
            "Click a word to seek.\n"
            "4. Tools: load fonts, convert legacy Kruti Dev/DevLys text, transliterate, export ODT/DOCX/PDF/SRT/VTT/JSON.\n\n"
            "Fully offline: the extension only talks to 127.0.0.1.",
        )

    # ---------------------------------------------------------------- close
    def dispose(self) -> None:
        if self._closed:
            return
        self._closed = True
        try:
            self.timer.dispose()
        except Exception:
            pass
        self._stop_polling()
        self._stop_model_download()
        self._close_player()
        if self._selection_listener is not None:
            try:
                self.doc.getCurrentController().removeSelectionChangeListener(self._selection_listener)
            except Exception:
                pass
            self._selection_listener = None
        try:
            self._save_settings()
        except Exception:
            pass
        try:
            ui.release_dialog(self.dialog)
            self.dialog.dispose()
        except Exception:
            pass
        _OPEN_DIALOGS.pop(id(self.frame), None)


class ToolsDialog:
    def __init__(
        self, ctx, frame, config: Config, transcript: Transcript | None, block: dict | None, parent=None
    ):
        self.ctx = ctx
        self.frame = frame
        self.doc = get_document(frame)
        self.config = config
        self.transcript = transcript
        self.block = block
        self.dialog, model = ui.create_dialog(ctx, "ShreeOOS Writer Tools", 500, 560)
        self._build(model)
        self._bind()
        ui.on_close(self.dialog, self.dispose)
        self.dialog.setVisible(True)

    def _build(self, model) -> None:
        ui.add_label(model, "t_title", "Fonts, conversion & export", 10, 8, 470, 16, bold=True)

        ui.add_group(model, "tg_font", "Font", 8, 30, 480, 84)
        ui.add_label(model, "t_lbl_font", "Family", 16, 46, 44, 12)
        ui.add_combo(
            model, "t_font", font_choices(), 64, 44, 250, 16, self.config.font_family, readonly=False
        )
        ui.add_label(model, "t_lbl_size", "Size", 326, 46, 28, 12)
        ui.add_number(model, "t_size", self.config.font_size, 358, 44, 54, 16, 1, 6.0, 72.0)
        ui.add_button(model, "t_load_font", "Load font file…", 16, 70, 130, 16)
        ui.add_button(model, "t_apply_font", "Apply to selection", 152, 70, 140, 16)
        ui.add_button(model, "t_embed", "Embed fonts", 298, 70, 100, 16)

        ui.add_group(model, "tg_legacy", "Legacy Marathi font → Unicode", 8, 120, 480, 112)
        ui.add_label(model, "t_lbl_legacy", "Font", 16, 136, 32, 12)
        ui.add_combo(
            model, "t_legacy", available_fonts(), 54, 134, 150, 16, (available_fonts() or ["krutidev010"])[0]
        )
        ui.add_label(model, "t_lbl_unicode", "Unicode font", 216, 136, 80, 12)
        ui.add_combo(
            model, "t_unicode", font_choices(), 300, 134, 172, 16, "Noto Sans Devanagari", readonly=False
        )
        ui.add_button(model, "t_conv_sel", "Convert selection", 16, 158, 130, 16)
        ui.add_button(model, "t_conv_doc", "Convert document", 152, 158, 130, 16)
        ui.add_button(model, "t_load_map", "Load custom mapping…", 288, 158, 160, 16)
        ui.add_label(
            model,
            "t_legacy_hint",
            "Kruti Dev 010 / DevLys 010 built in. Other fonts: load a verified JSON table.",
            16,
            180,
            450,
            26,
        )

        ui.add_group(model, "tg_translit", "Transliteration (Devanagari ↔ Latin)", 8, 238, 480, 84)
        ui.add_label(model, "t_lbl_from", "From", 16, 254, 32, 12)
        ui.add_combo(
            model, "t_from", ["Devanagari", "IAST", "ITRANS", "Harvard-Kyoto"], 54, 252, 120, 16, "Devanagari"
        )
        ui.add_label(model, "t_lbl_to", "To", 184, 254, 24, 12)
        ui.add_combo(
            model, "t_to", ["IAST", "ITRANS", "Harvard-Kyoto", "Devanagari"], 214, 252, 120, 16, "IAST"
        )
        ui.add_button(model, "t_translit", "Convert selection", 344, 252, 128, 16)
        ui.add_label(
            model,
            "t_translit_hint",
            "IAST is the reference. ITRANS/HK are Unicode-only, no legacy font needed.",
            16,
            276,
            450,
            26,
        )

        ui.add_group(model, "tg_export", "Export", 8, 328, 480, 100)
        ui.add_label(model, "t_lbl_fmt", "Format", 16, 344, 40, 12)
        ui.add_combo(
            model, "t_format", [format_label(f) for f in ALL_FORMATS], 62, 342, 220, 16, format_label("docx")
        )
        self.formats = list(ALL_FORMATS)
        ui.add_button(model, "t_export_doc", "Export document…", 16, 366, 140, 16)
        ui.add_button(model, "t_save_tr", "Save transcript…", 162, 366, 140, 16)
        ui.add_label(
            model,
            "t_export_hint",
            "Writer handles ODT/DOCX/PDF/HTML. SRT/VTT/JSON/TXT come from the loaded transcript.",
            16,
            388,
            450,
            26,
        )

        ui.add_group(model, "tg_page", "Page setup (Document 11 margins)", 8, 436, 480, 82)
        ui.add_label(model, "t_lbl_spacing", "Line spacing", 16, 452, 72, 12)
        ui.add_number(model, "t_spacing", self.config.line_spacing, 92, 450, 54, 16, 2, 0.8, 3.0)
        ui.add_label(model, "t_lbl_margins", "Margins (in)  T", 156, 452, 80, 12)
        ui.add_number(
            model, "t_margin_top", self.config.page_margins.get("top", 1.0), 238, 450, 36, 16, 2, 0.1, 3.0
        )
        ui.add_label(model, "t_lbl_bottom", "B", 278, 452, 8, 12)
        ui.add_number(
            model,
            "t_margin_bottom",
            self.config.page_margins.get("bottom", 1.0),
            288,
            450,
            36,
            16,
            2,
            0.1,
            3.0,
        )
        ui.add_label(model, "t_lbl_left", "L", 328, 452, 8, 12)
        ui.add_number(
            model,
            "t_margin_left",
            self.config.page_margins.get("left", 1.0),
            338,
            450,
            36,
            16,
            2,
            0.1,
            3.0,
        )
        ui.add_label(model, "t_lbl_right", "R", 378, 452, 8, 12)
        ui.add_number(
            model,
            "t_margin_right",
            self.config.page_margins.get("right", 1.0),
            388,
            450,
            36,
            16,
            2,
            0.1,
            3.0,
        )
        ui.add_button(model, "t_apply_margins", "Apply", 428, 450, 52, 16)
        ui.add_label(
            model,
            "t_page_hint",
            "Line spacing applies with 'Apply to selection'; margins apply to the current page style.",
            16,
            472,
            456,
            26,
        )

        ui.add_button(model, "t_help", "Help", 8, 526, 80, 18)
        ui.add_button(model, "t_close", "Close", 386, 526, 100, 18)

    def _bind(self) -> None:
        ui.bind_action(self.dialog, "t_load_font", lambda e: self._load_font())
        ui.bind_action(self.dialog, "t_apply_font", lambda e: self._apply_font())
        ui.bind_action(self.dialog, "t_apply_margins", lambda e: self._apply_margins())
        ui.bind_action(self.dialog, "t_embed", lambda e: self._embed())
        ui.bind_action(self.dialog, "t_conv_sel", lambda e: self._convert_selection())
        ui.bind_action(self.dialog, "t_conv_doc", lambda e: self._convert_document())
        ui.bind_action(self.dialog, "t_load_map", lambda e: self._load_mapping())
        ui.bind_action(self.dialog, "t_translit", lambda e: self._transliterate())
        ui.bind_action(self.dialog, "t_export_doc", lambda e: self._export_document())
        ui.bind_action(self.dialog, "t_save_tr", lambda e: self._save_transcript())
        ui.bind_action(self.dialog, "t_help", lambda e: self._help())
        ui.bind_action(self.dialog, "t_close", lambda e: self.dispose())

    def _load_font(self) -> None:
        path = ui.pick_file(self.ctx, self.dialog.getPeer(), "Load a font file", ui.FONT_FILTERS)
        if not path:
            return
        try:
            installed = install_font_file(path)
            family = font_family_name(installed) or installed.stem
            ui.set_items(self.dialog, "t_font", font_choices([family]))
            ui.set_text(self.dialog, "t_font", family)
            ui.info(
                self.ctx,
                self.dialog.getPeer(),
                f"Installed '{family}'. Restart Writer if it is not listed yet.",
            )
        except Exception as exc:
            self._error(exc)

    def _apply_font(self) -> None:
        try:
            apply_font(
                self.doc,
                ui.text(self.dialog, "t_font"),
                ui.number(self.dialog, "t_size", 12.0),
                ui.number(self.dialog, "t_spacing", self.config.line_spacing),
            )
        except Exception as exc:
            self._error(exc)

    def _apply_margins(self) -> None:
        try:
            margins = {
                side: ui.number(self.dialog, f"t_margin_{side}", 1.0)
                for side in ("top", "bottom", "left", "right")
            }
            self.config.page_margins = margins
            self.config.apply_page_margins = True
            self.config.line_spacing = ui.number(self.dialog, "t_spacing", self.config.line_spacing)
            save_config(self.config)
            apply_page_margins(self.doc, margins)
            ui.info(self.ctx, self.dialog.getPeer(), "Page margins and line spacing applied.")
        except Exception as exc:
            self._error(exc)

    def _embed(self) -> None:
        try:
            applied = set_embed_fonts(self.doc, True)
            ui.info(
                self.ctx,
                self.dialog.getPeer(),
                f"Font embedding enabled ({len(applied)} settings). Save as ODT/DOCX to keep fonts.",
            )
        except Exception as exc:
            self._error(exc)

    def _convert_selection(self) -> None:
        try:
            key = ui.text(self.dialog, "t_legacy") or "krutidev010"
            count = convert_selection_legacy(
                self.doc, key, ui.text(self.dialog, "t_unicode") or "Noto Sans Devanagari"
            )
            ui.info(self.ctx, self.dialog.getPeer(), f"Converted {count} selection block(s).")
        except Exception as exc:
            self._error(exc)

    def _convert_document(self) -> None:
        try:
            key = ui.text(self.dialog, "t_legacy") or "krutidev010"
            count = convert_legacy_document(
                self.doc, key, ui.text(self.dialog, "t_unicode") or "Noto Sans Devanagari"
            )
            ui.info(self.ctx, self.dialog.getPeer(), f"Converted {count} legacy run(s).")
        except Exception as exc:
            self._error(exc)

    def _load_mapping(self) -> None:
        path = ui.pick_file(self.ctx, self.dialog.getPeer(), "Load legacy-font mapping", ui.MAPPING_FILTERS)
        if not path:
            return
        try:
            key = load_custom_mapping(path)
            ui.set_items(self.dialog, "t_legacy", available_fonts())
            ui.set_text(self.dialog, "t_legacy", key)
            ui.info(self.ctx, self.dialog.getPeer(), f"Loaded mapping '{key}'.")
        except Exception as exc:
            self._error(exc)

    def _transliterate(self) -> None:
        try:
            source = _source_key(ui.text(self.dialog, "t_from"))
            target = _target_key(ui.text(self.dialog, "t_to"))
            count = transliterate_selection(self.doc, source, target)
            ui.info(self.ctx, self.dialog.getPeer(), f"Converted {count} selection block(s).")
        except Exception as exc:
            self._error(exc)

    def _selected_format(self) -> str:
        idx = ui.selected_index(self.dialog, "t_format")
        if 0 <= idx < len(self.formats):
            return self.formats[idx]
        text = ui.text(self.dialog, "t_format")
        for fmt in self.formats:
            if format_label(fmt) == text:
                return fmt
        return "docx"

    def _export_document(self) -> None:
        fmt = self._selected_format()
        if is_transcript_format(fmt):
            ui.warn(
                self.ctx,
                self.dialog.getPeer(),
                "That is a transcript format. Use 'Save transcript…' instead.",
            )
            return
        path = ui.pick_file(
            self.ctx,
            self.dialog.getPeer(),
            "Export document",
            ui.DOCUMENT_FILTERS,
            save=True,
            default_name=f"transcript.{fmt}",
        )
        if not path:
            return
        try:
            target = export_document(self.doc, path, fmt, embed_fonts=self.config.embed_fonts)
            ui.info(self.ctx, self.dialog.getPeer(), f"Exported:\n{target}")
        except Exception as exc:
            self._error(exc)

    def _save_transcript(self) -> None:
        if self.transcript is None:
            ui.warn(self.ctx, self.dialog.getPeer(), "Load or transcribe something first.")
            return
        fmt = self._selected_format()
        if not is_transcript_format(fmt):
            ui.warn(self.ctx, self.dialog.getPeer(), "Choose SRT, VTT, JSON, or TXT for a transcript export.")
            return
        path = ui.pick_file(
            self.ctx,
            self.dialog.getPeer(),
            "Save transcript",
            ui.TRANSCRIPT_FILTERS,
            save=True,
            default_name=f"transcript.{fmt}",
        )
        if not path:
            return
        try:
            target = save_transcript(self.transcript, path, fmt)
            ui.info(self.ctx, self.dialog.getPeer(), f"Saved:\n{target}")
        except Exception as exc:
            self._error(exc)

    def _help(self) -> None:
        ui.info(
            self.ctx,
            self.dialog.getPeer(),
            "Tools help\n\nFonts: install user fonts and embed them in the document.\nPage setup: line spacing for the selection, margins for the current page style.\nLegacy: Kruti Dev 010/DevLys 010 → Unicode; other fonts need a verified JSON mapping.\nTransliteration: select text first.\nExport: ODT/DOCX/PDF/HTML via Writer; SRT/VTT/JSON/TXT from the transcript.",
        )

    def _error(self, exc: Exception) -> None:
        ui.error(self.ctx, self.dialog.getPeer(), getattr(exc, "message", str(exc)))

    def dispose(self) -> None:
        try:
            ui.release_dialog(self.dialog)
            self.dialog.dispose()
        except Exception:
            pass
        key = getattr(self, "_registry_key", None)
        if key is not None:
            _OPEN_DIALOGS.pop(key, None)


def _source_key(label: str) -> str:
    label = (label or "").lower()
    if label.startswith("dev"):
        return "devanagari"
    if label.startswith("iast"):
        return "iast"
    if label.startswith("itrans"):
        return "itrans"
    return "hk"


def _target_key(label: str) -> str:
    label = (label or "").lower()
    if label.startswith("dev"):
        return "devanagari"
    if label.startswith("iast"):
        return "iast"
    if label.startswith("itrans"):
        return "itrans"
    return "hk"
