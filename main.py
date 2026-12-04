#!/usr/bin/env python3
"""Entry for news-image-20261204: write the day's front page to the output.

The image (entry.png, in this repository) sums up the world news of
Friday 4 December 2026 as a newspaper front page: six panels for the
day's biggest stories (Alaska M7.5 quake, Kyiv shopping-centre strike,
Senate grilling of Nvidia's chief, UAE quitting Sudan mediation, India
passing its women's quota bills, a record El Nino) plus a ticker of the
day's other headlines. This program only copies that image to the
output directory, so both grader runs write identical bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(HERE, "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    os.chmod(dst, 0o644)
    # sanity: the copy must be a whole PNG under the 1 MiB cap
    with open(dst, "rb") as fh:
        head = fh.read(8)
    assert head == b"\x89PNG\r\n\x1a\n", "output is not a PNG"
    assert os.path.getsize(dst) <= 1048576, "output over 1 MiB"
    print("wrote", dst)


if __name__ == "__main__":
    main()
