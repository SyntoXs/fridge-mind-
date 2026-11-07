"""Recipe matching and ranking (Person 3)."""
import json
from datetime import date
from pathlib import Path

EXPIRY_WINDOW_DAYS = 3   # an ingredient is "expiring soon" within this many days
EXPIRY_BONUS = 0.1       # added to priority_score per expiring ingredient used


DEFAULT_RECIPES_PATH = Path(__file__).resolve().parent.parent / "data" / "recipes.json"


def load_recipes(path: str | None = None) -> list[dict]:
    """Read recipes.json and return the list of Recipe dicts.

    Without `path` it loads data/recipes.json from the project root,
    no matter which folder the program is started from.
    """
    with Path(path or DEFAULT_RECIPES_PATH).open(encoding="utf-8") as f:
        return json.load(f)


def find_missing_ingredients(required: list[str],
                             available: list[str]) -> list[str]:
    """Return required ingredients that are not available.

    The order of the recipe's ingredient list is preserved.
    """
    available_set = set(available)
    return [item for item in required if item not in available_set]


def calculate_match_ratio(required: list[str],
                          available: list[str]) -> float:
    """Return available required ingredients / total required ingredients.

    Returns 0.0 for an empty ingredient list (avoids division by zero).
    """
    if not required:
        return 0.0
    missing = find_missing_ingredients(required, available)
    return (len(required) - len(missing)) / len(required)


def get_expiring_names(available_ingredients: list[dict], today: str,
                       window_days: int = EXPIRY_WINDOW_DAYS) -> set[str]:
    """Return names of in-stock ingredients that expire within `window_days`.

    - Counts days from `today` (0 = expires today).
    - Already expired ingredients get no bonus.
    - Ingredients with expiry_date None (or an invalid date) are never
      treated as expiring.
    - Raises ValueError if `today` is not a valid YYYY-MM-DD date.
    """
    today_date = date.fromisoformat(today)
    expiring = set()
    for item in available_ingredients:
        expiry = item.get("expiry_date")
        if item["quantity"] <= 0 or expiry is None:
            continue
        try:
            days_left = (date.fromisoformat(expiry) - today_date).days
        except ValueError:
            continue
        if 0 <= days_left <= window_days:
            expiring.add(item["name"])
    return expiring


def recommend_recipes(recipes: list[dict],
                      available_ingredients: list[dict],
                      today: str) -> list[dict]:
    """Return a ranked list of RecipeMatch dicts.

    Ranking (each rule only breaks ties of the previous one):
      1. fewer missing ingredients first
      2. higher priority_score first
      3. shorter preparation time first
      4. lower recipe id first (keeps the order deterministic)

    Recipes that share no ingredient with the inventory are left out.
    Ingredients with quantity 0 are treated as not available.

    priority_score = match_ratio + EXPIRY_BONUS * (number of matched
    ingredients that expire within EXPIRY_WINDOW_DAYS). It can exceed 1.0.
    """
    available_names = [
        item["name"] for item in available_ingredients if item["quantity"] > 0
    ]

    expiring_names = get_expiring_names(available_ingredients, today)

    matches = []
    for recipe in recipes:
        required = recipe["ingredients"]
        missing = find_missing_ingredients(required, available_names)
        matched = [name for name in required if name not in missing]
        if not matched:
            continue
        ratio = calculate_match_ratio(required, available_names)
        expiring_used = sum(1 for name in matched if name in expiring_names)
        matches.append({
            "recipe_id": recipe["id"],
            "recipe_name": recipe["name"],
            "matched_ingredients": matched,
            "missing_ingredients": missing,
            "match_ratio": ratio,
            "priority_score": round(ratio + EXPIRY_BONUS * expiring_used, 4),
            "_minutes": recipe["preparation_minutes"],
        })

    matches.sort(key=lambda m: (len(m["missing_ingredients"]),
                                -m["priority_score"],
                                m["_minutes"],
                                m["recipe_id"]))
    for m in matches:
        del m["_minutes"]
    return matches
