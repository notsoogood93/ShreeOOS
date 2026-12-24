import ast
import importlib.util
import py_compile
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent


def _load_build():
    spec = importlib.util.spec_from_file_location("shreeoos_build", ROOT / "build.py")
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def test_build_and_manifest(tmp_path: Path):
    build = _load_build()
    out = tmp_path / "shreeoos-writer.oxt"
    build.build(out)
    assert out.exists() and out.stat().st_size > 1000
    with zipfile.ZipFile(out) as archive:
        names = set(archive.namelist())
        assert "description.xml" in names
        assert "META-INF/manifest.xml" in names
        assert "dispatch.py" in names
        assert "pythonpath/shreeoos_writer/transcript.py" in names
        assert "pythonpath/shreeoos_writer/uno_ui.py" in names
        assert not any(name.endswith(".pyc") for name in names)
        assert "tests/test_transcript.py" not in names
        assert "build.py" not in names
        for name in names:
            if name.endswith((".xml", ".xcu")):
                ET.fromstring(archive.read(name))


def test_python39_syntax_compatibility():
    # LibreOffice 24.8 bundles Python 3.9. ``from __future__ import annotations``
    # keeps PEP 604 annotations parseable there, but this test catches any
    # accidental 3.10+ syntax or runtime construct.
    for path in sorted((ROOT / "pythonpath").rglob("*.py")):
        ast.parse(path.read_text(encoding="utf-8"), filename=str(path), feature_version=(3, 9))
    ast.parse(
        (ROOT / "dispatch.py").read_text(encoding="utf-8"), filename="dispatch.py", feature_version=(3, 9)
    )


def test_every_python_file_compiles():
    for path in sorted((ROOT / "pythonpath").rglob("*.py")):
        py_compile.compile(str(path), doraise=True)
    py_compile.compile(str(ROOT / "dispatch.py"), doraise=True)


def test_all_source_files_are_in_manifest():
    build = _load_build()
    build.validate()
