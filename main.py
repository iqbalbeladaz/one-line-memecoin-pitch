#!/usr/bin/env python3
"""One-Line Memecoin Pitch: $NAP, the Proof-of-Nap memecoin.

Writes one funny sentence (1-160 characters) pitching an invented
memecoin to /output/entry.txt (or $MAKEFUN_OUTPUT when set for
local runs).
"""

import os
import sys

ENTRY = (
    "$NAP is the first Proof-of-Nap memecoin: holders earn yield "
    "for a full eight hours of sleep, and the chart only pumps "
    "while nobody is awake to sell it."
)


def main() -> int:
    text = ENTRY
    # Gate: UTF-8 text of 1 to 160 characters, not only white space.
    if not (1 <= len(text) <= 160):
        print(f"entry is {len(text)} characters, must be 1-160", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
