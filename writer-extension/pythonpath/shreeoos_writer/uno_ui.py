"""Thin helpers around the LibreOffice AWT toolkit (dialogs, pickers, boxes)."""

from __future__ import annotations

import os
import threading
import time
import traceback

import unohelper
from com.sun.star.awt import XActionListener, XCallback, XItemListener, XTextListener, XTopWindowListener
from com.sun.star.awt.MessageBoxButtons import BUTTONS_OK
from com.sun.star.awt.MessageBoxType import ERRORBOX, INFOBOX, WARNINGBOX
from com.sun.star.ui.dialogs.TemplateDescription import FILEOPEN_SIMPLE, FILESAVE_SIMPLE

from . import diagnostics as diag

FONT_SIZE = 9.0
SMALL_FONT_SIZE = 8.0

# UNO proxies do not reliably keep Python attributes (and some C++ proxies
# reject them). Keep every listener alive for the life of the process so a
# garbage-collected listener cannot silently disable a button.
_KEEPALIVE: list[object] = []


class _Action(unohelper.Base, XActionListener):
    def __init__(self, callback):
        self.callback = callback

    def actionPerformed(self, event):
        try:
            self.callback(event)
        except Exception:
            # Never let a Python callback escape into the office shell.
            traceback.print_exc()

    def disposing(self, event):
        pass


class _Item(unohelper.Base, XItemListener):
    def __init__(self, callback):
        self.callback = callback

    def itemStateChanged(self, event):
        try:
            self.callback(event)
        except Exception:
            traceback.print_exc()

    def disposing(self, event):
        pass


class _Text(unohelper.Base, XTextListener):
    def __init__(self, callback):
        self.callback = callback

    def textChanged(self, event):
        try:
            self.callback(event)
        except Exception:
            traceback.print_exc()

    def disposing(self, event):
        pass


class _TopWindow(unohelper.Base, XTopWindowListener):
    def __init__(self, on_close=None):
        self.on_close = on_close

    def windowOpened(self, event):
        pass

    def windowClosing(self, event):
        # Dispose here as well as in windowClosed: some window managers deliver
        # only one of the two for modeless AWT dialogs.
        if self.on_close:
            try:
                self.on_close()
            except Exception:
                traceback.print_exc()

    def windowClosed(self, event):
        if self.on_close:
            try:
                self.on_close()
            except Exception:
                traceback.print_exc()

    def windowMinimized(self, event):
        pass

    def windowNormalized(self, event):
        pass

    def windowActivated(self, event):
        pass

    def windowDeactivated(self, event):
        pass

    def disposing(self, event):
        pass


class _Async(unohelper.Base, XCallback):
    def __init__(self, callback):
        self.callback = callback

    def notify(self, data):
        try:
            self.callback()
        except Exception:
            traceback.print_exc()


