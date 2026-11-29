# Recipe Engine (Person 3)

Files: `data/recipes.json`, `fridgemind/recipe_engine.py`,
`tests/test_recipe_engine.py`, `fridgemind/benchmark.py`, `tests/test_benchmark.py`,
`SCORING.md`, `BENCHMARK.md`, `examples/recipe_demo.py`.

## How to use (for Person 4)
```python
from datetime import date
from fridgemind.recipe_engine import load_recipes, recommend_recipes
from fridgemind.inventory import get_ingredients

recipes = load_recipes()                       # list[Recipe], validated
by_id = {r["id"]: r for r in recipes}
matches = recommend_recipes(recipes, get_ingredients(), date.today().isoformat())
# -> list[RecipeMatch], best recipe first

for m in matches:
    recipe = by_id[m["recipe_id"]]             # instructions, step_minutes, preparation_minutes
```
Each `RecipeMatch` has `recipe_id`, `recipe_name`, `matched_ingredients`,
`missing_ingredients`, `match_ratio` (0.0-1.0, show as a percentage) and
`priority_score` (ranking score, can be above 1.0, do not show as a percentage).
The API does not return instructions or time; get them from `by_id[recipe_id]`.

## Behaviour to handle in the UI
- Empty inventory, no usable stock or no shared ingredient -> empty list.
  Show a message such as "Add ingredients to get recipe suggestions".
- Expired items and items with quantity 0 are not used for recipes.
- `today` must be `YYYY-MM-DD`, otherwise `ValueError`.
- `load_recipes()` raises `ValueError` for invalid recipe data and
  `FileNotFoundError` / `OSError` for file problems. Show the message.
- Ranking: fewest missing ingredients first (see `SCORING.md`).

## Ingredient names (shared list for Persons 1 and 2)
Names are English, lower case, normalized with `models.normalize_name`.
The 100 recipes (28 general recipes plus 24 Turkish, 24 British and 24 German
dishes, ids 29-100) use exactly these 37 names:

apple, banana, bean, beef, bread, broccoli, bulgur, butter, cabbage, carrot,
cheese, chicken, chickpea, cream, cucumber, egg, eggplant, fish, flour,
garlic, leek, lemon, lentil, milk, mushroom, onion, pasta, pea, pepper,
potato, rice, sausage, spinach, sugar, tomato, yogurt, zucchini

- The image model recognizes apple, banana, tomato, potato, carrot, broccoli,
  egg, milk and cheese. All nine are used by at least one recipe, so every
  class the model detects can lead to a suggestion. The other names must be
  added manually.
- Pantry staples (salt, oil, water) are assumed available and are not listed.
- A test fails if `recipes.json` uses a name outside the list above.

## Run
```
python -m pytest
python -m examples.recipe_demo
python -m fridgemind.benchmark
```

## Temporary code to remove after merging
`recipe_engine.py` imports `normalize_name` from `fridgemind/models.py`
(Person 2). Until that file is on the branch, a small fallback is used. After
the merge, delete the `except ModuleNotFoundError` block at the top so that
`models.normalize_name` is the only version.
