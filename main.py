#!/usr/bin/env python3
"""One Perfect Dish: Soto Ayam Lamongan.

Writes a single concrete Indonesian recipe to /output/entry.txt.
The recipe is the scored artifact; this program is only its wrapper.
"""

import os

RECIPE = (
    "SOTO AYAM LAMONGAN (serves 4): 1 whole chicken (1.2kg), 2L water, "
    "4 shallots, 3 garlic cloves, 2cm turmeric, 2cm ginger, 1 tsp white "
    "pepper, 3 kaffir lime leaves, 2 stalks lemongrass, bruised. Blend the "
    "shallots, garlic, turmeric, ginger and white pepper into a smooth "
    "paste. Simmer chicken in the water with the bruised lemongrass 40 min "
    "until the meat falls off the bone; lift out, shred, and fry the shreds briefly until "
    "golden at the edges. Strain the broth, stir in the blended spice "
    "paste, simmer 10 min. Serve over rice vermicelli with shredded "
    "chicken, bean sprouts, a halved boiled egg, fried shallots and a "
    "squeeze of lime, with sambal and koya (ground krupuk + fried garlic) "
    "on the side: golden, citrus-bright, deeply savoury broth that smells "
    "of turmeric and lime leaf."
)


def main() -> None:
    if not 1 <= len(RECIPE) <= 1000:
        raise ValueError("recipe must be 1-1000 characters, got %d" % len(RECIPE))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
