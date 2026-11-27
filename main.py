#!/usr/bin/env python3
"""Write exactly one emoji to entry.txt: the dream vacation in a single glyph.

The emoji is a lone palm tree: beach, sun and nowhere to be, the whole trip
in one character. A single palm says "tropical escape" faster than any
sentence, and it is the emoji that makes a stranger want to book the flight.
Deterministic: the same output on every run. Stdlib only, no network.
"""

import os
from pathlib import Path

EMOJI = "🌴"

MAX_CHARS = 8


def main() -> None:
    if not 1 <= len(EMOJI) <= MAX_CHARS:
        raise ValueError(f"emoji must be 1-{MAX_CHARS} characters, got {len(EMOJI)}")
    if len(EMOJI) != 1:
        raise ValueError("entry must be exactly one emoji")
    if not EMOJI.strip():
        raise ValueError("emoji must not be only whitespace")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out_path = Path(output_dir) / "entry.txt"
    else:
        out_path = Path(__file__).resolve().parent / "out" / "entry.txt"

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(EMOJI, encoding="utf-8")
    # Read back and verify the written file round-trips exactly.
    if out_path.read_text(encoding="utf-8") != EMOJI:
        raise ValueError(f"entry.txt round-trip check failed for {out_path}")
    print(f"Wrote {len(EMOJI)} characters to {out_path}")


if __name__ == "__main__":
    main()
