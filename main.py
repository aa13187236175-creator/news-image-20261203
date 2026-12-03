#!/usr/bin/env python3
"""news-image-20261203 entrypoint.

The finished image (entry.png, an AI-generated newspaper front page
summing up the six verified headlines of Thursday 3 December 2026 in
headlines.json) is committed next to this file. The program copies it
to the output directory, then checks the copy against the
competition's image gate (PNG or JPEG, at most 1 MiB, at most
1024x1024) and refuses loudly if it violates it.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_DIM = 1024


def png_size(data: bytes):
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def jpeg_size(data: bytes):
    if data[:2] != b"\xff\xd8":
        return None
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[i + 5 : i + 9])
            return width, height
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        seg_len = struct.unpack(">H", data[i + 2 : i + 4])[0]
        i += 2 + seg_len
    return None


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)

    data = open(dst, "rb").read()
    if data != open(src, "rb").read():
        print("entry.png: copied file differs from the committed image", file=sys.stderr)
        return 1
    size = png_size(data) or jpeg_size(data)
    if size is None:
        print("entry.png: not a PNG or JPEG image", file=sys.stderr)
        return 1
    width, height = size
    if len(data) > MAX_BYTES:
        print(f"entry.png: {len(data)} bytes exceeds the 1 MiB limit", file=sys.stderr)
        return 1
    if width > MAX_DIM or height > MAX_DIM:
        print(f"entry.png: {width}x{height} exceeds the 1024x1024 limit", file=sys.stderr)
        return 1
    print(f"entry.png: {width}x{height}, {len(data)} bytes -> {dst}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
