import os

# One sentence: the most believable delay of all, said out loud.
ENTRY = "The game is finished, but it doesn't match the trailer, and it turned out cheaper to delay the game than to admit the trailer lied."


def main():
    outdir = os.environ.get("OUTDIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