class Timer:
    """Periodic main-thread callback built on AsyncCallback.

    UNO has no portable XTimerListener. AsyncCallback posts work to the
    office's message queue, so dialog controls are only touched on the
    main thread; a small daemon thread supplies the delay between posts.
    """

    def __init__(self, ctx, interval_ms: int, callback, window=None):
        self.interval = max(0.05, float(interval_ms) / 1000.0)
        self.callback = callback
        self.window = window
        self._hwnd = None
        self._hwnd_probed = False
        self._stop = threading.Event()
        self._lock = threading.Lock()
        self._pending = False
        self._pending_since = 0.0
        self._async = None
        self._listener = None
        self._thread = None
        try:
            self._async = ctx.ServiceManager.createInstanceWithContext("com.sun.star.awt.AsyncCallback", ctx)
            self._listener = _Async(self._notify)
            _KEEPALIVE.extend((self._async, self._listener))
            self._thread = threading.Thread(target=self._run, name="ShreeOOS-Writer-Timer", daemon=True)
        except Exception:
            self._async = None
            self._listener = None
            self._thread = None

    def capture_window(self):
        """Resolve the dialog HWND while still on the main thread."""
        if os.name != "nt" or self.window is None or self._hwnd_probed:
            return
        self._hwnd_probed = True
        try:
            peer = self.window.getPeer()
            if peer is not None:
                try:
                    import uno

                    peer = peer.queryInterface(
                        uno.getTypeByName("com.sun.star.awt.XSystemDependentWindowPeer")
                    )
                except Exception:
                    diag.exception("hwnd.query")
                handle = peer.getWindowHandle(b"", 1) if peer is not None else 0
                self._hwnd = int(handle) if handle else None
        except Exception:
            diag.exception("hwnd.resolve")
            self._hwnd = None
        diag.log("native.hwnd", hwnd=self._hwnd)

    def _native_wake(self):
        """Post a no-op Win32 message so an idle LibreOffice pumps its queue.

        AsyncCallback only runs when the office's event loop wakes. A modeless
        panel with no clicks or keystrokes can stay idle for minutes, so the
        callback sits in the queue even though the backend is progressing.
        PostMessage(WM_NULL) to the dialog's own HWND is enough to wake it.
        """
        if os.name != "nt" or not self._hwnd:
            return
        try:
            import ctypes

            user32 = ctypes.windll.user32
            hwnd = ctypes.c_void_p(self._hwnd & 0xFFFFFFFFFFFFFFFF)
            user32.PostMessageW(hwnd, 0, 0, 0)
            # PostMessage wakes an idle GetMessage loop, but a synchronous
            # WM_NULL also makes the main thread drain the callback that was
            # just queued, even if it was about to go back to sleep.
            result = ctypes.c_size_t()
            sent = user32.SendMessageTimeoutW(hwnd, 0, 0, 0, 0x0002 | 0x0001, 100, ctypes.byref(result))
            diag.log_every("native.wake", 20, "native.wake", sent=sent)
        except Exception:
            diag.exception("native.wake")

    def start(self):
        if self._thread is not None and not self._thread.is_alive():
            try:
                self._thread.start()
            except RuntimeError:
                pass

    def _run(self):
        while not self._stop.wait(self.interval):
            now = time.monotonic()
            with self._lock:
                # AsyncCallback delivery can be dropped while the office is
                # busy with a long native operation. Do not let one lost
                # callback freeze the panel forever: retry after a short grace
                # period instead of waiting for a callback that never comes.
                if self._pending and now - self._pending_since < max(2.0, self.interval * 4):
                    continue
                self._pending = True
                self._pending_since = now
            try:
                # Wake the office first: on an idle frame the callback post can
                # itself wait for the main thread to yield.
                self._native_wake()
                self._async.addCallback(self._listener, None)
                self._native_wake()
                diag.log_every("timer.post", 8, "timer.post", pending=1)
            except Exception:
                diag.exception("timer.post")
                with self._lock:
                    self._pending = False
        self._pending_since = 0.0

    def wake(self):
        """Ask for a callback now, from any thread.

        The timer thread can be waiting on an AsyncCallback that the office
        never delivers. A poll thread that has fresh job data uses this to
        bypass that wait rather than leaving the panel stale.
        """
        if self._async is None:
            return
        with self._lock:
            self._pending = False
            self._pending_since = 0.0
        try:
            self._native_wake()
            self._async.addCallback(self._listener, None)
            self._native_wake()
            diag.log_every("wake", 4, "timer.wake")
        except Exception:
            diag.exception("timer.wake")

    def _notify(self):
        with self._lock:
            self._pending = False
            self._pending_since = 0.0
        diag.log_every("notify", 4, "ui.notify", closed=self._stop.is_set())
        if self._stop.is_set():
            return
        try:
            self.callback()
        except Exception:
            traceback.print_exc()

    def stop(self):
        self._stop.set()

    def dispose(self):
        self.stop()
        self._async = None
        self._listener = None
        self._thread = None


def toolkit(ctx):
    return ctx.ServiceManager.createInstanceWithContext("com.sun.star.awt.Toolkit", ctx)


def refresh(dialog) -> None:
    """Ask the dialog peer to repaint after a model-only text change.

    XWindowPeer.invalidate takes an InvalidateStyle flag, not a Rectangle:
    passing a struct raises CannotConvertException before anything is painted.
    """
    try:
        dialog.getPeer().invalidate(0)
    except Exception:
        diag.exception("ui.refresh")


