#!/usr/bin/env python3
"""Sunrise in a 10 ml Bottle: one DIY perfume recipe, written to disk.

The recipe is assembled from named sections (title, kit, twist, steps,
finish) so each part can be checked on its own. Standard library only,
for the stock python:3.13-slim grader image; the output folder itself
is never deleted, only the entry file inside it is written.
"""

import os

TITLE = "Sunrise in a 10 ml Bottle (inspired by Coco Mademoiselle)"

KIT = (
    "You need: a 10 ml glass spray bottle, a dropper, 8 ml perfumer's "
    "alcohol (or high-proof vodka), and essential/fragrance oils."
)

TWIST = "My twist: build it backwards, base first, so the sparkle sits on top."

# Drops per layer, in the order they go into the bottle: the warm base
# anchors first, the rosy heart follows, the citrus top goes in last.
LAYERS = [
    ("Base", [("patchouli", 4), ("vetiver", 2), ("vanilla", 6),
              ("white musk", 8)]),
    ("Heart", [("May rose", 8), ("jasmine", 6), ("lychee", 4)]),
    ("Top", [("Sicilian orange", 10), ("bergamot (FCF if you can)", 8)]),
]

FINISH = [
    "Add the alcohol, cap, and shake 20 seconds. Rest 48 hours in a "
    "dark cupboard, shaking once a day. Top up with alcohol if needed.",
    "Mist a paper strip first; for more glow add 2 drops orange, for "
    "more depth 1 drop patchouli. Patch-test skin, keep away from "
    "flame, and avoid sun on sprayed skin. Bright citrus, a rosy "
    "lychee heart, warm musky base.",
]


def layer_line(number, name, drops):
    parts = ", ".join(f"{count} {note}" if i else f"{count} drops {note}"
                      for i, (note, count) in enumerate(drops))
    return f"{number}. {name}: {parts}."


def build_entry():
    lines = [TITLE, "", KIT, "", TWIST]
    lines += [layer_line(i + 1, name, drops)
              for i, (name, drops) in enumerate(LAYERS)]
    lines += [f"{len(LAYERS) + i + 1}. {step}"
              for i, step in enumerate(FINISH)]
    return "\n".join(lines) + "\n"


def validate(text):
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry is {len(text)} characters, gate is 1-800")
    if not text.strip():
        raise ValueError("entry is only white space")
    return text


def write_entry(text, folder="/output"):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    return path


def main():
    write_entry(validate(build_entry()))


if __name__ == "__main__":
    main()
