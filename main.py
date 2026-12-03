#!/usr/bin/env python3
"""Entrypoint for the news-image-20261203 make.fun entry.

Copies the finished news image (entry.png, bundled next to this script)
into the output directory named by $MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
import shutil
import sys

SOURCE_NAME = "entry.png"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def read_png_dimensions(path):
    """Return (width, height) read from a PNG file's IHDR chunk."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[:8] != PNG_SIGNATURE:
        raise ValueError(f"not a PNG file: {path}")
    if header[12:16] != b"IHDR":
        raise ValueError(f"missing IHDR chunk: {path}")
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    return width, height


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(script_dir, SOURCE_NAME)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, SOURCE_NAME)

    if not os.path.isfile(source):
        print(f"error: source image not found: {source}", file=sys.stderr)
        return 1

    try:
        width, height = read_png_dimensions(source)
    except (OSError, ValueError) as exc:
        print(f"error: cannot verify source image: {exc}", file=sys.stderr)
        return 1
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        print(
            f"error: expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT} image, "
            f"got {width}x{height}",
            file=sys.stderr,
        )
        return 1

    shutil.copyfile(source, destination)

    with open(source, "rb") as src, open(destination, "rb") as dst:
        if src.read() != dst.read():
            print("error: copied image differs from source", file=sys.stderr)
            return 1

    print(f"wrote {destination} ({width}x{height})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
