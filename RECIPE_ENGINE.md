# Recipe Engine (Person 3)

Files: `data/recipes.json`, `fridgemind/recipe_engine.py`,
`tests/test_recipe_engine.py`, `fridgemind/benchmark.py`, `SCORING.md`, `BENCHMARK.md`.

## How to use (for Person 4)
```python
from datetime import date
from fridgemind.recipe_engine import load_recipes, recommend_recipes

recipes = load_recipes()                       # list[Recipe]
ingredients = inventory.get_ingredients()      # list[Ingredient] from Person 2
matches = recommend_recipes(recipes, ingredients, date.today().isoformat())
# -> list[RecipeMatch], best recipe first
```
Each `RecipeMatch` has `recipe_id`, `recipe_name`, `matched_ingredients`,
`missing_ingredients`, `match_ratio`, `priority_score`.

To show instructions, look the recipe up by `recipe_id` in the `recipes` list.

## Behaviour to handle in the UI
- Empty inventory (or no shared ingredient) -> empty list. Show a message such as
  "Add ingredients to get recipe suggestions".
- `today` must be `YYYY-MM-DD`, otherwise `ValueError`.
- Ingredients with `quantity` 0 are treated as not available.
- Ranking: fewest missing ingredients first (see `SCORING.md`).

## Ingredient names
Recipes use only these names: bread, butter, carrot, cheese, chicken, egg, flour,
garlic, lentil, mushroom, milk, onion, pasta, pepper, potato, rice, tomato.
Pantry staples (salt, oil, water) are assumed to be always available and are not
listed in recipes. A test fails if `recipes.json` uses a name outside this list.

## Run
```
python -m pytest
python -m examples.recipe_demo
python -m fridgemind.benchmark
```
