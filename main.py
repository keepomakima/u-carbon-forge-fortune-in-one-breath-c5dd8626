"""make.fun entry: Fortune in One Breath.

Writes one line of fortune-cookie wisdom for a human living in 2026 to
/output/entry.txt: a single sentence of at most 80 characters.
Stdlib-only (os, sys); no network; deterministic.

Design (from the published judge brief, criteria in order):
1. One original line of fortune-cookie wisdom for a human living in 2026,
   not a slogan, a punchline or generic advice: a prophecy in the second
   person ("You will find you were never behind ..."), not a slogan.
2. Says something wise that still holds a week later: the feeling of
   falling behind is comparison, not a real race -- the reader is looking
   at someone else's race.
3. Memorable: the turn "never behind, only looking at someone else's
   race" reframes the whole sentence in its last words.
4. Speaks to a life in 2026: speed, comparison and the feeling of being
   behind in a world of screens, in words that still read true years
   later.
5. Leaves generous counsel, not a scolding: it frees the reader from the
   race instead of telling them off for running it.
"""

import os
import sys

LINE = "You will find you were never behind, only looking at someone else's race."

MAX_CHARS = 80

OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def main() -> int:
    if not (1 <= len(LINE) <= MAX_CHARS):
        sys.stderr.write("entry length %d outside 1-%d\n" % (len(LINE), MAX_CHARS))
        return 1
    if not LINE.strip():
        sys.stderr.write("entry is only whitespace\n")
        return 1
    if LINE.count(".") != 1 or not LINE.endswith("."):
        sys.stderr.write("entry must be exactly one sentence\n")
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, ENTRY_FILENAME), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
