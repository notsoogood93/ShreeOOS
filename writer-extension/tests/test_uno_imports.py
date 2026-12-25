"""Import the UNO-facing modules against a fake LibreOffice API.

The real failure this guards against: importing a listener interface that
does not exist (``com.sun.star.awt.XTimerListener``) makes LibreOffice reject
the whole extension while registering it, before any dialog can open.
"""

import sys
import types
from pathlib import Path

import pytest


def _module(name, **attributes):
    module = types.ModuleType(name)
    module.__path__ = []
    for key, value in attributes.items():
        setattr(module, key, value)
    sys.modules[name] = module
    parent, _, child = name.rpartition(".")
    if parent:
        setattr(sys.modules[parent], child, module)
    return module


def _fake_uno(monkeypatch):
    class Base:
        pass

    class ImplementationHelper:
        def addImplementation(self, *args):
            pass

    unohelper = _module("unohelper", Base=Base, ImplementationHelper=ImplementationHelper)
    uno = _module(
        "uno",
        getComponentContext=lambda: None,
        createUnoStruct=lambda name: types.SimpleNamespace(Name=name),
        systemPathToFileUrl=lambda path: "file://" + str(path),
    )
    monkeypatch.setitem(sys.modules, "unohelper", unohelper)
    monkeypatch.setitem(sys.modules, "uno", uno)

    _module("com")
    _module("com.sun")
    _module("com.sun.star")

    def interface(name):
        return type(name, (), {})

    _module(
        "com.sun.star.awt",
        XActionListener=interface("XActionListener"),
        XCallback=interface("XCallback"),
        XItemListener=interface("XItemListener"),
        XTextListener=interface("XTextListener"),
        XTopWindowListener=interface("XTopWindowListener"),
    )
    _module("com.sun.star.awt.MessageBoxButtons", BUTTONS_OK=1)
    _module("com.sun.star.awt.MessageBoxType", ERRORBOX=1, INFOBOX=2, WARNINGBOX=3)
    _module("com.sun.star.awt.FontSlant", ITALIC=2)
    _module("com.sun.star.awt.FontWeight", BOLD=150.0)
    _module("com.sun.star.beans", PropertyValue=interface("PropertyValue"))
    _module(
        "com.sun.star.frame",
        XDispatch=interface("XDispatch"),
        XDispatchProvider=interface("XDispatchProvider"),
    )
    _module(
        "com.sun.star.lang",
        XInitialization=interface("XInitialization"),
        XServiceInfo=interface("XServiceInfo"),
    )
    _module("com.sun.star.style", ParagraphAdjust=types.SimpleNamespace)
    _module("com.sun.star.style.ParagraphAdjust", CENTER=3, LEFT=0, RIGHT=1)
    _module("com.sun.star.text", XTextRangeCompare=interface("XTextRangeCompare"))
    _module("com.sun.star.text.ControlCharacter", PARAGRAPH_BREAK=0)
    _module("com.sun.star.text.WritingMode2", LR_TB=0, RL_TB=1)
    _module("com.sun.star.ui")
    _module("com.sun.star.ui.dialogs", TemplateDescription=types.SimpleNamespace)
    _module("com.sun.star.ui.dialogs.TemplateDescription", FILEOPEN_SIMPLE=0, FILESAVE_SIMPLE=1)
    _module("com.sun.star.view", XSelectionChangeListener=interface("XSelectionChangeListener"))


def test_office_facing_modules_import_with_fake_uno(monkeypatch):
    _fake_uno(monkeypatch)
    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parent.parent))
    for name in (
        "shreeoos_writer.dialogs",
        "shreeoos_writer.document_ops",
        "shreeoos_writer.player",
        "shreeoos_writer.uno_ui",
        "dispatch",
    ):
        monkeypatch.delitem(sys.modules, name, raising=False)

    import dispatch
    import shreeoos_writer.dialogs  # noqa: F401
    import shreeoos_writer.document_ops  # noqa: F401
    import shreeoos_writer.player  # noqa: F401
    import shreeoos_writer.uno_ui as ui

    assert dispatch.IMPL_NAME == "org.shreeoos.writer.Handler"
    assert hasattr(ui, "Timer")
    assert hasattr(dispatch, "ShreeOOSHandler")


