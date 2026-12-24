#!/usr/bin/env python3
"""Build the installable LibreOffice extension (.oxt).

Usage:
    python3 writer-extension/build.py [--output path.oxt]

The .oxt is a plain ZIP whose root contains description.xml and META-INF/.
The build fails if a source file is missing from META-INF/manifest.xml, so the
package cannot silently break after adding a module.
"""

from __future__ import annotations

import argparse
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent
MANIFEST = "META-INF/manifest.xml"

# Files included in the package, relative to ROOT.
STATIC_FILES = (
    "description.xml",
    "Addons.xcu",
    "ProtocolHandler.xcu",
    "dispatch.py",
    "README.md",
    "THIRD_PARTY_NOTICES.md",
    "description/desc_en.txt",
    "icons/icon.png",
    MANIFEST,
)


def _python_files() -> list[str]:
    base = ROOT / "pythonpath"
    return [
        str(p.relative_to(ROOT)).replace("\\", "/")
        for p in sorted(base.rglob("*.py"))
        if "__pycache__" not in p.parts
    ]


def package_files() -> list[str]:
    return list(STATIC_FILES) + _python_files()


def _manifest_entries() -> set[str]:
    tree = ET.parse(ROOT / MANIFEST)
    ns = {"m": "http://openoffice.org/2001/manifest"}
    entries = set()
    for node in tree.getroot().findall("m:file-entry", ns):
        path = node.attrib.get("{http://openoffice.org/2001/manifest}full-path", "")
        if path:
            entries.add(path)
    return entries


def validate() -> None:
    files = package_files()
    missing = [f for f in files if not (ROOT / f).exists()]
    if missing:
        raise SystemExit("Missing files: " + ", ".join(missing))
    entries = _manifest_entries()
    unlisted = [f for f in files if f != MANIFEST and f not in entries]
    if unlisted:
        raise SystemExit("These files are not listed in META-INF/manifest.xml: " + ", ".join(unlisted))
    # Parse the XML up front for a clear error instead of a broken install.
    for name in ("description.xml", "Addons.xcu", "ProtocolHandler.xcu", MANIFEST):
        ET.parse(ROOT / name)


def build(output: Path) -> Path:
    validate()
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for relative in package_files():
            archive.write(ROOT / relative, arcname=relative)
    return output


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "dist" / "shreeoos-writer.oxt",
        help="Output .oxt path (default: writer-extension/dist/shreeoos-writer.oxt)",
    )
    args = parser.parse_args(argv)
    try:
        path = build(args.output)
    except (OSError, ET.ParseError, SystemExit) as exc:
        print(f"Build failed: {exc}", file=sys.stderr)
        return 1
    print(f"Built {path} ({path.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
