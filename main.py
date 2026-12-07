import os

PITCH = (
    'Name: Inherited Laws\n'
    'Hook: Each time your bread thief is caught, you write one new law for the kingdom, and every heir after you must survive under every law you ever wrote.\n'
    'Core loop: Snatch a loaf and cross one crowded market screen in 40 seconds while guards enforce your old laws ("no running near fountains", "hats are illegal"); when caught, pick 1 of 3 law cards for your heir.\n'
    'Why replay: Laws combo into exploits you engineered: "guards fear chickens" plus "chickens roam free" opens a highway, "bread is free" sparks a riot; 80 cards, a 12-law cap that forces repeals, and a daily seed where everyone inherits the same kingdom.'
)
MAX_CHARS = 800
MAX_WORDS = 120
# The pitch's engine: one stolen loaf becomes law, and law becomes the level.
# Every heir inherits the kingdom the last thief left behind.
LAW_CAP = 12
CARDS = 80
DAILY_SEED_NOTE = "everyone inherits the same kingdom each day"


def main():
    lines = PITCH.split("\n")
    if len(lines) != 4 or not all(part.strip() for part in lines):
        raise SystemExit("pitch must be exactly four non-empty lines")
    if len(PITCH) > MAX_CHARS or len(PITCH.split()) > MAX_WORDS:
        raise SystemExit(f"pitch too long: {len(PITCH)} chars, {len(PITCH.split())} words")
    outdir = os.environ.get("OUTDIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
