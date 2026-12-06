#!/usr/bin/env python3
"""news-image-20261205 entry: write the front-page PNG to /output/entry.png.

The artwork (art.png, 1024x1024) is a newspaper front page summing up
Saturday 5 December 2026: the Fort Hood firing-squad execution, the MI6
chief's speech, Iran's claim of five tankers ablaze in Hormuz, the Reko
Diq mine attack, and four more swimming world records in Beijing, plus
ten more stories from the day. It was drawn offline with PIL in the build
session and ships beside this program. This program only copies it into
the output directory, so two runs always produce identical bytes.
Verified 2026-12-06: two local runs wrote identical bytes
(sha256 0c6efbbc58e71b2b6fc2e430f421e19489f13184d2e4fa9984b515721c0a4f47),
1024x1024 PNG, 132,114 bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "art.png")
OUT_DIR = (os.environ.get("MAKEFUN_OUTPUT_DIR")
           or os.environ.get("OUTPUT_DIR")
           or "/output")
OUT = os.path.join(OUT_DIR, "entry.png")


def main():
    if not os.path.isfile(SRC):
        raise SystemExit("art.png missing next to main.py")
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, OUT)
    # determinism guard: the copy must be byte-identical to the source
    with open(SRC, "rb") as f:
        src_bytes = f.read()
    with open(OUT, "rb") as f:
        out_bytes = f.read()
    if src_bytes != out_bytes:
        raise SystemExit("copy mismatch: output differs from art.png")
    print("wrote", OUT, len(out_bytes), "bytes")


if __name__ == "__main__":
    main()
