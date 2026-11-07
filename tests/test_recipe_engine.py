import json
from pathlib import Path

from fridgemind.recipe_engine import (
    calculate_match_ratio,
    load_recipes,
    find_missing_ingredients,
    get_expiring_names,
    recommend_recipes,
)

# Agreed ingredient names (keep in sync with Person 1 and Person 2).
STANDARD_INGREDIENTS = {
    "bread", "butter", "carrot", "cheese", "chicken", "egg", "flour", "garlic",
    "lentil", "milk", "mushroom", "onion", "pasta", "pepper", "potato", "rice",
    "tomato",
}

REQUIRED = ["egg", "tomato", "pepper"]
TODAY = "2026-11-07"


def stock(*names):
    return [{"id": None, "name": n, "quantity": 1.0, "unit": "piece",
             "expiry_date": None, "source": "manual"} for n in names]


def stock_with_expiry(**expiries):
    items = stock(*expiries)
    for item in items:
        item["expiry_date"] = expiries[item["name"]]
    return items


def make_recipe(rid, name, ingredients, minutes=10):
    return {"id": rid, "name": name, "ingredients": ingredients,
            "instructions": [], "preparation_minutes": minutes}


def test_all_available_no_missing_and_ratio_one():
    assert find_missing_ingredients(REQUIRED, ["egg", "tomato", "pepper", "milk"]) == []
    assert calculate_match_ratio(REQUIRED, ["egg", "tomato", "pepper"]) == 1.0


def test_nothing_available_ratio_zero():
    assert calculate_match_ratio(REQUIRED, []) == 0.0
    assert find_missing_ingredients(REQUIRED, []) == REQUIRED


def test_partial_match():
    assert find_missing_ingredients(REQUIRED, ["egg"]) == ["tomato", "pepper"]
    assert calculate_match_ratio(["a", "b", "c", "d"], ["a", "b", "c"]) == 0.75


def test_empty_required_does_not_crash():
    assert calculate_match_ratio([], ["egg"]) == 0.0
    assert find_missing_ingredients([], ["egg"]) == []


def test_empty_recipe_list_returns_empty():
    assert recommend_recipes([], stock("egg"), TODAY) == []


def test_empty_inventory_returns_empty():
    recipes = [make_recipe(1, "Menemen", REQUIRED)]
    assert recommend_recipes(recipes, [], TODAY) == []


def test_fewer_missing_ranks_first_even_with_lower_ratio():
    # A: 2 of 2 -> 0 missing. B: 5 of 6 -> 1 missing.
    recipes = [
        make_recipe(1, "B", ["a", "b", "c", "d", "e", "f"]),
        make_recipe(2, "A", ["a", "b"]),
    ]
    result = recommend_recipes(recipes, stock("a", "b", "c", "d", "e"), TODAY)
    assert [m["recipe_name"] for m in result] == ["A", "B"]
    assert result[0]["missing_ingredients"] == []
    assert result[1]["missing_ingredients"] == ["f"]


def test_ties_break_by_ratio_then_time_then_id():
    recipes = [
        make_recipe(3, "slow", ["a", "x"], minutes=30),
        make_recipe(2, "fast", ["a", "y"], minutes=10),
        make_recipe(1, "fast_same", ["a", "z"], minutes=10),
    ]
    result = recommend_recipes(recipes, stock("a"), TODAY)
    assert [m["recipe_id"] for m in result] == [1, 2, 3]


def test_recipe_without_any_match_is_excluded():
    recipes = [make_recipe(1, "Menemen", REQUIRED), make_recipe(2, "Soup", ["carrot"])]
    result = recommend_recipes(recipes, stock("egg"), TODAY)
    assert [m["recipe_id"] for m in result] == [1]


def test_zero_quantity_ingredient_is_not_available():
    inventory = stock("egg")
    inventory[0]["quantity"] = 0.0
    assert recommend_recipes([make_recipe(1, "Menemen", REQUIRED)], inventory, TODAY) == []


def test_same_input_gives_same_order():
    recipes = [make_recipe(i, f"r{i}", ["a", f"x{i}"]) for i in range(1, 8)]
    first = recommend_recipes(recipes, stock("a"), TODAY)
    second = recommend_recipes(list(recipes), stock("a"), TODAY)
    assert first == second


def test_result_has_recipe_match_fields():
    result = recommend_recipes([make_recipe(1, "Menemen", REQUIRED)], stock("egg"), TODAY)
    assert set(result[0]) == {"recipe_id", "recipe_name", "matched_ingredients",
                              "missing_ingredients", "match_ratio", "priority_score"}


def test_recipes_json_is_valid():
    recipes = json.loads(Path("data/recipes.json").read_text(encoding="utf-8"))
    ids = [r["id"] for r in recipes]
    assert len(ids) == len(set(ids))
    for r in recipes:
        assert {"id", "name", "ingredients", "instructions", "preparation_minutes"} <= r.keys()
        assert all(i == i.lower() for i in r["ingredients"])


def test_expiring_within_three_days_detected():
    inv = stock_with_expiry(a="2026-11-07", b="2026-11-10", c="2026-11-11")
    assert get_expiring_names(inv, TODAY) == {"a", "b"}


def test_unknown_or_expired_dates_are_not_expiring():
    inv = stock_with_expiry(a=None, b="2026-11-06", c="not-a-date")
    assert get_expiring_names(inv, TODAY) == set()


def test_invalid_today_raises():
    import pytest
    with pytest.raises(ValueError):
        get_expiring_names(stock("a"), "07-11-2026")


def test_expiring_ingredient_boosts_score_and_breaks_ties():
    recipes = [make_recipe(1, "no_bonus", ["a", "x"]),
               make_recipe(2, "bonus", ["b", "y"])]
    inv = stock_with_expiry(a=None, b="2026-11-08")
    result = recommend_recipes(recipes, inv, TODAY)
    assert [m["recipe_name"] for m in result] == ["bonus", "no_bonus"]
    assert result[0]["priority_score"] == 0.6
    assert result[1]["priority_score"] == 0.5


def test_bonus_never_beats_fewer_missing_ingredients():
    recipes = [make_recipe(1, "complete", ["a", "b"]),
               make_recipe(2, "expiring_but_missing", ["c", "d", "e"])]
    inv = stock_with_expiry(a=None, b=None, c="2026-11-07", d="2026-11-07")
    result = recommend_recipes(recipes, inv, TODAY)
    assert result[0]["recipe_name"] == "complete"


def test_recipes_use_only_standard_ingredient_names():
    used = {name for r in load_recipes() for name in r["ingredients"]}
    assert used <= STANDARD_INGREDIENTS, used - STANDARD_INGREDIENTS


def test_load_recipes_works_from_any_folder(tmp_path):
    import os
    old = os.getcwd()
    os.chdir(tmp_path)
    try:
        assert len(load_recipes()) >= 20
    finally:
        os.chdir(old)
