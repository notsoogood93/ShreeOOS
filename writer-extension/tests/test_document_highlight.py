"""Live-highlight helpers in document_ops, exercised with a fake UNO cursor.

Regression coverage for the reported "highlight does not follow the audio"
bug:

* a ``[00:00]`` timestamp run at the start of a segment was counted as the
  first spoken word, shifting every highlight one word behind the audio;
* only ``CharBackColor`` was set, which some LibreOffice builds do not
  render as highlighting — both colour properties must be applied and
  the exact previous pair restored afterwards.
"""

import sys
import types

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


@pytest.fixture(scope="module")
def document_ops():
    class Base:
        pass

    class ImplementationHelper:
        def addImplementation(self, *args):
            pass

    _module("unohelper", Base=Base, ImplementationHelper=ImplementationHelper)
    _module(
        "uno",
        getComponentContext=lambda: None,
        createUnoStruct=lambda name: types.SimpleNamespace(Name=name),
        systemPathToFileUrl=lambda path: "file://" + str(path),
    )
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
    _module("com.sun.star.frame", XDispatch=interface("XDispatch"))
    _module("com.sun.star.lang", XInitialization=interface("XInitialization"))
    _module("com.sun.star.style", ParagraphAdjust=types.SimpleNamespace)
    _module("com.sun.star.style.ParagraphAdjust", CENTER=3, LEFT=0, RIGHT=1)
    _module("com.sun.star.text", XTextRangeCompare=interface("XTextRangeCompare"))
    _module("com.sun.star.text.ControlCharacter", PARAGRAPH_BREAK=0)
    _module("com.sun.star.text.WritingMode2", LR_TB=0, RL_TB=1)
    _module("com.sun.star.ui")
    _module("com.sun.star.ui.dialogs", TemplateDescription=types.SimpleNamespace)
    _module("com.sun.star.ui.dialogs.TemplateDescription", FILEOPEN_SIMPLE=0, FILESAVE_SIMPLE=1)
    _module("com.sun.star.view", XSelectionChangeListener=interface("XSelectionChangeListener"))

    sys.modules.pop("shreeoos_writer.document_ops", None)
    import shreeoos_writer.document_ops as ops

    return ops


class FakeCursor:
    def __init__(self, props=None):
        self.props = dict(props or {})

    def getPropertyValue(self, name):
        return self.props.get(name, -1)

    def setPropertyValue(self, name, value):
        self.props[name] = value


def test_timestamp_token_is_not_a_spoken_word(document_ops):
    content = "[00:00] hello brave new world"
    tokens = [m.group(0) for m in document_ops.word_token_matches(content)]
    assert tokens == ["hello", "brave", "new", "world"]
    # Word index 0 is the first spoken word, not the timestamp.
    assert tokens[0] == "hello"


def test_timestamp_token_kept_when_block_says_no_timestamps(document_ops):
    tokens = [m.group(0) for m in document_ops.word_token_matches("[00:00] hello", include_timestamps=False)]
    assert tokens == ["[00:00]", "hello"]


def test_no_timestamp_prefix_unchanged(document_ops):
    tokens = [m.group(0) for m in document_ops.word_token_matches("नमस्ते दुनिया")]
    assert tokens == ["नमस्ते", "दुनिया"]


def test_highlight_sets_both_colour_properties(document_ops):
    cursor = FakeCursor({"CharBackColor": -1, "CharHighlight": -1})
    previous = document_ops.set_range_background(cursor, 0xFFFF00)
    assert previous == -1
    assert cursor.props["CharBackColor"] == 0xFFFF00
    assert cursor.props["CharHighlight"] == 0xFFFF00


def test_restore_brings_back_exact_previous_colours(document_ops):
    # e.g. a low-confidence word that already had a yellow background but
    # no CharHighlight must come back exactly as it was.
    cursor = FakeCursor({"CharBackColor": 0xFFFF00, "CharHighlight": -1})
    back, highlight = document_ops.get_range_backgrounds(cursor)
    document_ops.set_range_background(cursor, 0x00FF00)
    document_ops.restore_range_background(cursor, back, highlight)
    assert cursor.props["CharBackColor"] == 0xFFFF00
    assert cursor.props["CharHighlight"] == -1
