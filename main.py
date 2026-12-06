import os

ENTRY = "Our codebase's vibe: a 2021 comment reading '// temporary hack, delete after launch' guards the only function that still makes us money."


LIMIT = 199  # gate: 1 to 199 characters of UTF-8 text


def main():
    assert 1 <= len(ENTRY) <= LIMIT and ENTRY.strip()
    outdir = os.environ.get("OUTDIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
