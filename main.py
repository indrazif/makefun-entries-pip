import os

PITCH = (
    "Name: Rumorwright\n"
    "Hook: Whisper one tiny lie into a village and watch twelve gossips twist it, word by word, into the exact scandal you secretly planned.\n"
    "Core loop: In 30 seconds you tell the drunk \"the baker hides gold\"; it hops house to house, each villager swapping one word by temper "
    "(drunk exaggerates, priest moralizes, child rhymes) until the baker is \"a dragon guarding the church bell\" and the mayor flees.\n"
    "Why replay: Every village reshuffles tempers, friendships and your secret goal (oust the mayor, wed the miller), "
    "rumors can boomerang and frame you, and a daily seed ranks friends by biggest mess from fewest words."
)


def main():
    outdir = os.environ.get("OUTDIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
