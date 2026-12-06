#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Prints exactly one line -- the warning I wish I could send to my past
self moments before that one trade -- and writes the same line to
line.txt inside the grader's output directory (MAKEFUN_OUTPUT_DIR).
Deterministic: no input, no randomness, no network, no clock.
"""

import os
import sys

LINE = (
    "Past me: that '100x guaranteed' coin with the rocket emoji is about "
    "to rug and send your rent money to the moon without you -- close "
    "the tab."
)


def main() -> int:
    line = LINE.strip()
    if not line or "\n" in line:
        raise ValueError("entry must be exactly one non-empty line")
    sys.stdout.write(line + "\n")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "line.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
        f.flush()
        os.fsync(f.fileno())
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
