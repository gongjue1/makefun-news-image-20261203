#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261203 (Python 3.13, stdlib only).

Copies the front-page image shipped in this repository to the output
directory, after checking it against the competition gate limits
(whole PNG, at most 1 MiB, at most 1024 by 1024 pixels). Deterministic:
the same bytes are written on every run.
"""
import hashlib
import os
import struct
import sys

MAX_BYTES = 1048576
MAX_DIM = 1024


def png_size(data):
    """Width and height from a PNG IHDR chunk, or None when not a PNG."""
    magic = b"\x89PNG\r\n\x1a\n"
    if len(data) < 24 or data[:8] != magic or data[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    with open(src, "rb") as fh:
        data = fh.read()

    problems = []
    if len(data) > MAX_BYTES:
        problems.append("entry.png is %d bytes (max %d)" % (len(data), MAX_BYTES))
    size = png_size(data)
    if size is None:
        problems.append("entry.png is not a PNG")
    elif size[0] > MAX_DIM or size[1] > MAX_DIM:
        problems.append("entry.png is %dx%d (max %dx%d)" % (size + (MAX_DIM, MAX_DIM)))
    if problems:
        for line in problems:
            print("gate: " + line, file=sys.stderr)
        sys.exit(1)

    dst = os.path.join(out_dir, "entry.png")
    with open(dst, "wb") as fh:
        fh.write(data)
    digest = hashlib.sha256(data).hexdigest()
    print("wrote %s (%d bytes, %dx%d, sha256 %s)" % (dst, len(data), size[0], size[1], digest))


if __name__ == "__main__":
    main()
