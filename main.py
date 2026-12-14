#!/usr/bin/env python3
"""Entry for make.fun "The Product Photo Prompt Formula".

The entry text is assembled from named photographic decisions so
each slot of the formula and its filled example can be tuned on
its own. The assembled text (under 120 words) is written to
/output/entry.txt, as the judged-artifact harness requires.
"""

import os
from pathlib import Path

# --- Formula slots: every photographic decision as a fill-in ---
FORMULA_SUBJECT = "Studio product photo of [product]"
FORMULA_BACKDROP = "on [background colour] seamless backdrop"
FORMULA_ANGLE = "[angle: 45-degree hero / flat lay / macro detail]"
FORMULA_KEY_LIGHT = "lit by [key light: softbox left / window daylight]"
FORMULA_FILL = "with [fill: white reflector right]"
FORMULA_LENS = "[lens: 85mm f/8] tack-sharp"
FORMULA_PROP = "[prop: one lifestyle cue]"
FORMULA_FINISH = (
    "gentle contact shadow, true-to-life colour, no text, no hands, "
    "e-commerce catalogue style"
)

FORMULA_LINE = (
    f'Formula: "{FORMULA_SUBJECT} {FORMULA_BACKDROP}, {FORMULA_ANGLE}, '
    f"{FORMULA_KEY_LIGHT} {FORMULA_FILL}, {FORMULA_LENS}, "
    f'{FORMULA_PROP}, {FORMULA_FINISH}."'
)

# --- Filled example: the same decisions locked for one product ---
EXAMPLE_SUBJECT = "Studio product photo of a matte ceramic mug"
EXAMPLE_BACKDROP = "on warm beige seamless backdrop"
EXAMPLE_ANGLE = "45-degree hero angle"
EXAMPLE_LIGHTING = "lit by softbox left with white reflector right"
EXAMPLE_LENS = "85mm f/8 tack-sharp"
EXAMPLE_PROP = "one linen napkin as lifestyle cue"
EXAMPLE_FINISH = (
    "gentle contact shadow, true-to-life colour, no text, no hands, "
    "e-commerce catalogue style"
)

EXAMPLE_LINE = (
    f'Example: "{EXAMPLE_SUBJECT} {EXAMPLE_BACKDROP}, {EXAMPLE_ANGLE}, '
    f"{EXAMPLE_LIGHTING}, {EXAMPLE_LENS}, {EXAMPLE_PROP}, "
    f'{EXAMPLE_FINISH}."'
)

ENTRY_TEXT = f"{FORMULA_LINE}\n{EXAMPLE_LINE}"


def write_entry() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY_TEXT, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    write_entry()
