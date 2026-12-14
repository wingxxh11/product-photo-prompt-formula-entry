"""Product Photo Prompt Formula entry.

One swap, three matching listing photos: hero, detail macro and
in-hand scale shot, with light, background and the product itself
locked identical across all three, plus a filled example.
"""

from pathlib import Path

TEMPLATE = (
    "Swap only [PRODUCT] \u2014 make 3 matching square listing photos of "
    "the same unchanged product: 1) Hero: [PRODUCT, colour/material, "
    "key detail to camera], centred, fills 85% of frame, three-quarter "
    "view at product height. 2) Detail: macro of its key texture or "
    "finish, fills frame. 3) Scale: held in one hand. Identical in "
    "all 3: seamless pure-white background, large softbox upper-left, "
    "white bounce right, soft shadow beneath, 85mm, f/8, sharp "
    "throughout, true colour; no props, invented text or extra parts."
)
EXAMPLE = (
    "Example: matte sage ceramic mug \u2014 hero handle-right, macro of "
    "the glazed rim, held in one hand, same light and white sweep in "
    "every shot."
)
ENTRY_TEXT = TEMPLATE + " " + EXAMPLE
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
