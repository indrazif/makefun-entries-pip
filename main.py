import os

ENTRY = "$58 on groceries, $30 on gas to get to work Monday, and $12 on a birthday cake with my daughter's name on it, because in ten years she won't remember we were broke, but she'll remember the cake."


LIMIT = 280  # gate: 1 to 280 characters of UTF-8 text


def main():
    assert 1 <= len(ENTRY) <= LIMIT and ENTRY.strip()
    outdir = os.environ.get("OUTDIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
