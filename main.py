#!/usr/bin/env python3
"""Write the one-line excuse for being late to /output/entry.txt."""

import os

# Draft candidates considered (judge: funny > unexpected > tight > retellable;
# avoid the obvious traffic / alarm / cat routes):
# 1. Goose blocks the gate, takes a sandwich as a toll, eats it slowly
#    in front of me to confirm who owns the street. (visual, but the
#    punchline is only "goose is rude" -- a familiar internet joke.)
# 2. Locked in a revolving door with a man carrying a wedding cake;
#    neither of us willing to be the villain in that story.
# 3. Trousers split, spare pair at the dry cleaner's, dry cleaner is
#    my ex -- we needed closure.
# 4. Elevator stops between floors; a stranger pitches his podcast;
#    I now own 40% of nothing.
# 5. Smart lock updates, forgets me, demands my childhood goldfish's
#    name as proof; it was Sir Bubbles, I panicked and said Greg.
# 6. Neighbour's toddler hides my shoes in the washing machine; found
#    them when the spin cycle started applauding.
# Picked #5 over #1: a specific absurd-but-plausible chain (overnight
# update -> lock forgets its owner -> security question -> panic),
# and the last short sentence is the turn -- he failed his own goldfish.
# "Sir Bubbles" vs "Greg" is the retellable detail; no traffic/alarm/cat.
TEXT = (
    "Sorry I'm late: my smart lock updated overnight, forgot who I "
    "was, and asked my childhood goldfish's name. It was Sir Bubbles. "
    "I panicked and said Greg."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
