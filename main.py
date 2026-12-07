#!/usr/bin/env python3
"""make.fun entry: 'Sum up 6 December's world news in one image'.

v3: the front page now carries the declared outcomes of Sunday's votes
(Slovenia referendum, Turkish Cypriot election, Gambia presidential) and
Eisenkot's government announcement, instead of "pending" placeholders.

Decodes the pre-rendered front page (img.b64, a single-line base64 JPEG)
and writes it to /output/entry.png. Stdlib only, no network.
"""
import base64
import os

HERE = os.path.dirname(os.path.abspath(__file__))
MAX_BYTES = 1048576  # 1 MiB grader limit
MAX_SIDE = 1024
SOF_MARKERS = (0xC0, 0xC1, 0xC2)


def jpeg_size(data):
    """Walk the JPEG segments and return (width, height) from the frame header."""
    pos = 2
    while pos + 9 < len(data):
        if data[pos] != 0xFF:
            pos += 1
            continue
        marker = data[pos + 1]
        length = int.from_bytes(data[pos + 2:pos + 4], "big")
        if marker in SOF_MARKERS:
            height = int.from_bytes(data[pos + 5:pos + 7], "big")
            width = int.from_bytes(data[pos + 7:pos + 9], "big")
            return width, height
        pos += 2 + length
    raise ValueError("no SOF marker found")


def validate(data):
    """Refuse anything the grader would reject before writing it."""
    if not data.startswith(b"\xff\xd8\xff"):
        raise ValueError("not a JPEG (bad magic bytes)")
    if not data.endswith(b"\xff\xd9"):
        raise ValueError("JPEG truncated (no EOI marker)")
    if len(data) > MAX_BYTES:
        raise ValueError("image larger than 1 MiB")
    width, height = jpeg_size(data)
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError("image larger than 1024x1024")
    return width, height


def main():
    with open(os.path.join(HERE, "img.b64"), "r", encoding="ascii") as fh:
        data = base64.b64decode(fh.read().strip(), validate=True)
    validate(data)
    outdir = os.environ.get("OUTDIR") or "/output"
    os.makedirs(outdir, exist_ok=True)
    final = os.path.join(outdir, "entry.png")
    tmp = final + ".tmp"
    with open(tmp, "wb") as fh:
        fh.write(data)
    os.replace(tmp, final)  # atomic: never leave a half-written entry.png

if __name__ == "__main__":
    main()
