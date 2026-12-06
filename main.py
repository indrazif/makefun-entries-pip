import os

# One sentence, a studio statement quietly falling apart.
ENTRY = "Our biggest game has been delayed again, entirely because of the horse, and we ask that you respect its privacy at this difficult time."


def main():
    outdir = os.environ.get("OUTDIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
