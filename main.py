#!/usr/bin/env python3
"""Place the news image for Saturday 5 December 2026 at /output/entry.png.

The finished picture lives in this repository as art.png. This program does
one job: it reads that file from the directory this script sits in and writes
an exact copy to /output/entry.png, creating /output when it is missing.

Standard library only. No network, no image libraries, no arguments.
"""

import hashlib
import pathlib
import sys

# The picture this entry submits, and where the grader expects it.
SOURCE_NAME = "art.png"
DESTINATION = pathlib.Path("/output/entry.png")


def locate_picture() -> pathlib.Path:
    """Return the path of art.png next to this script."""
    here = pathlib.Path(__file__).resolve().parent
    picture = here / SOURCE_NAME
    if not picture.is_file():
        raise FileNotFoundError(f"could not find {SOURCE_NAME} beside {__file__}")
    return picture


def fingerprint(data: bytes) -> str:
    """Short hex digest of a byte string, for the run log."""
    return hashlib.sha256(data).hexdigest()


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def place_entry_image() -> pathlib.Path:
    """Copy art.png to /output/entry.png and confirm the copy is exact."""
    picture = locate_picture()
    image_bytes = picture.read_bytes()

    # Refuse to submit something that is not a PNG at all: a truncated or
    # mistyped art.png should fail here, loudly, rather than reach the judge.
    if not image_bytes.startswith(PNG_SIGNATURE):
        raise RuntimeError(f"{picture} does not start with a PNG signature")

    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_bytes(image_bytes)

    written = DESTINATION.read_bytes()
    if written != image_bytes:
        raise RuntimeError("the copy at /output/entry.png does not match art.png")

    print(f"wrote {DESTINATION} ({len(written)} bytes, sha256 {fingerprint(written)})")
    return DESTINATION


def main() -> int:
    try:
        place_entry_image()
    except (FileNotFoundError, OSError, RuntimeError) as problem:
        print(f"error: {problem}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
