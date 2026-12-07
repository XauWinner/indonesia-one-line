#!/usr/bin/env python3
"""Indonesia in One Line — entry program.

Writes the winning line to /output/entry.txt, enforcing the sealed gate
(1-280 characters by code points, UTF-8, not only whitespace, single line,
no trailing newline) BEFORE any write. Exits 1 on violation.
"""

import os
import sys

ENTRY = "At 3 a.m. on Mount Bromo, the sun rises twice — once over the sea of clouds, once in your chest. Indonesia, book the flight."

# Sourced facts behind the line (Nightshift lesson: no invented numbers):
# - "3 a.m.": Bromo sunrise jeeps depart Cemoro Lawang at 03:00-03:30 for a
#   ~05:30 sunrise (The Indonesia Guide; roammate Bromo guide 2026).
# - "sea of clouds": the Tengger caldera's cloud sea catching first light is
#   the canonical Bromo sunrise sight (The Indonesia Guide).
# - "the sun rises twice": figurative, self-evident from the second clause
#   ("once in your chest") — an emotional beat, not a factual claim.

MAX_CHARS = 280


def main() -> int:
    text = ENTRY
    if not 1 <= len(text) <= MAX_CHARS:
        print(f"gate: entry is {len(text)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("gate: entry must be a single line", file=sys.stderr)
        return 1
    text.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
