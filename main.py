from pathlib import Path


RECIPE = """Tamarind-Peanut Pork Fried Rice
Rice: 3 cups/450 g cold, dry, cooked. Sauce: 1 tbsp tamarind paste, 1 tbsp oyster sauce, 1 tsp light soy, 1/2 tsp dark soy, 1 tbsp fish sauce, 2 tsp brown sugar, 1 tbsp water. Pork: 180 g ground. Veg: 80 g shredded cabbage, 60 g sliced green beans. Egg: 1 beaten. Aromatics: 2 garlic cloves, 1 tsp ginger, 1 shallot, 1 small red chilli. Finish: 2 tbsp roasted peanuts, 2 tbsp cilantro. Oil: 1 tbsp neutral oil.
1. Off heat, coat every rice grain in egg; 1 min.
2. High: heat oil in wok 30 sec; brown pork 4 min; remove.
3. High: fry aromatics 30 sec; stir-fry veg 2 min.
4. High: toss coated rice hard 3 min until golden, rich and separate.
5. High: return pork; add sauce at hot edge, toss 1 min; finish with peanuts, cilantro.
Variations: Chicken (180 g); cashews for peanuts, mint for cilantro.
Tips: 1) Egg coats each dry grain, keeping rice separate, never soggy. 2) Hot, uncrowded wok gives smoky edges. 3) Dry veg; sauce last, toss briefly.
"""

assert 1 <= len(RECIPE) <= 1000

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(RECIPE, encoding="utf-8")
