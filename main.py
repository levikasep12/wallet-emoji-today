#!/usr/bin/env python3
"""Entry program for One Emoji for Your Wallet Today.

The whole entry is a single melting-face emoji: the wallet is
not dead, not mooning, just quietly liquefying in public while
its owner watches. The script checks that the entry is exactly
one emoji character with no letters, digits, or words attached,
then writes it to entry.txt in the output directory. It runs
the same from any working directory and produces identical
bytes on every run.
"""

import os
from pathlib import Path

EMOJI = "\U0001FAE0"  # melting face

MAX_CHARS = 8


def output_dir() -> Path:
    """Grader output directory, honouring MAKEFUN_OUTPUT_DIR."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def check_gate(text: str) -> str:
    cleaned = text.strip()
    if len(cleaned) != 1:
        raise ValueError("the entry must be exactly one emoji")
    if cleaned.isascii():
        raise ValueError("the entry must be an emoji, not ASCII text")
    if any(ch.isalnum() for ch in cleaned):
        raise ValueError("no letters or numbers may ride along")
    if len(cleaned.encode("utf-8")) > MAX_CHARS:
        raise ValueError("the emoji overflows the character gate")
    return cleaned


def main() -> None:
    destination = output_dir() / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes((check_gate(EMOJI) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
