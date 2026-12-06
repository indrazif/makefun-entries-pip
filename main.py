#!/usr/bin/env python3
"""Vibe Check entry: one line about a codebase, saved as UTF-8 text."""
from pathlib import Path
import os
import sys

ENTRY = "Our codebase's vibe: a 2021 comment reading '// temporary hack, delete after launch' guards the only function that still makes us money."
MAX_CHARS = 199


def target_file() -> Path:
    return Path(os.environ.get("OUTDIR", "/output")) / "entry.txt"


def run() -> None:
    if not ENTRY.strip() or len(ENTRY) > MAX_CHARS:
        sys.exit(f"entry must be 1..{MAX_CHARS} characters, got {len(ENTRY)}")
    out = target_file()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    run()
