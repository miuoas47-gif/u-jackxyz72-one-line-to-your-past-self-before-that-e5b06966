#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

make.fun bounty: u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966

Writes exactly one line -- the warning you wish you could send back to
yourself moments before that one trade -- to the grader's output folder
($MAKEFUN_OUTPUT_DIR/line.txt) and prints it to stdout. No arguments,
no network, no randomness: the output is identical on every run.
"""

import os
import sys

LINE = (
    "Hey, past me \u2014 that 10x long you're about to open at 2 a.m. "
    "because the chart \u201clooks oversold\u201d isn't a trade, it's a "
    "donation to the market maker: close the app and go to bed."
)


def main():
    # The brief allows exactly one line: refuse to emit anything else.
    if "\n" in LINE or "\r" in LINE or not LINE.strip():
        print("error: the line must be exactly one non-empty line",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "line.txt")
    data = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    # Confirm what we wrote is byte-for-byte the one line we meant.
    with open(path, "rb") as f:
        if f.read() != data:
            print("error: output verification failed", file=sys.stderr)
            return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
