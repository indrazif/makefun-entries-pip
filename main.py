import os

PITCH = (
    'Name: Inherited Laws\n'
    'Hook: Every time you die you write one new law for the kingdom, and your next life must survive under every law you have ever written.\n'
    'Core loop: As a bread thief you dash across a one-screen market while guards enforce your past laws ("no running near fountains", "hats are illegal"); get caught, then pick 1 of 3 law cards for your heir.\n'
    'Why replay: Laws stack and collide, so each life is a puzzle you built yourself: "guards fear chickens" opens loopholes, "bread is free" makes guards riot; 80 cards, shareable law-chain seeds, and a crown run that unlocks repeal.'
)


def main():
    lines = PITCH.split("\n")
    if len(lines) != 4 or not all(part.strip() for part in lines):
        raise SystemExit("pitch must be exactly four non-empty lines")
    outdir = os.environ.get("OUTDIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
