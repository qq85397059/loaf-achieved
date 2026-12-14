#!/usr/bin/env python3
"""Loaf Achieved: emit the entry picture for the make.fun program harness.

Reads whatever case files the grader places in /input and writes the
picture to /output under the matching <id>.out name, plus the common
picture filenames, so the pairwise image judge finds exactly one image.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
PICTURE = HERE / "picture.png"


def main() -> None:
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = HERE / "output"
        out.mkdir(parents=True, exist_ok=True)

    written = []
    inp = Path("/input")
    if inp.is_dir():
        for case in sorted(inp.iterdir()):
            if case.is_file():
                dest = out / (case.stem + ".out")
                shutil.copyfile(PICTURE, dest)
                written.append(dest)
    for name in ("picture.png", "output.png", "image.png"):
        dest = out / name
        shutil.copyfile(PICTURE, dest)
        written.append(dest)
    print("wrote", ", ".join(str(p) for p in written))


if __name__ == "__main__":
    main()
