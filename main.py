"""One Pack, One Seriously Upgraded Bowl.

Writes a miso-butter instant noodle recipe for a single pack to
/output/entry.txt. No network, no secrets, no input files.
"""

import os

ENTRY = """MISO-BUTTER NOODLES
1 pack instant noodles + seasoning; 550 ml water; 1 tbsp miso; 1 tsp soy; 80 g tofu; 60 g corn; 30 g spinach; 2 spring onions; 1 egg; 15 g butter; 2 garlic cloves; 1 tsp chilli crisp; 1 tsp sesame; 1 lime wedge.
1. Boil the water; add the egg, cook 6.5 minutes, lift out to cool; keep boiling.
2. Melt butter over medium heat; fry garlic, spring onions, cubed tofu and corn 3 minutes.
3. Cook the noodles in that same water 3 minutes; drain all but 4 tbsp broth.
4. Off the heat, stir in the seasoning, miso and soy, then the tofu and corn.
5. Stir in the spinach for 30 seconds.
6. Top with the halved egg, sesame, chilli crisp and lime.
Salty miso, rich butter, sharp lime, chilli heat, yet the noodles still taste of themselves.
VARIATIONS: Satay - miso becomes peanut butter, add sriracha. Carbonara - no broth; toss hot noodles with this egg's yolk, parmesan, pepper.
TIPS: 1. Never boil the miso. 2. Crisp the tofu; soggy tofu sinks. 3. Eat at once; noodles go soggy fast.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
