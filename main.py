#!/usr/bin/env python3
"""Write the midnight toast recipe to the output directory."""

import os
import sys

# Why this recipe: the twist is frying the bread in the butter instead of
# buttering it afterwards. Browning the butter in the pan gives a nutty,
# almost toffee-like base note for free, and the honey melting into the hot
# crumb plus a salty finish turns four plain pantry staples into something
# that reads as a treat rather than a snack. No toaster, no oven, one pan,
# five minutes, and every step a first-time cook can follow by sight and
# smell alone.
RECIPE = """Midnight Brown-Butter Honey Toast

Melt a knob of butter in a pan until it foams and smells nutty, then fry one thick slice of white bread in it until deep gold and shatteringly crisp at the edges. Slide it onto a plate, drizzle a generous spoonful of honey over the top so it melts into the hot crumb, dust with a pinch of cinnamon, and finish with a pinch of flaky salt. Sweet, salty, warmly spiced - gone in four bites.
"""


def main():
    text = RECIPE.strip() + "\n"
    if not 1 <= len(text) <= 600:
        print(f"entry is {len(text)} characters, must be 1-600", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
