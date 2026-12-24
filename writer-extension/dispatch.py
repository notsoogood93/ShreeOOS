# SPDX-License-Identifier: MIT
"""Registered UNO component: routes ShreeOOS menu commands to the Writer UI."""

from __future__ import annotations

import os
import sys
import traceback

import unohelper
from com.sun.star.frame import XDispatch, XDispatchProvider
from com.sun.star.lang import XInitialization, XServiceInfo

_HERE = os.path.dirname(os.path.realpath(__file__))
for _path in (os.path.join(_HERE, "pythonpath"), _HERE):
    if _path not in sys.path:
        sys.path.insert(0, _path)

from shreeoos_writer import APP_NAME, __version__  # noqa: E402
from shreeoos_writer.dialogs import show_main_dialog, show_tools_dialog  # noqa: E402
from shreeoos_writer.uno_ui import error, info  # noqa: E402

IMPL_NAME = "org.shreeoos.writer.Handler"
PROTOCOL = "org.shreeoos.writer"
HANDLER_SERVICE = "com.sun.star.frame.ProtocolHandler"


class ShreeOOSHandler(unohelper.Base, XDispatchProvider, XDispatch, XInitialization, XServiceInfo):
    def __init__(self, ctx):
        self.ctx = ctx
        self.frame = None

    # XInitialization
    def initialize(self, args):
        if args:
            self.frame = args[0]

    # XServiceInfo
    def getImplementationName(self):
        return IMPL_NAME

    def supportsService(self, name):
        return name == HANDLER_SERVICE

    def getSupportedServiceNames(self):
        return (HANDLER_SERVICE,)

    # XDispatchProvider
    def queryDispatch(self, url, target_frame_name, search_flags):
        if getattr(url, "Protocol", "") == PROTOCOL + ":":
            return self
        return None

    def queryDispatches(self, requests):
        return tuple(self.queryDispatch(req.FeatureURL, req.FrameName, req.SearchFlags) for req in requests)

    # XDispatch
    def dispatch(self, url, args):
        command = self._command(url)
        try:
            if command in ("", "Panel", "ShowPanel", "Transcribe"):
                show_main_dialog(self.ctx, self.frame)
            elif command == "Tools":
                show_tools_dialog(self.ctx, self.frame)
            elif command == "Help":
                info(
                    self.ctx,
                    self._window(),
                    f"ShreeOOS Writer {__version__}\n\n"
                    "Offline transcription, Marathi/Sanskrit proofing, font-aware "
                    "insertion, live word highlighting, transliteration, and export "
                    "inside LibreOffice Writer.\n\n"
                    "The extension only talks to 127.0.0.1.",
                    APP_NAME,
                )
            elif command == "About":
                info(
                    self.ctx,
                    self._window(),
                    f"{APP_NAME} {__version__}\n\n"
                    "A LibreOffice Writer companion for the ShreeOOS offline "
                    "transcription & proofing suite.\n\n"
                    "No telemetry. No cloud. Local loopback only.",
                    APP_NAME,
                )
            else:
                show_main_dialog(self.ctx, self.frame)
        except Exception as exc:  # never let UNO see an exception
            traceback.print_exc()
            error(self.ctx, self._window(), f"{APP_NAME}: {exc}")

    def addStatusListener(self, listener, url):
        pass

    def removeStatusListener(self, listener, url):
        pass

    # helpers
    def _command(self, url):
        path = getattr(url, "Path", "") or ""
        if path:
            return path
        complete = getattr(url, "Complete", "") or ""
        prefix = PROTOCOL + ":"
        return complete[len(prefix) :] if complete.startswith(prefix) else ""

    def _window(self):
        try:
            return self.frame.getContainerWindow() if self.frame else None
        except Exception:
            return None


g_ImplementationHelper = unohelper.ImplementationHelper()
g_ImplementationHelper.addImplementation(ShreeOOSHandler, IMPL_NAME, (HANDLER_SERVICE,))
