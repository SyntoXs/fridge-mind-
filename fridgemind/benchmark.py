"""Performance comparison for the recipe engine.

Two comparisons, both on the same reproducible synthetic data:
  1. missing-ingredient search: nested loops vs set lookup
  2. recommend_recipes: old version (set built per recipe, missing computed
     twice) vs current version (one set, one computation per recipe)

These numbers describe the recipe algorithm only, not the whole application.

Run from the project root:  python -m fridgemind.benchmark
Results are printed and written to BENCHMARK.md.
"""
import functools
import platform
import random
import statistics
import time
from datetime import date, timedelta

from fridgemind.recipe_engine import (
    EXPIRY_BONUS,
    EXPIRY_WINDOW_DAYS,
    _expiring_names,
    calculate_match_ratio,
    find_missing_ingredients,
    recommend_recipes,
    usable_stock,
)

RECIPE_SIZES = [20, 200, 2000, 20000]
INVENTORY_SIZES = [10, 40]
VOCABULARY_SIZE = 60
REPEATS = 7
BENCH_TODAY = "2026-11-28"


def timed(func):
    """Decorator: store the run time (perf_counter) in `wrapper.last_duration`."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        wrapper.last_duration = time.perf_counter() - start
        return result
    wrapper.last_duration = None
    return wrapper


# --------------------------------------------------------------------------
# Comparison 1: finding missing ingredients
# --------------------------------------------------------------------------
def find_missing_loop(required: list[str], available: list[str]) -> list[str]:
    """Version 1: plain nested loops (no set)."""
    missing = []
    for item in required:
        found = False
        for name in available:
            if item == name:
                found = True
                break
        if not found:
            missing.append(item)
    return missing


@timed
def match_all_loop(recipes: list[dict], available: list[str]) -> list[list[str]]:
    return [find_missing_loop(r["ingredients"], available) for r in recipes]


@timed
def match_all_set(recipes: list[dict], available: list[str]) -> list[list[str]]:
    """Version 2: set-based find_missing_ingredients."""
    return [find_missing_ingredients(r["ingredients"], available) for r in recipes]


# --------------------------------------------------------------------------
# Comparison 2: the full recommendation (old vs current algorithm)
# --------------------------------------------------------------------------
def recommend_recipes_v1(recipes: list[dict], available_ingredients: list[dict],
                         today: str) -> list[dict]:
    """Earlier algorithm kept as a reference.

    Same rules and output as recommend_recipes, but it rebuilds the
    availability set for every recipe and computes the missing list twice
    (once directly, once inside calculate_match_ratio).
    """
    stock = usable_stock(available_ingredients, today)
    available_names = [item["name"] for item in stock]
    expiring_names = _expiring_names(stock, date.fromisoformat(today),
                                     EXPIRY_WINDOW_DAYS)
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
            "recipe_name": recipe.get("name", ""),
            "matched_ingredients": matched,
            "missing_ingredients": missing,
            "match_ratio": ratio,
            "priority_score": round(ratio + EXPIRY_BONUS * expiring_used, 4),
            "_minutes": recipe.get("preparation_minutes", 0),
        })
    matches.sort(key=lambda m: (len(m["missing_ingredients"]),
                                -m["priority_score"], m["_minutes"],
                                m["recipe_id"]))
    for match in matches:
        del match["_minutes"]
    return matches


recommend_old = timed(recommend_recipes_v1)
recommend_new = timed(recommend_recipes)


# --------------------------------------------------------------------------
# Data and measuring
# --------------------------------------------------------------------------
def make_dataset(recipe_count: int, inventory_size: int, seed: int = 303):
    """Create reproducible synthetic recipes and an inventory name list."""
    rng = random.Random(seed)
    vocabulary = [f"ingredient_{i}" for i in range(VOCABULARY_SIZE)]
    recipes = [{"id": i + 1, "name": f"recipe_{i + 1}",
                "ingredients": rng.sample(vocabulary, rng.randint(3, 10)),
                "instructions": ["step"],
                "preparation_minutes": rng.randint(5, 60)}
               for i in range(recipe_count)]
    available = rng.sample(vocabulary, inventory_size)
    return recipes, available


def make_inventory(names: list[str], today: str = BENCH_TODAY) -> list[dict]:
    """Turn names into Ingredient dicts with a mix of expiry situations."""
    today_date = date.fromisoformat(today)
    offsets = [None, 2, -1, 10]  # unknown, expiring soon, expired, far away
    inventory = []
    for i, name in enumerate(names):
        offset = offsets[i % len(offsets)]
        expiry = None if offset is None else (today_date + timedelta(days=offset)).isoformat()
        inventory.append({"id": i + 1, "name": name, "quantity": 1.0,
                          "unit": "piece", "expiry_date": expiry,
                          "source": "manual"})
    return inventory


def measure(func, *args, repeats: int = REPEATS) -> float:
    """Median run time in milliseconds over `repeats` runs."""
    durations = []
    for _ in range(repeats):
        func(*args)
        durations.append(func.last_duration)
    return statistics.median(durations) * 1000


def run_benchmark() -> dict:
    missing_rows, recommend_rows = [], []
    for inventory_size in INVENTORY_SIZES:
        for count in RECIPE_SIZES:
            recipes, available = make_dataset(count, inventory_size)
            inventory = make_inventory(available)

            assert match_all_loop(recipes, available) == match_all_set(recipes, available)
            loop_ms = measure(match_all_loop, recipes, available)
            set_ms = measure(match_all_set, recipes, available)
            missing_rows.append({"recipes": count, "inventory": inventory_size,
                                 "a_ms": loop_ms, "b_ms": set_ms,
                                 "faster": "set" if set_ms < loop_ms else "loop"})

            assert (recommend_old(recipes, inventory, BENCH_TODAY)
                    == recommend_new(recipes, inventory, BENCH_TODAY))
            old_ms = measure(recommend_old, recipes, inventory, BENCH_TODAY)
            new_ms = measure(recommend_new, recipes, inventory, BENCH_TODAY)
            recommend_rows.append({"recipes": count, "inventory": inventory_size,
                                   "a_ms": old_ms, "b_ms": new_ms,
                                   "faster": "current" if new_ms < old_ms else "old"})
    return {"missing": missing_rows, "recommend": recommend_rows}


def _table(rows: list[dict], a_label: str, b_label: str) -> list[str]:
    lines = [f"| Recipes | Inventory items | {a_label} (ms) | {b_label} (ms) | Faster |",
             "|--------:|----------------:|----------:|---------:|:-------|"]
    for r in rows:
        lines.append(f"| {r['recipes']} | {r['inventory']} | {r['a_ms']:.3f} "
                     f"| {r['b_ms']:.3f} | {r['faster']} |")
    return lines


def to_markdown(results: dict) -> str:
    lines = [
        "# Performance Comparison",
        "",
        f"Date: {date.today().isoformat()}",
        f"Machine: {platform.platform()} | Python {platform.python_version()}",
        f"Median of {REPEATS} runs with time.perf_counter(), synthetic data "
        f"(seed 303, {VOCABULARY_SIZE} possible ingredients, 3-10 per recipe).",
        "These numbers describe the recipe algorithm only, not the whole application.",
        "",
        "## 1. Missing-ingredient search: loop vs set",
        "",
        *_table(results["missing"], "Loop", "Set"),
        "",
        "## 2. recommend_recipes: old vs current algorithm",
        "",
        "Old = availability set rebuilt per recipe and missing list computed twice. "
        "Current = one set, one computation per recipe. Both return identical results.",
        "",
        *_table(results["recommend"], "Old", "Current"),
        "",
    ]
    return "\n".join(lines)


if __name__ == "__main__":
    table = to_markdown(run_benchmark())
    print(table)
    with open("BENCHMARK.md", "w", encoding="utf-8") as f:
        f.write(table)
