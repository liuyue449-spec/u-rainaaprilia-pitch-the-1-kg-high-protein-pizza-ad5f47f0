"""Pitch the 1 kg High-Protein Pizza.

Writes one short pitch for the 1 kg high-protein pizza recipe to
entry.txt inside the output directory. The pitch stays on the 1 kg
high-protein pizza throughout, names the ingredients and amounts that
carry a whole kilo to about 170 g of protein, sells the eating, and
stays practical for an ordinary cook with a home oven and supermarket
ingredients.

The output directory comes from MAKEFUN_OUTPUT_DIR (default /output),
so the same program runs unchanged in the grading sandbox and in a
local check with an isolated directory.

Gate: entry.txt must be UTF-8 text of 1 to 600 characters, not only
white space.
"""

import os

PITCH = (
    "One kilo of pizza, about 170 g of protein, zero diet food. "
    "The crust does the work: 250 g chicken mince, one egg and 40 g "
    "parmesan, pressed flat, baked golden \u2014 holds like dough, tastes "
    "like roast chicken, not cardboard. Then 180 g passata with garlic "
    "and oregano, 150 g mozzarella that stretches, 150 g sliced grilled "
    "chicken, 100 g mushrooms, peppers and red onion, 30 g parmesan and "
    "50 g cottage cheese. Twenty minutes in a 220\u00b0C home oven, all "
    "supermarket ingredients, no special kit. Feeds two hungry people, "
    "or one very happy one: a Friday-night takeaway that happens to be "
    "mostly protein."
)


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    text = PITCH.strip()
    if not text:
        raise SystemExit("pitch is empty")
    if len(text) > 600:
        raise SystemExit(f"pitch is {len(text)} characters, over the 600 limit")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} characters)")


if __name__ == "__main__":
    main()
