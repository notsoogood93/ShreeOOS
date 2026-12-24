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
