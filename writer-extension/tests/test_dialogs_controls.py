"""Static guard against a dialog referring to a control that was never built.

This cannot replace the real Writer gate, but it catches the most common
runtime "getControl() returned None" failure during refactors.
"""

import re
from pathlib import Path

SOURCE = Path(__file__).resolve().parent.parent / "pythonpath" / "shreeoos_writer" / "dialogs.py"

REQUIRED = {
    # main panel
    "title",
    "connection",
    "jobs",
    "btn_refresh",
    "btn_load",
    "btn_open",
    "audio_field",
    "btn_audio",
    "model",
    "language",
    "btn_start",
    "btn_cancel",
    "progress",
    "job_status",
    "chk_title",
    "chk_metadata",
    "chk_timestamps",
    "chk_confidence",
    "font",
    "size",
    "btn_font",
    "btn_insert",
    "chk_at_cursor",
    "lbl_spacing",
    "spacing",
    "chk_margins",
    "insert_hint",
    "btn_play",
    "btn_stop",
    "btn_seek",
    "time",
    "chk_follow",
    "chk_scroll",
    "play_status",
    "btn_tools",
    "btn_help",
    "btn_close",
    # tools dialog
    "t_font",
    "t_size",
    "t_load_font",
    "t_apply_font",
    "t_embed",
    "t_legacy",
    "t_unicode",
    "t_conv_sel",
    "t_conv_doc",
    "t_load_map",
    "t_from",
    "t_to",
    "t_translit",
    "t_format",
    "t_export_doc",
    "t_save_tr",
    "t_spacing",
    "t_margin_top",
    "t_margin_bottom",
    "t_margin_left",
    "t_margin_right",
    "t_apply_margins",
    "t_help",
    "t_close",
}


def test_every_required_control_is_built():
    source = SOURCE.read_text(encoding="utf-8")
    built = set(re.findall(r'ui\.add_\w+\(\s*model,\s*"([^"]+)"', source))
    built |= set(re.findall(r'ui\.add_\w+\(\s*\n\s*model,\s*\n\s*"([^"]+)"', source))
    missing = sorted(REQUIRED - built)
    assert not missing, f"dialogs.py refers to unbuilt controls: {missing}"


def test_no_uno_import_at_module_scope_in_pure_modules():
    # dialogs/document_ops/player/uno_ui intentionally import UNO; the rest
    # must stay importable in CI. This is a structural guard, not a runtime test.
    base = SOURCE.parent
    for path in base.glob("*.py"):
        if path.name in {"dialogs.py", "document_ops.py", "player.py", "uno_ui.py"}:
            continue
        text = path.read_text(encoding="utf-8")
        assert not re.search(r"^\s*import uno\b|^\s*from com\.sun\.star", text, re.M), path


def test_control_names_are_unique():
    source = SOURCE.read_text(encoding="utf-8")
    names = re.findall(r'ui\.add_\w+\(\s*model,\s*"([^"]+)"', source)
    duplicates = sorted({name for name in names if names.count(name) > 1})
    assert not duplicates, f"duplicate dialog control names: {duplicates}"
