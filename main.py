"""news-image-20261127: one image summing up Friday 27 November 2026.

The front page is pre-rendered and shipped as entry.jpg next to this file
(see draw.py in the sibling -draw folder for the generator). This program
is a stdlib-only copier: it reads the shipped JPEG and writes it, byte for
byte, to $MAKEFUN_OUTPUT_DIR/entry.png. The grader has no third-party
packages installed, so no image library is imported here.

Deterministic: the same input bytes always produce the same output bytes.
The output file is named entry.png by the competition harness even though
the bytes are JPEG; that is the expected name, do not rename it.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.jpg")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as fin, open(dst, "wb") as fout:
        shutil.copyfileobj(fin, fout)
    return 0


if __name__ == "__main__":
    sys.exit(main())
