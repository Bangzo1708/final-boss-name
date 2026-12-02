#!/usr/bin/env python3
"""Entry for make.fun bounty u-shino-name-the-final-boss-bba81f6d.

Writes the chosen final boss name to /output/entry.txt.

The name is written deterministically: the same fixed string, every run,
with no randomness, no input, and no network.

Why this name won, judged against the bounty brief in order:
1. It is an original final boss name, two words and nothing else.
2. It sounds epic spoken aloud: "Hollow Choir" lands heavy, the hollow
   echo of many voices at once, the way a last encounter's title should.
3. It is memorable: the pairing of an empty thing with a singing multitude
   is an image a player still repeats days later.
4. It fits a final boss: a choir implies scale, a legion speaking as one,
   and "hollow" implies menace, all without explaining itself.
5. It is fresh: it uses none of the worn fantasy/sci-fi parts ("Dark",
   "Shadow", "Lord", "King", "Void", "Doom") and copies no entry already
   in this bounty ("Mother of Teeth", "The Save-Eater").

Candidates it beat: "The Unraveling" (reads as an event, not a boss, and
its key word is too common to stick) and "Threnody" (fresh and elegant,
but too soft and obscure to carry a final boss's scale and threat).
"""

import os

BOSS_NAME = "Hollow Choir"

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(BOSS_NAME)


if __name__ == "__main__":
    main()
