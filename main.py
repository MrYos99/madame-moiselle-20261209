#!/usr/bin/env python3
"""Write the competition entry to /output/entry.txt.

How to Make Madam Moiselle Perfume (make.fun).
The entry is one short DIY recipe, at most 280 characters.
"""

import os

# Design: one short recipe covering all 14 public notes, layered
# top / heart / base, with drop-count proportions (the bare numbers
# are drops, the perfumery convention for a blend formula), a
# 30ml alcohol carrier, a 4-week maceration, and two safety notes
# (patch-test, always dilute). 278 characters, inside the 1-280 gate.
ENTRY = (
    "Top: bergamot 8, orange 6, mandarin 4, orange blossom 3; heart: "
    "Turkish rose 5, jasmine 4, ylang-ylang 3, mimosa 2; base: patchouli "
    "4, vanilla 3, white musk 2, vetiver 2, tonka 1, opoponax 1. Mix in "
    "30ml alcohol; macerate 4 weeks, shake daily, strain. Patch-test; "
    "dilute always."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 280
    # characters, not only white space. Fail loudly instead of
    # writing an entry the scorer would refuse.
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
