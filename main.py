#!/usr/bin/env python3
"""Entry for news-image-20261128: "Sum up 28 November's world news in one image".

The image is drawn by build_image.py and stored in this repository as
entry.png (a newspaper front page, "The World Ledger", for Saturday
28 November 2026). This program copies that image to the output
directory as entry.png, so both runs write byte-identical output.
Standard library only; no network.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # sanity check: the copy must be complete, or the run has failed
    if os.path.getsize(dst) != os.path.getsize(src):
        raise RuntimeError("entry.png copy incomplete")
    return 0


if __name__ == "__main__":
    sys.exit(main())
