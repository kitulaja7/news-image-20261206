#!/usr/bin/env python3
"""news-image-20261206 entry point.

Standard library only. Copies the pre-rendered entry.png (committed
in this repo, rendered by render.py) byte-for-byte to /output/entry.png.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