def test_timer_is_callback_based():
    # Guard the replacement for the bogus XTimerListener import.
    import ast

    source = (
        Path(__file__).resolve().parent.parent / "pythonpath" / "shreeoos_writer" / "uno_ui.py"
    ).read_text()
    imported = set()
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.ImportFrom) and node.module == "com.sun.star.awt":
            imported.update(alias.name for alias in node.names)
    assert "XTimerListener" not in imported
    assert "XCallback" in imported


def test_labels_use_fixed_text_model(monkeypatch):
    class Control:
        pass

    class Model:
        def __init__(self):
            self.services = []
            self.inserted = None

        def createInstance(self, service):
            self.services.append(service)
            return Control()

        def insertByName(self, name, control):
            self.inserted = name

    _fake_uno(monkeypatch)
    monkeypatch.delitem(sys.modules, "shreeoos_writer.uno_ui", raising=False)
    import shreeoos_writer.uno_ui as ui

    model = Model()
    ui.add_label(model, "title", "ShreeOOS Writer", 10, 8)
    assert model.services == ["com.sun.star.awt.UnoControlFixedTextModel"]
    assert model.inserted == "title"

    class BrokenModel:
        def createInstance(self, service):
            return None

    with pytest.raises(RuntimeError, match="UnoControlFixedTextModel"):
        ui.add_label(BrokenModel(), "title", "x", 0, 0)


def _fresh_ui(monkeypatch):
    _fake_uno(monkeypatch)
    monkeypatch.delitem(sys.modules, "shreeoos_writer.uno_ui", raising=False)
    import shreeoos_writer.uno_ui as ui

    return ui


def test_progress_uses_progress_value_bounds(monkeypatch):
    class Control:
        pass

    class Model:
        def __init__(self):
            self.control = None

        def createInstance(self, service):
            self.control = Control()
            return self.control

        def insertByName(self, name, control):
            pass

    ui = _fresh_ui(monkeypatch)
    model = Model()
    ui.add_progress(model, "progress", 0, 0)
    assert model.control.ProgressValueMin == 0
    assert model.control.ProgressValueMax == 100
    assert model.control.ProgressValue == 0


def test_combo_is_selectable(monkeypatch):
    class Control:
        pass

    class Model:
        def __init__(self):
            self.control = None

        def createInstance(self, service):
            self.control = Control()
            return self.control

        def insertByName(self, name, control):
            pass

    ui = _fresh_ui(monkeypatch)
    model = Model()
    ui.add_combo(model, "model", ["tiny", "small"], 0, 0, text="small")
    assert model.control.ReadOnly is False
    assert tuple(model.control.StringItemList) == ("tiny", "small")


def test_queued_job_names_the_job_blocking_it(monkeypatch):
    _fake_uno(monkeypatch)
    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parent.parent))
    import shreeoos_writer.dialogs as dialogs

    texts = {}
    monkeypatch.setattr(dialogs.ui, "set_text", lambda dialog, name, text: texts.__setitem__(name, text))
    monkeypatch.setattr(dialogs.ui, "set_progress", lambda dialog, name, value: None)

    dialog = dialogs.MainDialog.__new__(dialogs.MainDialog)
    dialog.dialog = object()
    dialog.active_jobs = [
        {
            "job_id": "running",
            "status": "processing",
            "name": "16.Sept 07 2016.mp3",
            "progress": 0.2175,
        }
    ]
    dialog._job_started = __import__("time").monotonic() - 5
    dialog._last_job_status = ""

    dialog._on_job_update({"job_id": "waiting", "status": "queued", "progress": 0.0})

    message = texts["job_status"]
    assert message.startswith("Queued behind")
    assert "16.Sept 07 2016.mp3" in message
    assert "processing 21%" in message


def test_refresh_invalidates_with_a_style_flag(monkeypatch):
    # XWindowPeer.invalidate(short) takes a style flag, not a Rectangle.
    # Passing a struct raised CannotConvertException on every repaint.
    _fake_uno(monkeypatch)
    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parent.parent))
    import shreeoos_writer.uno_ui as ui

    class Peer:
        flags = None

        def invalidate(self, flags):
            self.flags = flags

    peer = Peer()

    class Dialog:
        def getPeer(self):
            return peer

    ui.refresh(Dialog())
    assert peer.flags == 0


