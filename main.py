#!/usr/bin/env python3
"""One-glyph market verdict for make.fun's emoji sprint.

Why an ambulance? The rival glyphs lost for clear reasons: a
rollercoaster says "volatile day" and nothing more, and a falling-chart
glyph merely restates the obvious. On 5 December 2026 Bitcoin
flash-crashed to $40,833, roughly $3.79B was liquidated, prices slid
about a quarter within a week, and gold climbed -- a day like that does
not call for commentary, it calls for emergency services.

The program prints exactly one emoji. It reads no clock, opens no
sockets, and rolls no dice, so every run produces the same bytes.
"""

import os
from pathlib import Path

# The whole entry: a single ambulance glyph.
GLYPH = "🚑"


def sanity_check(symbol):
    """Enforce the gate: precisely one emoji, sitting on one line."""
    if len(symbol) != 1:
        raise ValueError("the entry must be a single emoji")
    if "\n" in symbol:
        raise ValueError("the entry must fit on one line")


def output_folder():
    """Locate (creating if needed) the directory for entry.txt."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def emit():
    # Check the glyph before writing anything to disk.
    sanity_check(GLYPH)
    data = (GLYPH + "\n").encode("utf-8")
    (output_folder() / "entry.txt").write_bytes(data)


if __name__ == "__main__":
    emit()
