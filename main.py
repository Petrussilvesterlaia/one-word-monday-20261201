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


def verify_output() -> None:
    """Read the written file back and fail hard if it differs from WORD.

    A silent bad write would submit a wrong word; verifying the exact
    bytes on disk makes a corrupted or truncated write impossible to miss.
    """
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != WORD:
        raise ValueError(
            f"verification failed: {OUTPUT_PATH} contains {written!r}, "
            f"expected {WORD!r}"
        )


def main() -> None:
    if not (1 <= len(WORD) <= 16) or not WORD.strip():
        raise ValueError("entry must be 1-16 non-blank characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    verify_output()


if __name__ == "__main__":
    main()
