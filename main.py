"""Product Photo Prompt Formula entry.

One locked-default template (swap only the bracket) plus one filled
example that mirrors it slot for slot.
"""

from pathlib import Path

TEMPLATE = (
    "Template, swap only the bracket: 'Square studio e-commerce photo "
    "of [PRODUCT, colour/material, key detail facing camera], centred, "
    "filling 80% of frame, three-quarter view at product height; "
    "Lighting: large softbox upper-left, white bounce right, soft "
    "shadow beneath; Background: seamless pure-white sweep, no props, "
    "hands or text; Lens: 85mm, f/8, sharp throughout, true colour; "
    "Style: clean catalogue, crisp edges.'"
)
EXAMPLE = (
    "Example: 'Square studio e-commerce photo of a matte sage ceramic "
    "mug, handle right, centred, filling 80% of frame, three-quarter "
    "view at mug height; Lighting: large softbox upper-left, white "
    "bounce right, soft shadow beneath; Background: seamless pure-white "
    "sweep; Lens: 85mm, f/8, sharp throughout, true colour; "
    "Style: clean catalogue, crisp edges.'"
)
ENTRY_TEXT = TEMPLATE + "\n" + EXAMPLE
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
