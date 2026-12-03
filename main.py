#!/usr/bin/env python3
"""Entrypoint for the news-image-20261203 make.fun entry.

Copies the finished news image (entry.png, bundled next to this script)
into the output directory named by $MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
import shutil
import sys

SOURCE_NAME = "entry.png"


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(script_dir, SOURCE_NAME)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, SOURCE_NAME)

    if not os.path.isfile(source):
        print(f"error: source image not found: {source}", file=sys.stderr)
        return 1

    shutil.copyfile(source, destination)
    print(f"wrote {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
