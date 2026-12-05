#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "One Emoji for the Market Today": Chosen over a rollercoaster (legible but the generic any-volatile-day pick) and a chart-down glyph (literal, no joke): on 2026-12-05 Bitcoin flash-crashed to $40,833 with about $3.79B liquidated and fell roughly a quarter in a week while gold rose, so the ambulance is the legible, crash-day-specific read - the market does not need analysis, it needs an ambulance.
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path

TEXT_BODY = '🚑'
TEXT = TEXT_BODY + "\n"
MAX_CHARS = 280
LINES = 1


def validate(text: str) -> None:
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    if len(body.split("\n")) != LINES:
        raise ValueError("entry line count out of range")

    if len(body) != 1:
        raise ValueError("entry must be exactly one emoji")


def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
