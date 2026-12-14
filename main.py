"""Product Photo Prompt Formula entry.

One swap, three matching listing photos of the product exactly as it
is: hero, detail macro and in-hand scale shot, with identity, light,
background and colour locked identical across all three, plus a
filled example mirroring every shot.
"""

from pathlib import Path

TEMPLATE = (
    "Swap only [PRODUCT, colour/material, key detail] \u2014 make 3 "
    "matching square listing photos of the same product exactly as "
    "it is: same shape, colour, label text and marks, never "
    "redesigned. 1) Hero: centred, fills 85% of a 2000x2000 frame, "
    "three-quarter at product height, detail to camera. 2) Detail: "
    "macro of its texture, fills frame. 3) Scale: held in one hand. "
    "Identical in all 3: seamless pure-white background "
    "(RGB 255,255,255), softbox upper-left, bounce right, soft "
    "contact shadow, 85mm, f/8, ISO 100, sharp throughout, true "
    "sRGB colour, clean catalogue style; no props or invented text."
)
EXAMPLE = (
    "Example: matte cobalt enamel espresso cup, white rim chip to "
    "camera \u2014 hero handle-right, macro of the chipped rim, held "
    "in one hand, same light throughout."
)
ENTRY_TEXT = TEMPLATE + " " + EXAMPLE
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
