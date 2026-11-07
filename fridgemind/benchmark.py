"""Performance comparison: loop-based vs set-based missing-ingredient search.

Run from the project root:  python -m fridgemind.benchmark
Results are printed and written to BENCHMARK.md.
"""
import functools
import platform
import random
import statistics
import time

from fridgemind.recipe_engine import find_missing_ingredients

RECIPE_SIZES = [20, 200, 2000, 20000]
INVENTORY_SIZES = [10, 40]
VOCABULARY_SIZE = 60
REPEATS = 7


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
    """Version 2: the set-based find_missing_ingredients used by the app."""
    return [find_missing_ingredients(r["ingredients"], available) for r in recipes]


def make_dataset(recipe_count: int, inventory_size: int, seed: int = 303):
    """Create reproducible synthetic recipes and an inventory name list."""
    rng = random.Random(seed)
    vocabulary = [f"ingredient_{i}" for i in range(VOCABULARY_SIZE)]
    recipes = [{"id": i + 1,
                "ingredients": rng.sample(vocabulary, rng.randint(3, 10))}
               for i in range(recipe_count)]
    available = rng.sample(vocabulary, inventory_size)
    return recipes, available


def measure(func, recipes, available, repeats: int = REPEATS) -> float:
    """Median run time in milliseconds over `repeats` runs."""
    durations = []
    for _ in range(repeats):
        func(recipes, available)
        durations.append(func.last_duration)
    return statistics.median(durations) * 1000


def run_benchmark() -> list[dict]:
    rows = []
    for inventory_size in INVENTORY_SIZES:
        for count in RECIPE_SIZES:
            recipes, available = make_dataset(count, inventory_size)
            assert match_all_loop(recipes, available) == match_all_set(recipes, available)
            loop_ms = measure(match_all_loop, recipes, available)
            set_ms = measure(match_all_set, recipes, available)
            rows.append({"recipes": count, "inventory": inventory_size,
                         "loop_ms": loop_ms, "set_ms": set_ms,
                         "faster": "set" if set_ms < loop_ms else "loop"})
    return rows


def to_markdown(rows: list[dict]) -> str:
    lines = [
        "# Performance Comparison: loop vs set",
        "",
        f"Machine: {platform.platform()} | Python {platform.python_version()}",
        f"Median of {REPEATS} runs, synthetic data (seed 303, "
        f"{VOCABULARY_SIZE} possible ingredients, 3-10 per recipe).",
        "",
        "| Recipes | Inventory items | Loop (ms) | Set (ms) | Faster |",
        "|--------:|----------------:|----------:|---------:|:-------|",
    ]
    for r in rows:
        lines.append(f"| {r['recipes']} | {r['inventory']} | {r['loop_ms']:.3f} "
                     f"| {r['set_ms']:.3f} | {r['faster']} |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    table = to_markdown(run_benchmark())
    print(table)
    with open("BENCHMARK.md", "w", encoding="utf-8") as f:
        f.write(table)
