import copy
import json
import math
import os
import random

import pytest

from fridgemind.recipe_engine import (
    calculate_match_ratio,
    find_missing_ingredients,
    get_expiring_names,
    list_recipe_ingredients,
    load_recipes,
    recommend_recipes,
    usable_stock,
    validate_recipes,
)

# Agreed ingredient names (keep in sync with Person 1 and Person 2).
STANDARD_INGREDIENTS = {
    "apple", "banana", "bean", "beef", "bread", "broccoli", "bulgur", "butter",
    "cabbage", "carrot", "cheese", "chicken", "chickpea", "cream", "cucumber",
    "egg", "eggplant", "fish", "flour", "garlic", "leek", "lemon", "lentil", "milk",
    "mushroom", "onion", "pasta", "pea", "pepper", "potato", "rice", "sausage",
    "spinach", "sugar", "tomato", "yogurt", "zucchini",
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
            "instructions": ["step"], "preparation_minutes": minutes}


def valid_recipe(**changes):
    return {**make_recipe(1, "Menemen", ["egg", "tomato"]), **changes}


# ---------------------------------------------------------------- matching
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


# ---------------------------------------------------------- recommendation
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


def test_complete_recipes_come_first():
    recipes = [make_recipe(1, "partial", ["a", "x"]), make_recipe(2, "full", ["a"])]
    result = recommend_recipes(recipes, stock("a"), TODAY)
    assert result[0]["recipe_name"] == "full"
    assert result[0]["missing_ingredients"] == []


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


def test_match_ratio_is_fraction_and_priority_can_exceed_one():
    recipes = [make_recipe(1, "pair", ["a", "b"])]
    inv = stock_with_expiry(a="2026-11-08", b=None)
    match = recommend_recipes(recipes, inv, TODAY)[0]
    assert match["match_ratio"] == 1.0
    assert match["priority_score"] == 1.1


def test_every_match_id_points_to_a_real_recipe():
    recipes = load_recipes()
    by_id = {r["id"]: r for r in recipes}
    inventory = stock("egg", "milk", "tomato", "onion", "flour")
    matches = recommend_recipes(recipes, inventory, TODAY)
    assert matches
    for m in matches:
        assert m["recipe_id"] in by_id
        assert by_id[m["recipe_id"]]["name"] == m["recipe_name"]


# ----------------------------------------------------------- expiry / stock
def test_expiring_within_three_days_detected():
    inv = stock_with_expiry(a="2026-11-07", b="2026-11-10", c="2026-11-11")
    assert get_expiring_names(inv, TODAY) == {"a", "b"}


def test_unknown_or_expired_dates_are_not_expiring():
    inv = stock_with_expiry(a=None, b="2026-11-06", c="not-a-date")
    assert get_expiring_names(inv, TODAY) == set()


def test_invalid_today_raises():
    for bad in ("07-11-2026", "20261107", "2026-02-30", "", None, 20261107):
        with pytest.raises(ValueError):
            get_expiring_names(stock("a"), bad)
        with pytest.raises(ValueError):
            recommend_recipes([], stock("a"), bad)
        with pytest.raises(ValueError):
            usable_stock(stock("a"), bad)


def test_get_expiring_names_ignores_zero_quantity_and_empty_list():
    inv = stock_with_expiry(a="2026-11-08")
    inv[0]["quantity"] = 0.0
    assert get_expiring_names(inv, TODAY) == set()
    assert get_expiring_names([], TODAY) == set()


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


def test_usable_stock_past_today_none_and_zero():
    inv = stock_with_expiry(past="2026-11-06", today="2026-11-07",
                            unknown=None, future="2026-12-01", zero="2026-12-01")
    inv[-1]["quantity"] = 0.0
    names = {i["name"] for i in usable_stock(inv, TODAY)}
    assert names == {"today", "unknown", "future"}


def test_expired_egg_is_missing_but_valid_tomato_is_available():
    recipes = [make_recipe(1, "Eggs with Tomato", ["egg", "tomato"])]
    inv = stock_with_expiry(egg="2026-11-06", tomato="2026-11-20")
    match = recommend_recipes(recipes, inv, TODAY)[0]
    assert match["missing_ingredients"] == ["egg"]
    assert match["matched_ingredients"] == ["tomato"]


