"""One-line SOL call for tomorrow, written to /output/entry.txt.

Revised after running the entry once: keep the call, tighten the gate.
"""

import os

CALL = (
    "SOL holds $59.50 tonight and claws back to $62 tomorrow; "
    "lose $59 and $56 comes fast, so the trade is long the bounce "
    "with a hard stop, not long the hope."
)


def main() -> None:
    # Gate: one line, at most 240 characters.
    assert 1 <= len(CALL) <= 240, len(CALL)
    assert "\n" not in CALL
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CALL + "\n")


if __name__ == "__main__":
    main()
