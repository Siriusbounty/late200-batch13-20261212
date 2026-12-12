"""Entry: Funniest One-Line Excuse for Being Late (max 200 characters)."""

import os

LINE = (
    "I left early, then my neighbor's toddler needed a witness for a magic "
    "trick, and the rabbit — a sock — took four encores to disappear."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
