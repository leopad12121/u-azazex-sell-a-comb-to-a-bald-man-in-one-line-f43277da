"""Sell a Comb to a Bald Man in One Line — the entry program.

A market-stall pitch, spoken dead straight by the seller himself: he has
moved 847,203 umbrellas to goldfish at $2.99 apiece, and not one buyer has
ever asked for its money back, because every one of them came back dry.
The absurdity is the mismatch (umbrellas for creatures that live in water),
the conviction is the price and the no-refund record, and the laugh lands
on the last two words.

Deterministic: the same one line on every run. Python 3.13 stdlib only,
no network, no input files.
"""

import os
from pathlib import Path

PITCH = (
    "I have sold 847,203 umbrellas to goldfish at $2.99 each, and not one "
    "has asked for a refund \u2014 they all came back bone dry."
)


def write_entry() -> Path:
    """Write the pitch to $MAKEFUN_OUTPUT_DIR/entry.txt, gated 1-199 chars."""
    text = PITCH.strip()
    if not 1 <= len(text) <= 199:
        raise ValueError(f"pitch is {len(text)} chars, must be 1-199")
    if "\n" in text or "\r" in text:
        raise ValueError("pitch must be a single line")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text, encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry()
