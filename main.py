"""One-line excuse for hitting snooze: writes /output/entry.txt."""

import os

LINE = (
    "Please, alarm, five more minutes: my dreams just reached the part "
    "where I'm rich, rested, and somehow already at work."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
