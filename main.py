#!/usr/bin/env python3
"""Hot Take entry: one opinion about AI-written tests, saved as UTF-8 text."""
from pathlib import Path
import os
import sys

ENTRY = "If an AI coding agent wrote both the code and its tests, you don't have tests; you have the same opinion written down twice."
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
