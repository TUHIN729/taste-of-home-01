"""Taste of Home: One Line, One Trick.

Writes the single home recipe line to /output/entry.txt.
The gate allows 1 to 200 characters of UTF-8 text.
"""

import os

# Drafts weighed before settling (mouth-watering first, then humour,
# then a specific, doable trick):
# - Khichuri with ghee and a whole green chilli, lid left on till the
#   steam fogs your glasses: vivid, but the trick reads as two moves.
# - Beef tehari with a boiled egg hidden in the rice: funny, yet the
#   egg is a prize hunt rather than what makes it taste of home.
# - Dal tempered till the garlic pops like rain on a tin roof:
#   lovely sound, thinner on the tongue than a slow-cooked gravy.
# - Chicken curry with the fried potato nobody was supposed to get:
#   a good joke, but the potato steals the dish's own flavour.
# Beef bhuna wins: oil rising over a dark, glossy gravy is the exact
# moment a home kitchen knows it is done, and it is one clear move.
LINE = (
    "Beef bhuna tastes like home when you cook it down till the oil "
    "rises over a dark, glossy gravy and the onions have vanished — "
    "then mop it up with hand-torn roti; forks were for guests."
)


def main() -> None:
    # The gate rejects anything over 200 characters, so fail loudly
    # here rather than ship a line the judge never sees.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line is {len(LINE)} characters, gate allows 1-200")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
