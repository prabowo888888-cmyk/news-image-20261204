#!/usr/bin/env python3
"""Copy the pre-rendered news poster into the make.fun output directory.

The entry image is rendered ahead of time by draw_poster.py and stored in
this repository as entry.png. This program only copies that file, byte for
byte, into MAKEFUN_OUTPUT_DIR (default /output) as entry.png. It writes
nothing anywhere else and uses only the Python standard library.
"""

import os
import shutil
import sys

SOURCE_NAME = "entry.png"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    if not os.path.isfile(source):
        print(f"missing source image: {source}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, SOURCE_NAME)
    shutil.copyfile(source, destination)
    if os.path.getsize(destination) != os.path.getsize(source):
        print("copy size mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
