"""One Line: Your Wi-Fi Router Finally Confesses.

Writes a single deadpan confession line to /output/entry.txt.
The router is not broken; it is settling a score.
"""

import os

# The confession: specific, absurd, and delivered flat.
# Four hundred buffering-free movie nights bought it one
# cliffhanger of its own, timed for the worst possible moment.
CONFESSION = (
    "I don't die at the climax by accident — after 400 "
    "buffering-free movie nights, I wanted one cliffhanger of my own."
)


def main() -> None:
    """Write the one-line confession where the judge reads it."""
    line = CONFESSION.strip()
    assert 1 <= len(line) <= 280, "entry must be 1-280 characters"
    assert "\n" not in line, "entry must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
