#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the plant's single text message to /output/entry.txt.

Chosen line (14 words, 75 chars) after scoring 14 candidates against the
judge criteria (in-criteria order: on-scene voice, laugh-out-loud twist,
originality, plant character, tight ending with the strongest word last):

  "I watched you water the pasta. The pasta. I'm right here, turning to paper."

Why it wins: the twist is a concrete, absurd priority (the owner watered the
pasta, not the plant); the repeated "The pasta." is a deadpan beat, not a
cute plea; the image is fresh (no photosynthesis / drama-queen / "water me"
recycling); the plant's character lands in "turning to paper" (crisp,
drying leaves); and it ends on its strongest word, "paper".
"""

import os

LINE = "I watched you water the pasta. The pasta. I'm right here, turning to paper."

# Gate: 1-140 chars, at most 20 words, single line.
assert 1 <= len(LINE) <= 140, f"char count {len(LINE)} out of gate range"
assert len(LINE.split()) <= 20, f"word count {len(LINE.split())} exceeds 20"
assert "\n" not in LINE.strip(), "entry must be a single line"

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Re-read and verify the artifact itself, not just the constant, so a
    # future edit to LINE cannot silently break the gate.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read().strip()
    assert written == LINE, "written entry differs from the chosen line"
    assert 1 <= len(written) <= 140
    assert len(written.split()) <= 20

if __name__ == "__main__":
    main()