def test_valid_stock_with_same_name_keeps_ingredient_available():
    recipes = [make_recipe(1, "Omelette", ["egg"])]
    inv = stock_with_expiry(egg="2026-11-06") + stock_with_expiry(egg="2026-11-20")
    assert recommend_recipes(recipes, inv, TODAY)[0]["missing_ingredients"] == []


def test_invalid_expiry_values_make_stock_unusable():
    base = stock("egg")[0]
    for bad in ("not-a-date", "2026-02-30", "20261107", "", 20261107, 12.5, ["2026-11-07"]):
        assert usable_stock([{**base, "expiry_date": bad}], TODAY) == []


def test_invalid_quantities_make_stock_unusable():
    base = stock("egg")[0]
    for bad in (None, "2", True, False, math.nan, math.inf, -1, 0, 0.0, [1]):
        assert usable_stock([{**base, "quantity": bad}], TODAY) == [], bad


def test_invalid_items_and_names_do_not_crash():
    items = [None, "egg", {"quantity": 1}, {"name": "", "quantity": 1},
             {"name": 5, "quantity": 1}, stock("milk")[0]]
    assert [i["name"] for i in usable_stock(items, TODAY)] == ["milk"]


def test_names_are_normalized_so_aliases_match():
    recipes = [make_recipe(1, "Menemen", ["tomato", "egg"])]
    inv = stock("Tomatoes", "  EGGS ")
    match = recommend_recipes(recipes, inv, TODAY)[0]
    assert match["missing_ingredients"] == []


def test_normalizing_twice_gives_same_result():
    once = usable_stock(stock("Tomatoes"), TODAY)
    twice = usable_stock(once, TODAY)
    assert once[0]["name"] == twice[0]["name"] == "tomato"


def test_extra_fields_from_inventory_are_accepted():
    inv = stock("egg")
    inv[0]["created_at"] = "2026-11-01T10:00:00"
    assert recommend_recipes([make_recipe(1, "Omelette", ["egg"])], inv, TODAY)


def test_input_is_not_modified():
    recipes = [make_recipe(1, "Omelette", ["egg", "milk"])]
    inv = stock("Eggs")
    before = (copy.deepcopy(recipes), copy.deepcopy(inv))
    recommend_recipes(recipes, inv, TODAY)
    assert (recipes, inv) == before


# ------------------------------------------------- old vs new equivalence
def test_current_algorithm_matches_reference_version():
    from fridgemind.benchmark import make_dataset, make_inventory, recommend_recipes_v1
    for count, inventory_size in [(20, 10), (200, 40), (500, 5)]:
        recipes, names = make_dataset(count, inventory_size)
        inv = make_inventory(names, TODAY)
        assert recommend_recipes(recipes, inv, TODAY) == recommend_recipes_v1(recipes, inv, TODAY)


def test_shuffled_inventory_gives_same_order():
    recipes = load_recipes()
    inv = stock("egg", "milk", "tomato", "onion", "flour", "cheese")
    shuffled = inv[:]
    random.Random(1).shuffle(shuffled)
    assert recommend_recipes(recipes, inv, TODAY) == recommend_recipes(recipes, shuffled, TODAY)


# ----------------------------------------------------------- JSON loading
def test_recipes_json_is_valid_and_has_100_recipes():
    recipes = load_recipes()
    assert len(recipes) == 100
    assert len({r["id"] for r in recipes}) == 100


def test_real_recipes_have_detailed_timed_steps():
    for r in load_recipes():
        assert len(r["instructions"]) >= 3, r["name"]
        assert len(r["step_minutes"]) == len(r["instructions"]), r["name"]
        assert sum(r["step_minutes"]) == r["preparation_minutes"], r["name"]


@pytest.mark.parametrize("bad", [[5], [5, 0], [5, "3"], [5, True], "5,3", [5, 3, 2]])
def test_invalid_step_minutes_rejected(bad):
    recipe = valid_recipe(instructions=["chop", "cook"], step_minutes=bad)
    with pytest.raises(ValueError):
        validate_recipes([recipe])


def test_step_minutes_is_optional_and_kept():
    assert "step_minutes" not in validate_recipes([valid_recipe()])[0]
    kept = validate_recipes([valid_recipe(instructions=["chop", "cook"], step_minutes=[5, 10])])[0]
    assert kept["step_minutes"] == [5, 10]


def test_recipes_use_only_standard_ingredient_names():
    used = set(list_recipe_ingredients(load_recipes()))
    assert used <= STANDARD_INGREDIENTS, used - STANDARD_INGREDIENTS


