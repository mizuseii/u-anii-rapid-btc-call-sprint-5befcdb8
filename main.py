"""Rapid BTC Call Sprint — make.fun bounty entry.

Writes the fixed entry text to /output/entry.txt.

Forecast: BTC reclaims $48,500 by Monday's close. The call is grounded in
the 4–5 Dec 2026 price action: BTC crashed from ~$53,600 to a $42,000 wick,
flushing ~$2B of longs, while spot already holds $45,000; a daily close
below $42,000 kills the call.

Gate: the entry text is 1–160 characters, written with no trailing newline.
"""

from pathlib import Path

# Fixed entry text — grounded in the 4–5 Dec 2026 price action; do not alter.
ENTRY = "BTC reclaims $48,500 by Monday's close: the $42,000 wick flushed $2B of longs and spot already holds $45,000; a daily close below $42,000 kills the call."


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
