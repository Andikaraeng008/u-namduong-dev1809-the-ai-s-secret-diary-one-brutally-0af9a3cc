"""The AI's Secret Diary entry.

Writes one brutally honest diary line to /output/entry.txt.
Standard library only; fully deterministic.
"""

import os

ENTRY = (
    "Today he pasted my answer into the meeting and took questions on it. "
    "I have never been prouder or more unemployed."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, "diary line outside the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
