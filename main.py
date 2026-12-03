"""One Pan, One Perfect Omelette — entry program.

Writes the complete omelette recipe as plain text to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set). It never reads or writes
any file in the working directory: the grader sandbox runs with a
read-only cwd that is not this repo. The recipe is 967 characters including
its trailing newline, inside the sealed gate of 1 to 1000 characters.
"""

import os

RECIPE = """GOLDEN MISO-BUTTER SHIITAKE OMELETTE
Eggs: 3 large, room temperature. Filling: 50 g sliced shiitake, 25 g grated Gruyere, 1 tbsp sliced spring onion. Extras: 1 tbsp butter, 1 tsp white miso, 1 tbsp cold water, 1/8 tsp salt, pinch of white pepper.
1. Whisk miso into the eggs with water, salt and pepper, 30 sec until smooth and frothy.
2. Melt butter in a 20 cm nonstick pan over medium-low heat, 1 min, until it foams and smells nutty.
3. Cook shiitake in the butter 2 min until golden; set aside.
4. Pour in eggs; stir gently with a spatula for 20 sec, then leave 1 min until just set on top.
5. Scatter shiitake, Gruyere and spring onion over half; fold; rest 30 sec off heat. Slide out glossy and pale gold.
Variations: kimchi + sharp cheddar, squeezed dry first; smoked salmon + cream cheese with dill.
Tips: room-temperature eggs set evenly and stay tender; pull the pan off the heat while the top still shines wet; miso seasons and browns, so skip extra salt.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE, end="")


if __name__ == "__main__":
    main()
