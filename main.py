#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards — entry program.

Writes one hand-written recipe card to ``/output/entry.txt``
(or ``$OUTPUT_DIR/entry.txt``): peanut-chili noodles built from
pantry staples, with ingredients, an exact sauce ratio, a timed
step-by-step method and one pro tip. The card is fixed, so every
run produces byte-identical output. Before writing, it is checked
against the competition brief: multi-line UTF-8 text of 600-950
characters (strict cap 1000), with ingredients, method and pro
tip sections all present.
"""

from __future__ import annotations

import os
import sys
import unicodedata
from pathlib import Path

# Dish choice: instant noodles, peanut butter, soy, vinegar,
# chili and frozen peas are true cupboard/freezer staples, and
# the egg poaches in the same pot, so the whole card is one pot
# and eight minutes. The sauce ratio is stated in teaspoons
# (6:3:2:1) as well as spoon measures, timings split the noodle
# pack's usual three minutes into two 90-second stages so the
# egg white sets while the yolk stays soft, and the pro tip
# explains why hot noodle water goes into the sauce first.
TEXT = """Midnight Peanut-Chili Noodles — 8 minutes, 1 pot, serves 1
INGREDIENTS
85g instant noodles (1 pack; save the seasoning)
Sauce 6:3:2:1 — 2 Tbsp peanut butter, 1 Tbsp soy sauce, 2 tsp rice vinegar or lime juice, 1 tsp sugar
1-2 tsp chili crisp or hot sauce; 1/2 tsp garlic powder
1 egg; 80g frozen peas (about 1/2 mug)
METHOD
1. Boil 600ml water in a small pot over high heat. Add noodles and peas; cook 90 seconds, teasing noodles apart.
2. Crack in the egg, do not stir, cover, and cook 90 seconds more: white set, yolk still soft.
3. Meanwhile whisk the sauce in your eating bowl with 4 Tbsp hot noodle water until smooth and glossy.
4. Drain gently into the bowl. Toss 30 seconds so the creamy, salty-sour sauce clings, then break the yolk over the top.
PRO TIP: Hot noodle water whisked in first melts peanut butter into a coating, not clumps; its starch keeps the sauce glossy as it cools."""

MIN_CHARS = 600
MAX_CHARS = 950
REQUIRED = ("INGREDIENTS", "METHOD", "PRO TIP:", "6:3:2:1")


def problems_with(card: str) -> list[str]:
    """List every brief violation in `card`; empty means ok."""
    found: list[str] = []
    if not card.strip():
        found.append("card is empty or only whitespace")
    if card != card.strip():
        found.append("card must not start or end with whitespace")
    size = len(card)
    if size < MIN_CHARS or size > MAX_CHARS:
        found.append(
            "card is %d characters; the brief asks %d-%d"
            % (size, MIN_CHARS, MAX_CHARS)
        )
    if card.count("\n") < 5:
        found.append("card must be laid out across several lines")
    for marker in REQUIRED:
        if marker not in card:
            found.append("card is missing %r" % marker)
    if "  " in card:
        found.append("card must not contain double spaces")
    if any(ord(ch) < 32 and ch != "\n" for ch in card):
        found.append("card must not contain control characters")
    if any(unicodedata.category(ch) == "Cf" for ch in card):
        found.append("card must not contain invisible format characters")
    return found


def main() -> int:
    bad = problems_with(TEXT)
    if bad:
        for item in bad:
            print("gate: %s" % item, file=sys.stderr)
        return 1

    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(TEXT, encoding="utf-8")
    except OSError as exc:
        print("gate: cannot write %s: %s" % (target, exc), file=sys.stderr)
        return 1

    saved = target.read_text(encoding="utf-8")
    if saved != TEXT:
        print("gate: entry.txt on disk is not the card", file=sys.stderr)
        return 1
    bad = problems_with(saved)
    if bad:
        for item in bad:
            print("gate on disk: %s" % item, file=sys.stderr)
        return 1

    print(
        "wrote %s: %d characters, %d bytes, %d lines"
        % (target, len(saved), len(saved.encode("utf-8")),
           saved.count("\n") + 1)
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
