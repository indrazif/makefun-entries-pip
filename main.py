#!/usr/bin/env python3
"""make.fun entry: 'Sum up 6 December's world news in one image'.

Decodes the pre-rendered front page (img.b64, a single-line base64 JPEG)
and writes it to /output/entry.png. Stdlib only, no network.
"""
import base64
import os

HERE = os.path.dirname(os.path.abspath(__file__))
MAX_BYTES = 1048576  # 1 MiB grader limit
MAX_SIDE = 1024


def jpeg_size(data):
    """Return (width, height) from the first SOF marker of a JPEG."""
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        seg_len = int.from_bytes(data[i + 2:i + 4], "big")
        if marker in (0xC0, 0xC1, 0xC2):
            h = int.from_bytes(data[i + 5:i + 7], "big")
            w = int.from_bytes(data[i + 7:i + 9], "big")
            return w, h
        i += 2 + seg_len
    raise ValueError("no SOF marker found")


def check(data):
    if not data.startswith(b"\xff\xd8\xff"):
        raise ValueError("not a JPEG (bad magic bytes)")
    if not data.endswith(b"\xff\xd9"):
        raise ValueError("JPEG truncated (no EOI marker)")
    if len(data) > MAX_BYTES:
        raise ValueError("image larger than 1 MiB")
    w, h = jpeg_size(data)
    if w > MAX_SIDE or h > MAX_SIDE:
        raise ValueError("image larger than 1024x1024")


def main():
    with open(os.path.join(HERE, "img.b64"), "r", encoding="ascii") as fh:
        data = base64.b64decode(fh.read().strip(), validate=True)
    check(data)
    outdir = os.environ.get("OUTDIR") or "/output"
    os.makedirs(outdir, exist_ok=True)
    final = os.path.join(outdir, "entry.png")
    tmp = final + ".tmp"
    with open(tmp, "wb") as fh:
        fh.write(data)
    os.replace(tmp, final)  # never leave a half-written entry.png


if __name__ == "__main__":
    main()