def test_set_items_updates_the_listbox_model(monkeypatch):
    _fake_uno(monkeypatch)
    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parent.parent))
    import shreeoos_writer.uno_ui as ui

    class Model:
        StringItemList = ()

    model = Model()

    class Dialog:
        def getModel(self):
            return self

        def getByName(self, name):
            return model

        def getPeer(self):
            raise RuntimeError("not visible in this test")

    ui.set_items(Dialog(), "jobs", ["first", "second"])
    assert model.StringItemList == ("first", "second")


def test_playback_update_highlights_active_word_and_clears_in_pause(monkeypatch):
    """Shorts semantics at the dialog level: only the pronounced word is
    lit, the panel caption shows it even before insertion, and the
    highlight clears during a pause instead of freezing on the last word.
    """
    _fake_uno(monkeypatch)
    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parent.parent))
    monkeypatch.delitem(sys.modules, "shreeoos_writer.dialogs", raising=False)
    import shreeoos_writer.dialogs as dialogs
    from shreeoos_writer.sync import PlaybackClock, PlaybackSync
    from shreeoos_writer.transcript import Segment, Transcript, Word

    texts = {}
    monkeypatch.setattr(dialogs.ui, "set_text", lambda dialog, name, text: texts.__setitem__(name, text))

    class FakeRangeCursor:
        def __init__(self):
            self.props = {"CharBackColor": -1, "CharHighlight": -1}

        def getPropertyValue(self, name):
            return self.props.get(name, -1)

        def setPropertyValue(self, name, value):
            self.props[name] = value

        def getStart(self):
            return self

    highlighted = []
    monkeypatch.setattr(
        dialogs,
        "word_range",
        lambda doc, block, seg, word: highlighted.append((seg, word)) or FakeRangeCursor(),
    )
    monkeypatch.setattr(
        dialogs,
        "get_range_backgrounds",
        lambda cursor: (cursor.getPropertyValue("CharBackColor"), cursor.getPropertyValue("CharHighlight")),
    )
    monkeypatch.setattr(dialogs, "scroll_range_into_view", lambda doc, cursor: True)
    monkeypatch.setattr(dialogs.ui, "checked", lambda dialog, name: False)

    class FakePlayer:
        backend = "fake"
        position_value = 0.5
        playing = True

        def is_playing(self):
            return self.playing

        def position(self):
            return self.position_value

    words = [
        Word(0, 0.0, 1.0, "one", 0.9, 0, 0),
        Word(1, 1.1, 2.0, "two", 0.9, 0, 1),
        Word(2, 3.0, 4.0, "three", 0.9, 1, 0),
    ]
    transcript = Transcript(
        duration=4.0,
        segments=[Segment(0, 0.0, 2.0, "one two", words[:2]), Segment(1, 3.0, 4.0, "three", words[2:])],
    )

    dialog = dialogs.MainDialog.__new__(dialogs.MainDialog)
    dialog.dialog = object()
    dialog.doc = object()
    dialog.config = types.SimpleNamespace(highlight_color=0xFFFF00, follow_highlight_scroll=True)
    dialog.transcript = transcript
    dialog.sync = PlaybackSync(transcript)
    dialog.block = {"segments": []}
    dialog.player = FakePlayer()
    dialog._silent_mode = False
    dialog._clock = PlaybackClock()
    dialog._fallback_tried = True  # skip the external-player swap in this unit test
    dialog._stall_warned = False
    dialog._duration = 4.0
    dialog._last_position = 0.0
    dialog.active_word_index = None
    dialog._active_word_in_segment = -1
    dialog._previous_color = None
    dialog._previous_highlight = None
    dialog._selection_suppress = False

    dialog._update_playback()
    assert dialog.active_word_index == 0
    assert "▶ one" in texts["play_status"]

    # Move into the 1 s pause: nothing is pronounced, highlight must clear.
    dialog.player.position_value = 2.5
    dialog._update_playback()
    assert dialog.active_word_index is None
    assert "▶" not in texts["play_status"]

    # End of audio via an external player: it flips to not-playing at the
    # end instead of delivering a final position — the highlight must
    # still clear and playback state reset.
    dialog.player.position_value = 3.5
    dialog.player.playing = True
    dialog._update_playback()
    assert dialog.active_word_index == 1
    dialog.player.playing = False
    dialog.player.position_value = 4.0
    dialog._last_position = 4.0
    dialog._update_playback()
    assert dialog.active_word_index is None
    assert texts["btn_play"] == "Play"
