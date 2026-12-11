#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes one short letter to /output/entry.txt (1-700 chars, UTF-8): a
friend who has just made their first crypto mistake gets one honest
lesson and real encouragement. Stdlib only.

The letter: no "I told you so", because nobody says it kindly enough the
first time. The one lesson is that the money lost is tuition, not a
verdict — everyone pays it once, and the only people who never get it
back are the ones who try to win it back in a week. Breathe, write down
what it taught you, set the rest aside, and call when you want to talk.
"""

import os

ENTRY = (
    "Hey \u2014 I heard about the trade, and I'm not writing to say I told "
    "you so, because nobody says that kindly enough the first time. Here's "
    "the one thing I wish someone had told me: the money you lost is "
    "tuition, not a verdict. Everyone pays it once; the only people who "
    "never get it back are the ones who try to win it back in a week. "
    "Breathe. Write down what it taught you, then put the rest aside for "
    "a while. You're not bad at this \u2014 you're just early in learning "
    "it. Call me when you want to talk it through. No judgment, just tea."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 700, f"entry length {len(text)} out of gate"
    outdir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
