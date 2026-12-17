"""The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain.

Writes one funny line, in the umbrella's own voice, to /output/entry.txt.
"""

import os

ENTRY = (
    "I quit the moment you zipped up that smug raincoat, patted its hood, "
    "and still expected me to hover over you both like unpaid weather insurance."
)


def main() -> None:
    # Gate guard: exactly one line, within the 280-character cap.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 280
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
