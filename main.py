"""Typing dots, then nothing: the salt grandma never sent.

Second entry, deliberately far from the first one's night-shift bus.
Six angles were drafted and weighed by hand after the ranking service
returned an expired-key error: a father's discharge papers and a
warning not to tell Mum while Mum sat beside him; a spare key held
outside a door that could speak for its owner; a sister's two pink
lines followed by a crying, laughing phone call; a boss typing while
a resignation waited unsent; a son deleting "don't wave" by the school
gate and then waving first; and this one, a grandmother whose soup
boiled over mid-message.

The grandmother won because the detail does three jobs at once. The
boiling soup explains why the dots vanished without melodrama: real
kitchens interrupt real messages. The unsent recipe turns a vanished
text into a small permanent loss rather than a moment of suspense,
and the salt gives that loss a taste, something the narrator still
encounters every time the soup gets made. Nothing here needs a
speechless narrator or a read receipt; the landing is a hand hovering
over a pot, guessing.

Craft notes: one sentence, a semicolon hinge, the dots first, the
personal detail in the middle, and a quiet present-tense consequence
to close. The line stays well under the 140-character cap so the
pause after the semicolon can breathe. Standard library only; the
entry is written to entry.txt inside MAKEFUN_OUTPUT_DIR when that
variable is set, and echoed to stdout either way so a human running
this file sees exactly what the grader will read.
"""

import os
from pathlib import Path

ENTRY = (
    "Grandma's dots appeared while her soup boiled over; she never sent "
    "the recipe, so I still guess the salt she meant to warn me about."
)


def main() -> None:
    """Write the one-liner where the grader expects it, then print it."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
