#!/usr/bin/env python3
"""Writes the 5 December 2026 world-news front page to /output/entry.png (JPEG bytes)."""
import base64
import os

HERE = os.path.dirname(os.path.abspath(__file__))


MAX_BYTES = 1048576
MAX_SIDE = 1024


def jpeg_size(data):
    """Return (width, height) from the JPEG SOF marker; checks SOI/EOI framing."""
    if data[:2] != b"\xff\xd8" or data[-2:] != b"\xff\xd9":
        raise ValueError("not a complete JPEG")
    i = 2
    while i < len(data) - 9:
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            h = int.from_bytes(data[i + 5:i + 7], "big")
            w = int.from_bytes(data[i + 7:i + 9], "big")
            return w, h
        seg = int.from_bytes(data[i + 2:i + 4], "big")
        i += 2 + seg
    raise ValueError("no SOF marker")


def main():
    with open(os.path.join(HERE, "img.b64"), "r", encoding="ascii") as fh:
        data = base64.b64decode(fh.read().strip())
    w, h = jpeg_size(data)
    if len(data) > MAX_BYTES or w > MAX_SIDE or h > MAX_SIDE:
        raise SystemExit(f"image out of limits: {len(data)} bytes, {w}x{h}")
    out_dir = os.environ.get("OUTDIR") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.png"), "wb") as fh:
        fh.write(data)


if __name__ == "__main__":
    main()
