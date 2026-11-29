"""Recipe matching and ranking (Person 3).

Public API:
    load_recipes(path=None)                       -> list[Recipe]
    recommend_recipes(recipes, ingredients, today) -> list[RecipeMatch]
    usable_stock(ingredients, today)               -> list[Ingredient]
"""
import json
import math
from datetime import date
from pathlib import Path

try:
    from .models import normalize_name
except ModuleNotFoundError as exc:  # pragma: no cover
    if exc.name != f"{__package__}.models":
        raise

    # TEMPORARY fallback for Person 3's own branch, where Person 2's models.py
    # does not exist yet. Delete this block after the branches are merged so
    # that models.normalize_name is the single source of truth.
    _ALIASES = {"tomatoes": "tomato", "potatoes": "potato",
                "eggs": "egg", "berries": "berry"}

    def normalize_name(name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Ingredient name cannot be empty")
        cleaned = " ".join(name.lower().split())
        return _ALIASES.get(cleaned, cleaned)

EXPIRY_WINDOW_DAYS = 3   # an ingredient is "expiring soon" within this many days
EXPIRY_BONUS = 0.1       # added to priority_score per expiring ingredient used

DEFAULT_RECIPES_PATH = Path(__file__).resolve().parent.parent / "data" / "recipes.json"


# --------------------------------------------------------------------------
# Small validation helpers
# --------------------------------------------------------------------------
def _parse_iso_date(value) -> date:
    """Strict YYYY-MM-DD parser. Raises ValueError for anything else."""
    if not isinstance(value, str):
        raise ValueError(f"Date must be a YYYY-MM-DD string, got {type(value).__name__}")
    try:
        parsed = date.fromisoformat(value)
    except ValueError as exc:
        raise ValueError(f"Invalid date: {value!r}") from exc
    if parsed.isoformat() != value:  # rejects '20261107', '2026-W45-6', ...
        raise ValueError(f"Date must be YYYY-MM-DD: {value!r}")
    return parsed


def _is_valid_quantity(value) -> bool:
    """True for a finite number greater than 0 (bool is not a number here)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    return math.isfinite(value) and value > 0


# --------------------------------------------------------------------------
# Recipe loading and validation
# --------------------------------------------------------------------------
def _is_string_list(value) -> bool:
    return (isinstance(value, list) and len(value) > 0
            and all(isinstance(s, str) and s.strip() for s in value))


QUANTITY_UNITS = {"piece", "g", "kg", "ml", "l"}


def _validate_quantities(quantities, ingredients, where) -> None:
    """Optional "quantities": {ingredient: {"amount": > 0, "unit": piece/g/kg/ml/l}} for every ingredient."""
    if not isinstance(quantities, dict) or set(map(normalize_name, quantities)) != set(ingredients):
        raise ValueError(f"{where}: quantities must list every ingredient exactly once")
    for name, item in quantities.items():
        amount = item.get("amount") if isinstance(item, dict) else None
        unit = item.get("unit") if isinstance(item, dict) else None
        if (isinstance(amount, bool) or not isinstance(amount, (int, float)) or amount <= 0
                or unit not in QUANTITY_UNITS):
            raise ValueError(f"{where}: invalid quantity for {name!r}")


def validate_recipes(data) -> list[dict]:
    """Validate recipe data and return a cleaned copy.

    Rules: a list of dicts; unique int ids (not bool); non-empty name;
    non-empty string lists for ingredients and instructions; positive int
    preparation_minutes; optional servings (positive int) and quantities
    ({ingredient: {"amount", "unit"}} for every ingredient); optional step_minutes (one positive int per
    instruction). Ingredient names are normalized, and duplicates
    (after normalizing) are rejected. Raises ValueError on any problem.
    """
    if not isinstance(data, list):
        raise ValueError("A list of recipes is expected")

    seen_ids = set()
    cleaned = []
    for index, recipe in enumerate(data):
        where = f"recipe #{index + 1}"
        if not isinstance(recipe, dict):
            raise ValueError(f"{where}: must be an object")
        recipe_id = recipe.get("id")
        if type(recipe_id) is not int:
            raise ValueError(f"{where}: id must be an integer")
        if recipe_id in seen_ids:
            raise ValueError(f"{where}: duplicate id {recipe_id}")
        seen_ids.add(recipe_id)

        name = recipe.get("name")
        if not isinstance(name, str) or not name.strip():
            raise ValueError(f"{where}: name must be a non-empty string")
        if not _is_string_list(recipe.get("ingredients")):
            raise ValueError(f"{where}: ingredients must be a non-empty list of strings")
        if not _is_string_list(recipe.get("instructions")):
            raise ValueError(f"{where}: instructions must be a non-empty list of strings")
        minutes = recipe.get("preparation_minutes")
        if type(minutes) is not int or minutes <= 0:
            raise ValueError(f"{where}: preparation_minutes must be a positive integer")
        step_minutes = recipe.get("step_minutes")
        if step_minutes is not None:
            if (not isinstance(step_minutes, list)
                    or len(step_minutes) != len(recipe["instructions"])
                    or any(type(m) is not int or m <= 0 for m in step_minutes)):
                raise ValueError(f"{where}: step_minutes must be one positive integer per instruction")

        servings = recipe.get("servings")
        if servings is not None and (type(servings) is not int or servings <= 0):
            raise ValueError(f"{where}: servings must be a positive integer")

        ingredients = [normalize_name(item) for item in recipe["ingredients"]]
        if len(set(ingredients)) != len(ingredients):
            raise ValueError(f"{where}: duplicate ingredients")
        quantities = recipe.get("quantities")
        if quantities is not None:
            _validate_quantities(quantities, ingredients, where)
        cleaned.append({**recipe, "ingredients": ingredients})
    return cleaned


def load_recipes(path: str | None = None) -> list[dict]:
    """Read and validate recipes.json.

    Without `path` it loads data/recipes.json from the project root, no
    matter which folder the program is started from. Raises ValueError for
    invalid content and OSError (e.g. FileNotFoundError) for file problems.
    """
    with Path(path or DEFAULT_RECIPES_PATH).open(encoding="utf-8") as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError as exc:
            raise ValueError(f"recipes file is not valid JSON: {exc}") from exc
    return validate_recipes(data)


def list_recipe_ingredients(recipes: list[dict]) -> list[str]:
    """Sorted unique ingredient names used by the recipes (share with Persons 1 and 2)."""
    return sorted({name for recipe in recipes for name in recipe["ingredients"]})


# --------------------------------------------------------------------------
# Matching helpers
# --------------------------------------------------------------------------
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


# --------------------------------------------------------------------------
# Stock handling
# --------------------------------------------------------------------------
def usable_stock(items: list[dict], today: str) -> list[dict]:
    """Return the inventory items that can be used for cooking today.

    An item is usable when its quantity is a finite number > 0, its name is
    valid, and its expiry_date is None or a valid YYYY-MM-DD date that is
    today or later. Items with a past or invalid date are dropped. Names are
    normalized, so 'Tomatoes' and 'tomato' are the same ingredient.
    Raises ValueError if `today` is not a valid YYYY-MM-DD string.
    """
    today_date = _parse_iso_date(today)
    valid = []
    for item in items:
        if not isinstance(item, dict) or not _is_valid_quantity(item.get("quantity")):
            continue
        try:
            name = normalize_name(item.get("name"))
        except (ValueError, TypeError):
            continue
        expiry = item.get("expiry_date")
        if expiry is not None:
            try:
                if _parse_iso_date(expiry) < today_date:
                    continue
            except (ValueError, TypeError):
                continue
        valid.append({**item, "name": name})
    return valid


def _expiring_names(stock: list[dict], today_date: date, window_days: int) -> set[str]:
    """Names in already-filtered stock that expire within the window."""
    expiring = set()
    for item in stock:
        expiry = item.get("expiry_date")
        if expiry is None:
            continue
        days_left = (_parse_iso_date(expiry) - today_date).days
        if 0 <= days_left <= window_days:
            expiring.add(item["name"])
    return expiring


def get_expiring_names(available_ingredients: list[dict], today: str,
                       window_days: int = EXPIRY_WINDOW_DAYS) -> set[str]:
    """Return names of usable ingredients that expire within `window_days`.

    - 0 days left (expires today) counts as expiring soon.
    - Past, unknown (None), invalid-date and zero-quantity items never count.
    - Raises ValueError if `today` is not a valid YYYY-MM-DD string.
    """
    stock = usable_stock(available_ingredients, today)
    return _expiring_names(stock, _parse_iso_date(today), window_days)


# --------------------------------------------------------------------------
# Recommendation
# --------------------------------------------------------------------------
def recommend_recipes(recipes: list[dict],
                      available_ingredients: list[dict],
                      today: str) -> list[dict]:
    """Return a ranked list of RecipeMatch dicts.

    Ranking (each rule only breaks ties of the previous one):
      1. fewer missing ingredients first (complete recipes come first)
      2. higher priority_score first
      3. shorter preparation time first
      4. lower recipe id first (keeps the order deterministic)

    priority_score = match_ratio + EXPIRY_BONUS * (number of matched
    ingredients that expire within EXPIRY_WINDOW_DAYS). It can exceed 1.0;
    match_ratio (0.0-1.0) is the value to show as a percentage.

    Only usable stock counts: expired items and items with quantity 0 are
    ignored. Recipes that share no ingredient with the stock are left out.
    """
    today_date = _parse_iso_date(today)
    stock = usable_stock(available_ingredients, today)
    available_names = {item["name"] for item in stock}
    expiring_names = _expiring_names(stock, today_date, EXPIRY_WINDOW_DAYS)

    matches = []
    for recipe in recipes:
        required = recipe["ingredients"]
        matched = [name for name in required if name in available_names]
        if not matched:
            continue
        missing = [name for name in required if name not in available_names]
        ratio = len(matched) / len(required)
        expiring_used = sum(name in expiring_names for name in matched)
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
    for match in matches:
        del match["_minutes"]
    return matches
