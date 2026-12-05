from pathlib import Path

# Soft curds, low heat, and a glossy finish keep this omelette tender.

TEXT = """Golden Miso-Butter Omelette (1 serving, 8-inch/20cm nonstick pan)
Base: 3 large eggs, 1 tbsp milk, 1/2 tsp white miso, 1/4 tsp salt, 1/8 tsp pepper, 1 tsp butter, 1 tsp oil, 30g grated Gruyere/cheddar, 1 tbsp chives.
1. Whisk eggs, milk, miso, salt, pepper 30 sec until uniform; rest 2 min.
2. Heat pan medium-low 1 min; add oil+butter. When foaming, not brown (30 sec), pour eggs.
3. Stir slowly in small circles 45-60 sec, shaking pan, until soft curds form; top glossy/wet.
4. Add cheese; cook low 20 sec undisturbed. Fold in thirds onto warm plate, rest 30 sec; center jiggles slightly. Top chives.
Variation A: saute 60g sliced mushrooms in 1 tsp butter, medium, 3 min; add 1/4 tsp thyme; swap for cheese/chives.
Variation B: at step 4 add 40g halved cherry tomatoes + 25g goat cheese; finish 1 tsp basil.
Tips: 1) Eggs 10 min at room temp puff more. 2) Low heat + gentle stirring = tender, never rubbery. 3) Remove while glossy; carryover sets it golden, not browned.
"""


def main():
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(TEXT, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
