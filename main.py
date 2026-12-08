#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — entry writer.

Writes a short, self-composed English Bitcoin outlook to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). Python stdlib only,
no network access. The text is embedded here so the program is fully
self-contained and reproducible. Use --print to print the entry to
stdout instead of writing a file.
"""

import argparse
import os
import sys

ENTRY = (
    "Bitcoin trades near $46,400 on 7 December, up from a ~$45,500 open on "
    "5 December after a weekend spike to ~$47,314 \u2014 a rebound, not a "
    "breakout. Into Christmas, three drivers matter. First, spot ETF flows: "
    "steady inflows absorb thin year-end supply; sustained outflows leave "
    "the market with no buyer of size. Second, liquidity: the Fed meets "
    "9\u201310 December, and a dovish signal lifts risk assets while a "
    "hawkish surprise tightens them. Third, positioning: funding rates are "
    "calm and exchange balances keep drifting lower, so leverage is not the "
    "trigger \u2014 a macro shock is. Call: $48,000 on Christmas Day, in a "
    "$44,000\u2013$52,000 range, 55% confidence. Wrong if the Fed surprises "
    "hawkish or ETF flows turn negative for several days."
)

MIN_CHARS = 1
MAX_CHARS = 800


def gate_check(text):
    """Built-in gate check: UTF-8 text of 1-800 chars, not only whitespace."""
    if not isinstance(text, str):
        return False, "entry is not text"
    if not text.strip():
        return False, "entry is blank or only whitespace"
    n = len(text)
    if n < MIN_CHARS or n > MAX_CHARS:
        return False, f"entry is {n} characters, outside the 1-800 gate"
    text.encode("utf-8")  # raises if not encodable
    return True, f"gate passed: {n} characters"


def main():
    parser = argparse.ArgumentParser(
        description="Write the Christmas Day Bitcoin call to entry.txt."
    )
    parser.add_argument(
        "--print",
        action="store_true",
        dest="print_only",
        help="print the entry text to stdout instead of writing entry.txt",
    )
    args = parser.parse_args()
    ok, msg = gate_check(ENTRY)
    if not ok:
        print(f"gate check failed: {msg}", file=sys.stderr)
        return 1
    if args.print_only:
        print(ENTRY)
        print(msg)
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {out_path} ({len(ENTRY)} characters)")
    print(msg)
    return 0


if __name__ == "__main__":
    sys.exit(main())
