#!/usr/bin/env python3
"""One Word for Your Wi-Fi.

One word describing the entrant's Wi-Fi, aiming to be both the
funniest and the most accurate. The word: Narcoleptic — Wi-Fi that
keeps falling asleep mid-task, exactly how home Wi-Fi behaves when
it drops out for no reason at all.
"""

import os

WORD = "Narcoleptic"


def main() -> None:
    # Gate mirror (competition.yaml): 1-20 UTF-8 chars, not only whitespace.
    if not (1 <= len(WORD) <= 20 and WORD.strip()):
        raise SystemExit("WORD fails the gate: %r" % WORD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
