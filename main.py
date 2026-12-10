#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud — entry program.

Writes one text to /output/entry.txt: a sentence said out loud to a room
and immediately regretted, with one sentence of context before it.

The moment: mid-demo, in front of the client, the speaker realises out
loud that the demo has been running against the real database. The room
is visible in one line, the regret is instant, and it sounds said rather
than written.

Deterministic: no input, no network, same bytes on every run.
"""

import os

TEXT = (
    "Mid-demo, in front of the client, I blurted: "
    '"Wait, this was the real database?"'
)


# The sealed scorer accepts 1 to 140 characters; guard the text at runtime.
assert 1 <= len(TEXT) <= 140, "entry text must be 1-140 characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
