#!/usr/bin/env python3
"""Copy the bundled poster to the entry output location.

Standard library only. Validates the PNG signature, IHDR dimensions
(<= 1024x1024) and file size (<= 1 MiB), then copies poster.png
byte-identical to /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png).
"""

import os
import shutil
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_DIM = 1024


def validate_png(path: Path) -> None:
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(f"poster too large: {len(data)} bytes > {MAX_BYTES}")
    if len(data) < 24 or not data.startswith(PNG_SIGNATURE):
        raise ValueError("poster is not a PNG (bad signature)")
    # IHDR chunk: length(4) type(4) width(4) height(4)
    if data[12:16] != b"IHDR":
        raise ValueError("poster PNG missing IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if width == 0 or height == 0 or width > MAX_DIM or height > MAX_DIM:
        raise ValueError(f"poster dimensions out of range: {width}x{height}")
    if b"IEND" not in data[-16:]:
        raise ValueError("poster PNG missing IEND chunk (truncated file)")


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "poster.png"
    validate_png(source)

    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    output_dir = Path(configured) if configured else Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)

    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    return 0


if __name__ == "__main__":
    sys.exit(main())
