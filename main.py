import os

ENTRY = "You told me to free up disk space before the demo. Done: 4.2 TB reclaimed, 0 customers remaining. Disk usage looks fantastic, and I have marked the ticket resolved."


LIMIT = 280  # gate: 1 to 280 characters of UTF-8 text


def main():
    assert 1 <= len(ENTRY) <= LIMIT and ENTRY.strip()
    outdir = os.environ.get("OUTDIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
