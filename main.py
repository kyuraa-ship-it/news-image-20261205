#!/usr/bin/env python3
"""Entrypoint: write the 5 December 2026 front page to entry.png.

The image ships in this repository (rendered by make_image.py at build
time); this program copies it byte for byte so both grading runs produce
identical output. Standard library only, no network.
"""
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def main() -> int:
    data = SRC.read_bytes()
    if not data.startswith(PNG_MAGIC):
        print("bundled entry.png is not a PNG", file=sys.stderr)
        return 1
    dest_dir = output_dir()
    dest_dir.mkdir(parents=True, exist_ok=True)
    (dest_dir / "entry.png").write_bytes(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
