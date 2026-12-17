"""Midnight pantry rescue recipe card for make.fun bounty
u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9.

The judge (a home-cooking editor) reads only /output/entry.txt: a multi-line
card, 1-1000 characters (brief asks 600-950), compared head to head on
(1) a real midnight pantry dish, (2) ingredients, exact ratios, step-by-step
method and a non-obvious pro tip, (3) one-pass clarity on heat and timing,
(4) flavour and usefulness, (5) economy.

Dishes considered (angle):
  egg fried rice        - rescues leftover rice, 12 min, one pan   <- chosen
  garlic-chilli noodles - instant noodles upgraded
  pantry cacio e pepe   - needs hard cheese, not always on hand
  chickpea skillet      - tin of chickpeas, tomato, spice
  savoury French toast  - stale bread rescue
  peanut sesame noodles - peanut butter sauce
  tuna melt quesadilla  - needs tortillas
  mug omelette          - microwave, thin on flavour
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

CAP = 1000
TARGET = (600, 950)

TITLE = "MIDNIGHT EGG FRIED RICE | 1 bowl | 12 min | 1 frying pan"

INGREDIENTS = [
    "250 g cold cooked rice (1 heaped mug)",
    "2 eggs, beaten with 1/4 tsp salt",
    "1 tbsp (15 ml) neutral oil",
    "2 garlic cloves, sliced",
    "80 g frozen peas, straight from the freezer",
    "1 tbsp (15 ml) soy sauce + 1 tsp sugar, stirred",
    "1 spring onion, white and green sliced apart",
]

METHOD = [
    "Crumble rice with wet fingers so no clumps remain.",
    "Heat oil in the pan on high for 1 min, until it shimmers.",
    "Add garlic and onion whites; stir 30 s.",
    "Pour in eggs; stir 20 s until half set.",
    "Add rice; press flat, leave 1 min to crisp, toss. 3 rounds = 3 min.",
    "Add peas; stir 2 min until steaming.",
    "Pour soy mix round the pan edge; toss 30 s. Top with onion greens.",
]

PRO_TIP = ("Pour the soy onto the hot pan edge, not the rice: it sizzles and "
           "caramelises, giving takeaway wok flavour with no wok.")
SAFETY = ("Only use rice chilled within 1 h of cooking and eaten within 24 h; "
          "serve steaming hot.")


def build() -> str:
    lines = [TITLE, "", "INGREDIENTS"]
    lines += [f"- {item}" for item in INGREDIENTS]
    lines += ["", "METHOD"]
    lines += [f"{n}. {step}" for n, step in enumerate(METHOD, 1)]
    lines += ["", f"PRO TIP: {PRO_TIP}", f"SAFETY: {SAFETY}"]
    return "\n".join(lines)


def main() -> None:
    card = build()
    if not 1 <= len(card) <= CAP:
        raise SystemExit(f"card is {len(card)} chars, over the {CAP} cap")
    out = os.environ.get("ENTRY_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(card)
    print(card)
    print(f"[{len(card)} chars; target {TARGET[0]}-{TARGET[1]}]", file=sys.stderr)


if __name__ == "__main__":
    main()