def create_dialog(ctx, title: str, width: int, height: int):
    model = ctx.ServiceManager.createInstanceWithContext("com.sun.star.awt.UnoControlDialogModel", ctx)
    model.Title = title
    model.Width = width
    model.Height = height
    model.PositionX = 160
    model.PositionY = 80
    # A UnoControlDialog is not guaranteed to be closeable by default; without
    # this the title-bar X can be a no-op on some Windows LibreOffice builds.
    model.Closeable = True
    model.Moveable = True
    model.Sizeable = True
    dialog = ctx.ServiceManager.createInstanceWithContext("com.sun.star.awt.UnoControlDialog", ctx)
    dialog.setModel(model)
    dialog.createPeer(toolkit(ctx), None)
    return dialog, model


def _model_instance(model, service):
    control = model.createInstance(service)
    if control is None:
        raise RuntimeError(f"LibreOffice could not create {service}")
    return control


def add_label(model, name, text, x, y, w=120, h=12, bold=False, align=0):
    control = _model_instance(model, "com.sun.star.awt.UnoControlFixedTextModel")
    control.Name = name
    control.PositionX = x
    control.PositionY = y
    control.Width = w
    control.Height = h
    control.Label = text
    control.Align = align
    if bold:
        control.FontWeight = 150.0
    control.FontHeight = FONT_SIZE
    model.insertByName(name, control)
    return name


def add_button(model, name, text, x, y, w=100, h=16):
    control = _model_instance(model, "com.sun.star.awt.UnoControlButtonModel")
    control.Name = name
    control.PositionX = x
    control.PositionY = y
    control.Width = w
    control.Height = h
    control.Label = text
    control.FontHeight = FONT_SIZE
    model.insertByName(name, control)
    return name


def add_checkbox(model, name, text, x, y, w=180, h=14, checked=False):
    control = _model_instance(model, "com.sun.star.awt.UnoControlCheckBoxModel")
    control.Name = name
    control.PositionX = x
    control.PositionY = y
    control.Width = w
    control.Height = h
    control.Label = text
    control.State = 1 if checked else 0
    control.FontHeight = FONT_SIZE
    model.insertByName(name, control)
    return name


def add_textfield(model, name, text, x, y, w=260, h=16, readonly=False):
    control = _model_instance(model, "com.sun.star.awt.UnoControlEditModel")
    control.Name = name
    control.PositionX = x
    control.PositionY = y
    control.Width = w
    control.Height = h
    control.Text = text
    control.ReadOnly = bool(readonly)
    control.FontHeight = FONT_SIZE
    model.insertByName(name, control)
    return name


def add_number(model, name, value, x, y, w=60, h=16, decimals=0, minimum=6.0, maximum=72.0):
    control = _model_instance(model, "com.sun.star.awt.UnoControlNumericFieldModel")
    control.Name = name
    control.PositionX = x
    control.PositionY = y
    control.Width = w
    control.Height = h
    control.Value = float(value)
    control.DecimalAccuracy = decimals
    control.Spin = True
    control.ValueMin = float(minimum)
    control.ValueMax = float(maximum)
    control.FontHeight = FONT_SIZE
    model.insertByName(name, control)
    return name


def add_combo(model, name, items, x, y, w=180, h=16, text="", readonly=False):
    control = _model_instance(model, "com.sun.star.awt.UnoControlComboBoxModel")
    control.Name = name
    control.PositionX = x
    control.PositionY = y
    control.Width = w
    control.Height = h
    control.StringItemList = tuple(items)
    control.Text = text or (items[0] if items else "")
    control.ReadOnly = bool(readonly)
    control.Dropdown = True
    control.FontHeight = FONT_SIZE
    try:
        if control.Text in items:
            control.SelectedItemPos = items.index(control.Text)
    except Exception:
        pass
    model.insertByName(name, control)
    return name


def add_listbox(model, name, items, x, y, w=300, h=100):
    control = _model_instance(model, "com.sun.star.awt.UnoControlListBoxModel")
    control.Name = name
    control.PositionX = x
    control.PositionY = y
    control.Width = w
    control.Height = h
    control.StringItemList = tuple(items)
    control.FontHeight = FONT_SIZE
    model.insertByName(name, control)
    return name


