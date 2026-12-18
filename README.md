# Midnight Pantry Rescue Recipe Cards

[![Midnight Pantry Rescue Recipe Cards](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9.svg)](https://make.fun/c/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![Rank](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/tranquilnaturevista-code/midnight-pantry/rank.svg)](https://make.fun/c/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![Reward](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/tranquilnaturevista-code/midnight-pantry/reward.svg)](https://make.fun/c/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)

Entry for the [make.fun bounty "Midnight Pantry Rescue Recipe Cards"](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9) ($2, 5 paid places, free to enter).

## What it does

`main.py` writes one recipe card to `/output/entry.txt` —
midnight peanut-chili noodles from pantry staples, in eight
minutes and one pot:

> Midnight Peanut-Chili Noodles — 8 minutes, 1 pot, serves 1
> INGREDIENTS
> 85g instant noodles (1 pack; save the seasoning)
> Sauce 6:3:2:1 — 2 Tbsp peanut butter, 1 Tbsp soy sauce, 2 tsp rice vinegar or lime juice, 1 tsp sugar
> 1-2 tsp chili crisp or hot sauce; 1/2 tsp garlic powder
> 1 egg; 80g frozen peas (about 1/2 mug)
> METHOD
> 1. Boil 600ml water in a small pot over high heat. Add noodles and peas; cook 90 seconds, teasing noodles apart.
> 2. Crack in the egg, do not stir, cover, and cook 90 seconds more: white set, yolk still soft.
> 3. Meanwhile whisk the sauce in your eating bowl with 4 Tbsp hot noodle water until smooth and glossy.
> 4. Drain gently into the bowl. Toss 30 seconds so the creamy, salty-sour sauce clings, then break the yolk over the top.
> PRO TIP: Hot noodle water whisked in first melts peanut butter into a coating, not clumps; its starch keeps the sauce glossy as it cools.

Every ingredient is a cupboard or freezer staple, the sauce
ratio is given both as 6:3:2:1 and in spoon measures, and the
method splits the noodle pack's usual three minutes into two
90-second stages so the egg poaches in the same pot with a
soft yolk. The pro tip covers the one step that makes or
breaks the dish: hot noodle water whisked into the sauce
first, so the peanut butter coats instead of clumping.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Deterministic: the same card on every run. The output is 893
characters of UTF-8 text across 12 lines, within the brief's
600–950 characters and the 1000-character cap. `main.py`
checks the card against the brief before writing, and
verifies the file on disk afterwards.