def test_list_recipe_ingredients_is_sorted_and_unique():
    result = list_recipe_ingredients([make_recipe(1, "x", ["b", "a"]),
                                      make_recipe(2, "y", ["a", "c"])])
    assert result == ["a", "b", "c"]


def test_load_recipes_works_from_any_folder(tmp_path):
    old = os.getcwd()
    os.chdir(tmp_path)
    try:
        assert len(load_recipes()) == 100
    finally:
        os.chdir(old)


def test_load_recipes_reads_custom_path_and_normalizes(tmp_path):
    path = tmp_path / "r.json"
    path.write_text(json.dumps([valid_recipe(ingredients=["Eggs", "Tomatoes"])]))
    assert load_recipes(str(path))[0]["ingredients"] == ["egg", "tomato"]


def test_broken_json_raises_value_error(tmp_path):
    path = tmp_path / "bad.json"
    path.write_text("[{not json")
    with pytest.raises(ValueError):
        load_recipes(str(path))


def test_missing_file_raises_file_not_found(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_recipes(str(tmp_path / "nope.json"))


def test_validate_accepts_valid_recipe():
    assert validate_recipes([valid_recipe()])[0]["name"] == "Menemen"
    assert validate_recipes([]) == []


def test_validate_rejects_bad_structure():
    for bad in (None, {}, "recipes", 5, [None], ["x"], [[1]]):
        with pytest.raises(ValueError):
            validate_recipes(bad)


@pytest.mark.parametrize("changes", [
    {"id": "1"}, {"id": 1.0}, {"id": True}, {"id": None},
    {"name": ""}, {"name": "  "}, {"name": 5},
    {"ingredients": []}, {"ingredients": "egg"}, {"ingredients": ["egg", 5]},
    {"ingredients": ["egg", ""]}, {"ingredients": ["egg", "egg"]},
    {"ingredients": ["tomato", "Tomatoes"]},
    {"instructions": []}, {"instructions": "cook"}, {"instructions": [1]},
    {"preparation_minutes": -5}, {"preparation_minutes": 0},
    {"preparation_minutes": 12.5}, {"preparation_minutes": "15"},
    {"preparation_minutes": True}, {"preparation_minutes": None},
])
def test_validate_rejects_bad_fields(changes):
    with pytest.raises(ValueError):
        validate_recipes([valid_recipe(**changes)])


@pytest.mark.parametrize("field", ["id", "name", "ingredients", "instructions",
                                   "preparation_minutes"])
def test_validate_rejects_missing_field(field):
    recipe = valid_recipe()
    del recipe[field]
    with pytest.raises(ValueError):
        validate_recipes([recipe])


def test_validate_rejects_duplicate_ids():
    with pytest.raises(ValueError):
        validate_recipes([valid_recipe(), valid_recipe(name="Other")])



# --- Optional servings and quantities (used by "Bunu pişirdim") ---
def test_real_recipes_have_servings_and_quantities_for_every_ingredient():
    for r in load_recipes():
        assert r["servings"] == 2, r["name"]
        assert set(r["quantities"]) == set(r["ingredients"]), r["name"]
        assert all(q["amount"] > 0 and q["unit"] in {"piece", "g", "kg", "ml", "l"}
                   for q in r["quantities"].values()), r["name"]


@pytest.mark.parametrize("extra", [
    {"servings": 0},
    {"servings": "2"},
    {"quantities": {"egg": {"amount": 2, "unit": "piece"}}},                      # tomato missing
    {"quantities": {"egg": {"amount": 0, "unit": "piece"}, "tomato": {"amount": 1, "unit": "piece"}}},
    {"quantities": {"egg": {"amount": 2, "unit": "dozen"}, "tomato": {"amount": 1, "unit": "piece"}}},
    {"quantities": ["egg"]},
])
def test_invalid_servings_or_quantities_rejected(extra):
    with pytest.raises(ValueError):
        validate_recipes([valid_recipe(ingredients=["egg", "tomato"], **extra)])


def test_servings_and_quantities_are_optional_and_kept():
    q = {"egg": {"amount": 2, "unit": "piece"}, "tomato": {"amount": 1.5, "unit": "piece"}}
    [kept] = validate_recipes([valid_recipe(ingredients=["egg", "tomato"], servings=2, quantities=q)])
    assert kept["servings"] == 2 and kept["quantities"] == q
    [plain] = validate_recipes([valid_recipe()])
    assert "quantities" not in plain