def add_progress(model, name, x, y, w=300, h=12):
    control = _model_instance(model, "com.sun.star.awt.UnoControlProgressBarModel")
    control.Name = name
    control.PositionX = x
    control.PositionY = y
    control.Width = w
    control.Height = h
    control.ProgressValueMin = 0
    control.ProgressValueMax = 100
    control.ProgressValue = 0
    model.insertByName(name, control)
    return name


def add_group(model, name, text, x, y, w=320, h=100):
    control = _model_instance(model, "com.sun.star.awt.UnoControlGroupBoxModel")
    control.Name = name
    control.PositionX = x
    control.PositionY = y
    control.Width = w
    control.Height = h
    control.Label = text
    control.FontHeight = FONT_SIZE
    model.insertByName(name, control)
    return name


def add_separator(model, name, x, y, w=300):
    control = _model_instance(model, "com.sun.star.awt.UnoControlFixedLineModel")
    control.Name = name
    control.PositionX = x
    control.PositionY = y
    control.Width = w
    control.Height = 2
    control.Orientation = 0
    model.insertByName(name, control)
    return name


def bind_action(dialog, name, callback):
    control = dialog.getControl(name)
    listener = _Action(callback)
    control.addActionListener(listener)
    _keep(dialog, listener)


def bind_item(dialog, name, callback):
    control = dialog.getControl(name)
    listener = _Item(callback)
    control.addItemListener(listener)
    _keep(dialog, listener)


def bind_text(dialog, name, callback):
    control = dialog.getControl(name)
    listener = _Text(callback)
    control.addTextListener(listener)
    _keep(dialog, listener)


def _keep(dialog, item):
    _KEEPALIVE.append(item)
    listeners = getattr(dialog, "_shreeoos_listeners", None)
    if listeners is None:
        listeners = []
        try:
            dialog._shreeoos_listeners = listeners
        except Exception:
            pass
    listeners.append(item)


def release_dialog(dialog) -> None:
    """Release listener references after a dialog is closed."""
    listeners = getattr(dialog, "_shreeoos_listeners", None) or []
    for item in list(listeners):
        try:
            _KEEPALIVE.remove(item)
        except ValueError:
            pass
    try:
        listeners.clear()
    except Exception:
        pass


def on_close(dialog, callback):
    listener = _TopWindow(callback)
    dialog.addTopWindowListener(listener)
    _keep(dialog, listener)


def text(dialog, name) -> str:
    try:
        control = dialog.getControl(name)
    except Exception:
        return ""
    try:
        return str(control.getText() or "")
    except Exception:
        try:
            return str(control.getLabel() or "")
        except Exception:
            return ""


def set_text(dialog, name, value: str) -> None:
    text_value = str(value or "")
    try:
        control = dialog.getControl(name)
    except Exception:
        return
    try:
        control.setText(text_value)
        refresh(dialog)
        return
    except Exception:
        pass
    # Buttons are XButton (Label), not XTextComponent (Text).
    try:
        control.setLabel(text_value)
        refresh(dialog)
    except Exception:
        pass


def checked(dialog, name) -> bool:
    try:
        return bool(dialog.getControl(name).getState() == 1)
    except Exception:
        return False


def set_checked(dialog, name, value: bool) -> None:
    try:
        dialog.getControl(name).setState(1 if value else 0)
    except Exception:
        pass


def number(dialog, name, default=12.0) -> float:
    try:
        return float(dialog.getControl(name).getValue())
    except Exception:
        return float(default)


def set_number(dialog, name, value: float) -> None:
    try:
        dialog.getControl(name).setValue(float(value))
    except Exception:
        pass


def selected_index(dialog, name) -> int:
    try:
        control = dialog.getControl(name)
    except Exception:
        return -1
    # ListBox and ComboBox expose slightly different selection APIs.
    try:
        position = int(control.getSelectedItemPos())
        if position >= 0:
            return position
    except Exception:
        pass
    try:
        selected = control.getSelectedItems()
        if selected:
            return int(selected[0])
    except Exception:
        pass
    try:
        text = str(control.getText() or "")
        items = tuple(control.getItems() or control.getStringItemList() or ())
        return items.index(text) if text in items else -1
    except Exception:
        return -1


