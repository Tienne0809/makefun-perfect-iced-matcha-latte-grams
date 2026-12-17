#!/usr/bin/env python3
"""Perfect iced matcha latte, every amount in grams."""

import os

ENTRY = """PERFECT ICED MATCHA LATTE — all grams
Serves 1 (~350g).

NEED: ceremonial matcha 4g; filtered water 60g at 75°C; whole milk 180g at 4°C; sugar 12g; fine sea salt 0.3g; vanilla extract 1g; ice 110g.

TRICK — Bloom, don't drown: >80°C extracts bitterness; 75°C + measured salt = vivid umami, never grassy.

1. Sift matcha 4g into a wide bowl; add sugar 12g, salt 0.3g.
2. Add water 60g (75°C). Whisk 20s in fast W strokes, never circles, to glossy foam, no lumps. Rest 10s.
3. Stir in vanilla 1g; pour milk 180g slowly, whisk 5s.
4. Pour over ice 110g; wait 30s, stir once, drink within 10 min.

TASTE: silky cream, bright umami, clean finish; no powder/bite.

VARIATIONS
Oat-vanilla: oat milk 180g, sugar 8g, vanilla 2g.
Strawberry: muddle strawberries 40g + sugar 4g under ice; rest same.

FIXES
Bitter: water too hot — remake at 70°C, sugar 14g.
Dull/grey: stale/unsifted — fresh matcha, sift, +salt 0.2g.
Thin: excess milk/melt — milk 160g, ice 130g, drink sooner.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
