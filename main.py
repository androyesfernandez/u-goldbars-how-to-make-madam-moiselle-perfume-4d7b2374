#!/usr/bin/env python3
"""Write the winning Madam Moiselle DIY recipe to /output/entry.txt.

The recipe is an original 'inspired by' recreation from the public notes:
top orange, mandarin, bergamot, orange blossom; heart Turkish rose,
jasmine, ylang ylang, mimosa; base patchouli, white musk, vanilla,
vetiver, tonka, opoponax. It gives ingredients, proportions, maceration
steps and safety notes in exactly 280 characters — the tournament winner
of 14 duel-tested drafts, chosen for the most specific safety note
(a 24-hour patch test) plus the bergamot phototoxicity warning.
"""

import os

RECIPE = (
    "DIY Madam Moiselle: top orange, mandarin, bergamot, orange blossom; "
    "heart Turkish rose, jasmine, ylang ylang, mimosa; base patchouli, "
    "white musk, vanilla, vetiver, tonka, opoponax. Blend 2:3:5 in 30ml "
    "alcohol; macerate 4w, shake daily, filter. "
    "Patch-test 24h; bergamot phototoxic."
)


def main() -> None:
    text = RECIPE.strip()
    assert 1 <= len(text) <= 280, f"recipe is {len(text)} chars"
    assert text.strip(), "recipe must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
