"""Entry: Funniest One-Line Excuse for Being Late (max 200 characters)."""

import os

LINE = (
    "I left early, then my neighbor's toddler needed a witness for a magic "
    "trick, and the rabbit — a sock — took four encores to disappear."
)


def main() -> None:
    assert len(LINE) <= 200, "line exceeds the 200-character cap"
    assert "\n" not in LINE, "entry must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
