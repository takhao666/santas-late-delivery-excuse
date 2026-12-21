"""Santa's Late Delivery Excuse — one line for make.fun.

The joke is built the way the judge brief asks: Santa himself speaking,
warm and a little frazzled, a short setup, and the turn saved for the
last few words. The delay is a specific piece of sleigh logistics gone
wrong — a reindeer spotting what looks like a snack from cruising
altitude — and the punchline reframes that snack as somebody's nose,
so the excuse is silly rather than mean and nobody is the butt of it
except Santa's own crew.
"""

import os
from pathlib import Path

# One line, well inside the 1-140 character gate. The em dash gives
# Santa a breath before the excuse, and "a snowman's nose" lands last
# so the twist is the final thing the reader hears.
LINE = (
    "Sorry I'm late — Rudolph spotted a carrot from 10,000 feet, "
    "and we lost an hour learning it was a snowman's nose."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
