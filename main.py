#!/usr/bin/env python3
"""One Perfect Dish: Soto Ayam Lamongan.

Writes a single concrete Indonesian recipe to /output/entry.txt.
Gate: UTF-8 text of 1 to 1000 characters.
"""

import os

RECIPE = """SOTO AYAM LAMONGAN - golden chicken soup from East Java

Serves 4, about 1 hour. Turmeric-bright broth, silky shredded chicken, and koya - pounded prawn crackers and garlic - melting into every spoonful.

BROTH: Simmer 1 whole chicken (1.2 kg) in 2 L water over medium heat with 3 bruised lemongrass stalks, 4 kaffir lime leaves and 2 cm galangal, 25 minutes, until cooked through. Lift out the chicken and shred the meat.
SPICE PASTE: Blend 6 shallots, 4 garlic cloves, 3 candlenuts, 3 cm fresh turmeric, 1 tsp coriander and 1/2 tsp white pepper. Fry in 2 tbsp oil until fragrant, 3 minutes, then stir into the broth. Season with 1 tbsp fish sauce and salt to taste.
TO SERVE: Divide 200 g soaked rice vermicelli, 100 g bean sprouts and the chicken among bowls. Ladle over the hot broth. Top with 2 sliced boiled eggs, spring onion, fried shallots and a spoonful of koya. Squeeze lime over it and add sambal to taste."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = RECIPE.strip() + "\n"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
