"""Small demo for Person 4: how to call the recipe engine.

Run from the project root:  python -m examples.recipe_demo
"""
from datetime import date

from fridgemind.recipe_engine import load_recipes, recommend_recipes

# Normally this list comes from inventory.get_ingredients() (Person 2).
ingredients = [
    {"id": 1, "name": "egg", "quantity": 6.0, "unit": "piece",
     "expiry_date": "2026-11-09", "source": "manual"},
    {"id": 2, "name": "tomato", "quantity": 3.0, "unit": "piece",
     "expiry_date": None, "source": "image"},
    {"id": 3, "name": "milk", "quantity": 1.0, "unit": "l",
     "expiry_date": "2026-11-20", "source": "manual"},
]

today = date.today().isoformat()  # must be YYYY-MM-DD
matches = recommend_recipes(load_recipes(), ingredients, today)

if not matches:
    print("No recipe matches yet. Add some ingredients first.")
for match in matches[:5]:
    print(f"{match['recipe_name']}: missing={match['missing_ingredients']}, "
          f"score={match['priority_score']}")