def set_items(dialog, name, items) -> None:
    values = tuple(str(item) for item in items)
    try:
        # The list box model owns StringItemList; the control's XListBox may
        # not expose setStringItemList on every LibreOffice build.
        dialog.getModel().getByName(name).StringItemList = values
        refresh(dialog)
        return
    except Exception:
        diag.exception("ui.set_items.model")
    try:
        dialog.getControl(name).setStringItemList(values)
        refresh(dialog)
    except Exception:
        diag.exception("ui.set_items.control")


def set_progress(dialog, name, fraction: float) -> None:
    try:
        dialog.getControl(name).setProgressValue(int(max(0.0, min(1.0, fraction)) * 100))
        refresh(dialog)
    except Exception:
        pass


def set_enabled(dialog, name, enabled: bool) -> None:
    try:
        dialog.getControl(name).setEnable(bool(enabled))
    except Exception:
        pass


def info(ctx, parent, message: str, title: str = "ShreeOOS Writer") -> None:
    _message(ctx, parent, INFOBOX, message, title)


def warn(ctx, parent, message: str, title: str = "ShreeOOS Writer") -> None:
    _message(ctx, parent, WARNINGBOX, message, title)


def error(ctx, parent, message: str, title: str = "ShreeOOS Writer") -> None:
    _message(ctx, parent, ERRORBOX, message, title)


def _message(ctx, parent, kind, message, title) -> None:
    try:
        box = toolkit(ctx).createMessageBox(parent, kind, BUTTONS_OK, title, str(message))
        box.execute()
    except Exception:
        pass


def _system_path(value) -> str:
    raw = str(value or "")
    if raw.startswith("file:"):
        try:
            return str(unohelper.fileUrlToSystemPath(raw))
        except Exception:
            return raw
    return raw


def pick_file(
    ctx, parent, title: str, filters: list[tuple[str, str]], save: bool = False, default_name: str = ""
) -> str:
    try:
        picker = ctx.ServiceManager.createInstanceWithContext("com.sun.star.ui.dialogs.FilePicker", ctx)
        picker.initialize((FILESAVE_SIMPLE if save else FILEOPEN_SIMPLE,))
        picker.setTitle(title)
        for label, pattern in filters:
            picker.appendFilter(label, pattern)
        if filters:
            picker.setCurrentFilter(filters[0][0])
        if save and default_name:
            picker.setDefaultName(default_name)
        if picker.execute() != 1:
            return ""
        files = picker.getSelectedFiles()
        return _system_path(files[0]) if files else ""
    except Exception:
        return ""


def pick_directory(ctx, parent, title: str) -> str:
    # FilePicker cannot pick directories portably; use a folder picker service
    # where available, otherwise ask for a font file one at a time.
    try:
        picker = ctx.ServiceManager.createInstanceWithContext("com.sun.star.ui.dialogs.FolderPicker", ctx)
        picker.setTitle(title)
        if picker.execute() != 1:
            return ""
        return _system_path(picker.getDirectory())
    except Exception:
        return ""


AUDIO_FILTERS = [
    ("Audio files", "*.wav;*.mp3;*.flac;*.m4a;*.ogg;*.opus;*.aac;*.wma"),
    ("All files", "*.*"),
]
TRANSCRIPT_FILTERS = [
    ("Transcripts", "*.json;*.srt;*.vtt;*.txt;*.md;*.docx;*.odt"),
    ("All files", "*.*"),
]
FONT_FILTERS = [
    ("Fonts", "*.ttf;*.otf;*.ttc;*.otc"),
    ("All files", "*.*"),
]
MAPPING_FILTERS = [
    ("JSON mapping", "*.json"),
    ("All files", "*.*"),
]
DOCUMENT_FILTERS = [
    ("OpenDocument Text", "*.odt"),
    ("Word 2007-365", "*.docx"),
    ("PDF", "*.pdf"),
    ("Plain text", "*.txt"),
    ("HTML", "*.html"),
]
