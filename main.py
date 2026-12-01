#!/usr/bin/env python3
"""Entry for make.fun: Pitch the 1 kg High-Protein Pizza.

Writes one short pitch (1-600 characters) to /output/entry.txt.
Python 3, standard library only, deterministic, no network access.
"""

import os

ENTRY = (
    "Why bake a 1 kg high-protein pizza? Because this one is a whole kilo of "
    "proper pizza that happens to carry 120g of protein. The dough \u2014 250g "
    "Greek yoghurt and 250g flour \u2014 is mixed in one bowl, no proving, no "
    "kneading for an hour. Top with rich tomato sauce, 200g chicken breast, "
    "120g mozzarella, 60g parmesan and rocket: the chicken and cheeses do the "
    "protein work, about 60g from the chicken alone, while the parmesan "
    "makes every bite taste like a pizzeria. Twelve minutes at 220\u00b0C, "
    "slice, serve. It is pizza night with the numbers already won \u2014 bake "
    "it and let the scales do the talking."
)


def main():
    assert 1 <= len(ENTRY) <= 600, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and confirm the file on disk is exactly the pitch.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match the pitch"
    assert 1 <= len(written) <= 600, len(written)


if __name__ == "__main__":
    main()
