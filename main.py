import os

ENTRY = "Looks good, one tiny thing: the only test you deleted in this PR is the one called test_never_charges_customer_twice."


LIMIT = 280  # gate: 1 to 280 characters of UTF-8 text


def main():
    assert 1 <= len(ENTRY) <= LIMIT and ENTRY.strip()
    outdir = os.environ.get("OUTDIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
