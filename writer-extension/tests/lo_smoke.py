"""Real-LibreOffice smoke test (run by the CI LibreOffice job).

This does not use the fake UNO modules. It connects to a running soffice,
builds the real MainDialog and ToolsDialog control trees, and verifies the
properties that the dialogs rely on. It is intentionally not named test_* so
the normal Python-only test run does not collect it.
"""

from __future__ import annotations

import sys
import time
from pathlib import Path

import uno

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pythonpath"))

URL = "uno:socket,host=127.0.0.1,port=2002;urp;StarOffice.ComponentContext"


def connect():
    local = uno.getComponentContext()
    resolver = local.ServiceManager.createInstanceWithContext("com.sun.star.bridge.UnoUrlResolver", local)
    last = None
    for _ in range(60):
        try:
            return resolver.resolve(URL)
        except Exception as exc:  # soffice is still starting
            last = exc
            time.sleep(1)
    raise SystemExit(f"could not connect to LibreOffice: {last}")


def main():
    ctx = connect()
    desktop = ctx.ServiceManager.createInstanceWithContext("com.sun.star.frame.Desktop", ctx)
    doc = desktop.loadComponentFromURL("private:factory/swriter", "_blank", 0, ())

    from shreeoos_writer import uno_ui as ui
    from shreeoos_writer.config import Config
    from shreeoos_writer.dialogs import MainDialog, ToolsDialog

    config = Config()

    main = MainDialog.__new__(MainDialog)
    main.config = config
    dialog, model = ui.create_dialog(ctx, "ShreeOOS smoke", 486, 632)
    try:
        main._build(model)
        main.dialog = dialog
        main._bind()
        main._load_fonts()
        assert dialog.getControl("model").getModel().ReadOnly is False
        assert "large-v3-turbo" in tuple(dialog.getControl("model").getModel().StringItemList)
        progress = dialog.getControl("progress").getModel()
        assert progress.ProgressValueMin == 0
        assert progress.ProgressValueMax == 100
        number = dialog.getControl("size").getModel()
        assert number.ValueMin == 6.0
        assert number.ValueMax == 72.0
        ui.set_items(dialog, "jobs", ("16.Sept 07 2016.mp3  —  English, small",))
        assert dialog.getControl("jobs").getItemCount() == 1
        assert "16.Sept" in dialog.getControl("jobs").getItem(0)
    finally:
        dialog.dispose()

    tools = ToolsDialog.__new__(ToolsDialog)
    tools.config = config
    tdialog, tmodel = ui.create_dialog(ctx, "ShreeOOS smoke tools", 500, 560)
    try:
        tools._build(tmodel)
        tools.dialog = tdialog
        tools._bind()
        assert tdialog.getControl("t_format").getModel().ReadOnly is False
        assert tdialog.getControl("t_margin_top").getModel().ValueMin == 0.1
    finally:
        tdialog.dispose()

    doc.close(True)
    print("LIBREOFFICE DIALOG SMOKE OK")


if __name__ == "__main__":
    main()
