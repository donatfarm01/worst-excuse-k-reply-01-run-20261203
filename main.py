#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one funny one-line excuse to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set). Deterministic: the same bytes
every run. No network, no reads outside this repository.
"""

import os
import sys

ENTRY = (
    "Sorry \u2014 my phone autocorrected 'I hear you, that sounds really "
    "hard, I'm here for you' to 'k'; it panics whenever it senses "
    "emotional labor."
)


def main() -> int:
    # Gate self-check: the sealed scorer only judges entries of 1-280
    # characters that are not only whitespace. Fail loudly here rather
    # than shipping an entry the gate would refuse.
    if not 1 <= len(ENTRY) <= 280 or not ENTRY.strip():
        print(f"entry invalid: {len(ENTRY)} characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Round-trip check: what landed on disk must be byte-identical to
    # the entry, so a partial write can never silently pass as valid.
    with open(path, "rb") as f:
        if f.read() != ENTRY.encode("utf-8"):
            print("entry.txt round-trip mismatch", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
