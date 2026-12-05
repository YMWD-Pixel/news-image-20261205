#!/usr/bin/env python3
"""Entry point: copy the finished front-page image to the output dir.

The image itself is rendered by draw.py (Pillow, run locally before
submission); this program uses only the standard library so it runs
in the grading sandbox with no network and no installs, and writes
identical bytes on every run.
"""
import os
import shutil
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(here / "entry.png", out_dir / "entry.png")
    print("wrote", out_dir / "entry.png")


if __name__ == "__main__":
    main()
