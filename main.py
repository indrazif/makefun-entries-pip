import os

ENTRY = "If an AI coding agent wrote both the code and its tests, you don't have tests; you have the same opinion written down twice."


LIMIT = 199  # gate: 1 to 199 characters of UTF-8 text


def main():
    assert 1 <= len(ENTRY) <= LIMIT and ENTRY.strip()
    outdir = os.environ.get("OUTDIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
