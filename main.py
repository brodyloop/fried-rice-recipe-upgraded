"""Entry for make.fun bounty u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e.

Writes one complete fried rice recipe to /output/entry.txt.
The gate requires UTF-8 text of 1 to 1000 characters, not only whitespace.
"""

import os

ENTRY = (
    "DAY-OLD RICE, 3 cups, cold. "
    "SAUCE: 2 tbsp gochujang, 1 tbsp soy, 1 tsp fish sauce, 1 tsp sugar, "
    "1 tsp sesame oil. "
    "PROTEIN: 150g chicken thigh, diced. "
    "VEG: 1 cup peas and carrots. "
    "EGG: 2 beaten. "
    "AROMATICS: 3 garlic cloves, 2 spring onions, 1 tbsp ginger. "
    "Heat wok on high till smoking, 2 tbsp oil. "
    "Fry chicken 3 min, set aside. "
    "Melt 1 tbsp butter till nutty, fry garlic and ginger 30 sec. "
    "Add rice, press flat, leave 2 min for char. "
    "Pour sauce round the edges, toss 2 min. "
    "Push rice aside, scramble eggs 1 min, fold in. "
    "Add veg, chicken, spring onions, toss 1 min. "
    "VARIATIONS: shrimp instead of chicken; stir in kimchi for extra heat. "
    "TIPS: cold rice only; never crowd the wok; "
    "a squeeze of lime at the end keeps grains separate and smoky, never soggy."
)


def main():
    text = ENTRY
    if not (1 <= len(text) <= 1000):
        raise SystemExit(f"entry length {len(text)} outside 1-1000 chars")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    # All five required parts must be present: exact amounts for sauce,
    # protein, veg, egg and aromatics; timed steps with heat; two
    # variations; three tips for separate, smoky, never-soggy grains.
    required = ("SAUCE:", "PROTEIN:", "VEG:", "EGG:", "AROMATICS:",
                "VARIATIONS:", "TIPS:")
    missing = [part for part in required if part not in text]
    if missing:
        raise SystemExit(f"missing required parts: {missing}")
    if "smoky" not in text or "never soggy" not in text:
        raise SystemExit("tips must cover smoky and never-soggy grains")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and verify the written bytes are exactly the entry text.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        raise SystemExit("written bytes differ from entry text")
    print(f"wrote /output/entry.txt ({len(text)} chars, verified)")


if __name__ == "__main__":
    main()
