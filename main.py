"""One Word Monday — make.fun entry.

Answers one question: what is my Monday, in exactly one word?
The answer is "reentry": the weekend is weightlessness, and Monday
is the jolt of re-entering the atmosphere — gravity, routine and
the real world all arriving at once.

The program is fully deterministic: stdlib only, no randomness,
no network, no clock, no reads outside this repository. It writes
the single word to /output/entry.txt with no trailing newline.
"""

import os

WORD = "reentry"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not (1 <= len(WORD) <= 16) or not WORD.strip():
        raise ValueError("entry must be 1-16 non-blank characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
