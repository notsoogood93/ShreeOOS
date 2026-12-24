import importlib

import pytest

PURE_MODULES = [
    "shreeoos_writer",
    "shreeoos_writer.api_client",
    "shreeoos_writer.backend_launcher",
    "shreeoos_writer.config",
    "shreeoos_writer.document_convert",
    "shreeoos_writer.errors",
    "shreeoos_writer.fonts",
    "shreeoos_writer.formatting",
    "shreeoos_writer.layout",
    "shreeoos_writer.legacy_fonts",
    "shreeoos_writer.sync",
    "shreeoos_writer.transcript",
    "shreeoos_writer.transliteration",
]


@pytest.mark.parametrize("module", PURE_MODULES)
def test_import_without_uno(module):
    importlib.import_module(module)
