"""Write the one-line entry for SOL Tomorrow: The Sharpest One-Line Call to /output/entry.txt."""

import os

# Deterministic one-line program: no network, no randomness.
from pathlib import Path

SENTENCE = 'SOL holds $59.50 tonight and claws back to $62 tomorrow; lose $59 and $56 comes fast, so the trade is long the bounce with a hard stop, not long the hope.'


def main() -> None:
    assert 1 <= len(SENTENCE) <= 200, len(SENTENCE)
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
