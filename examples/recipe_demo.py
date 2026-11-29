"""Small demo for Person 4: how to call the recipe engine.

Run from the project root:  python -m examples.recipe_demo
"""
from datetime import date, timedelta

from fridgemind.recipe_engine import load_recipes, recommend_recipes

today = date.today()


def in_days(days: int) -> str:
    return (today + timedelta(days=days)).isoformat()


# Normally this list comes from inventory.get_ingredients() (Person 2).
ingredients = [
    {"id": 1, "name": "egg", "quantity": 6.0, "unit": "piece",
     "expiry_date": in_days(2), "source": "manual"},      # expiring soon -> bonus
    {"id": 2, "name": "tomato", "quantity": 3.0, "unit": "piece",
     "expiry_date": None, "source": "image"},             # unknown date -> usable
    {"id": 3, "name": "milk", "quantity": 1.0, "unit": "l",
     "expiry_date": in_days(-1), "source": "manual"},     # expired -> ignored
]

matches = recommend_recipes(load_recipes(), ingredients, today.isoformat())

if not matches:
    print("No recipe matches yet. Add some ingredients first.")
for match in matches[:5]:
    print(f"{match['recipe_name']}: missing={match['missing_ingredients']}, "
          f"score={match['priority_score']}")
