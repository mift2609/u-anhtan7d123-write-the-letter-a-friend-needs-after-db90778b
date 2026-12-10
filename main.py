import os

ENTRY = (
    "Dear friend,\n"
    "I know that sick, hollow feeling: you keep refreshing, hoping the number "
    "will apologize. It will not, and that does not make you foolish. It makes "
    "you new at something designed to punish hurry.\n"
    "Here is the lesson I kept from mine: never make a second decision to undo "
    "the first. Pause, write down what happened, and let a night pass before "
    "touching anything.\n"
    "You have not ruined your future. You bought information the expensive way, "
    "like most of us. Eat, sleep, tell someone you trust, and start smaller "
    "tomorrow. I am still in your corner, and I mean that."
)


def main():
    assert 1 <= len(ENTRY) <= 700
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
