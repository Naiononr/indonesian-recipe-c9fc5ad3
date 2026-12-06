#!/usr/bin/env python3
"""Soto Ayam Lamongan — make.fun entry.

Writes one concrete Indonesian recipe — Soto Ayam Lamongan, the golden
turmeric chicken soup from Lamongan, East Java — to /output/entry.txt.
Deterministic, offline, no secrets, no network: the whole entry is this
file plus the recipe it carries.
"""

import os

RECIPE = """Soto Ayam Lamongan — serves 4.

Ingredients: 500 g chicken, 1.5 L water, 3 shallots, 4 garlic cloves, 2 cm turmeric, 1 cm ginger, 1 stalk serai (lemongrass), 2 daun jeruk (kaffir lime leaves), 2 candlenuts, 1 tsp coriander, 100 g bean sprouts, 2 hard-boiled eggs, 100 g rice vermicelli, koya (pounded prawn crackers), fried shallots, lime, sambal.

Pound shallots, garlic, turmeric, ginger, candlenuts and coriander to a bumbu. Fry it in 2 tbsp oil over medium heat for 2 minutes until fragrant and golden. Add water, chicken, serai and daun jeruk; simmer 25 minutes until the chicken is tender. Lift out the chicken, shred it, and fry the shreds in hot oil over high heat for 2 minutes until crisp-edged. Season the broth with salt.

Put vermicelli in a bowl, ladle over the hot golden broth, and top with shredded chicken, sprouts, egg, koya and shallots, with lime and sambal.

Fragrant, golden, sour-bright — the koya melts into the broth and every spoonful tastes of a Lamongan morning market."""


def main() -> None:
    # Self-check the same gate the sealed scorer applies: UTF-8 text of
    # 1 to 1000 characters, not only white space. The gate reads the file,
    # so the written file (recipe plus its trailing newline) must fit too.
    assert 1 <= len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} chars"
    assert RECIPE.strip(), "recipe must not be blank"
    assert RECIPE.encode("utf-8"), "recipe must be valid UTF-8"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    # Round-trip read-back: what the scorer will see must be exactly the
    # recipe, valid UTF-8, non-blank, and within the 1-1000 char gate.
    with open(out, encoding="utf-8") as f:
        written = f.read()
    assert written == RECIPE + "\n", "written file differs from recipe"
    assert 1 <= len(written) <= 1000, f"written file is {len(written)} chars"
    assert written.strip(), "written file must not be blank"
    print(RECIPE)
    print(f"({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
