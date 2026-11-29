"""
Test fixture — Kişi 3'ün tarif motoru API'sinin (load_recipes,
recommend_recipes -> list[RecipeMatch]) basit bir kopyası.
Finalde gerçek fridgemind.recipe_engine ve data/recipes.json kullanılır.
"""

import json
from datetime import date, timedelta
from pathlib import Path

RECIPES_PATH = Path(__file__).resolve().parent / "recipes.json"


def load_recipes(path=RECIPES_PATH) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        recipes = json.load(f)
    if not isinstance(recipes, list):
        raise ValueError("Tarif listesi bekleniyor")
    return recipes


def recommend_recipes(recipes, available_ingredients, today) -> list[dict]:
    day = date.fromisoformat(today)
    stock = []
    for item in available_ingredients or []:
        if item["quantity"] <= 0:
            continue
        expiry = item.get("expiry_date")
        if expiry is not None and date.fromisoformat(expiry) < day:
            continue
        stock.append(item)

    available = {i["name"] for i in stock}
    expiring = {
        i["name"] for i in stock
        if i.get("expiry_date")
        and date.fromisoformat(i["expiry_date"]) <= day + timedelta(days=3)
    }

    results = []
    for recipe in recipes or []:
        required = recipe["ingredients"]
        matched = [n for n in required if n in available]
        if not matched:
            continue
        missing = [n for n in required if n not in available]
        ratio = len(matched) / len(required)
        bonus = 0.1 if any(n in expiring for n in matched) else 0.0
        results.append({
            "recipe_id": recipe["id"],
            "recipe_name": recipe["name"],
            "matched_ingredients": matched,
            "missing_ingredients": missing,
            "match_ratio": ratio,
            "priority_score": round(ratio + bonus, 2),
        })

    results.sort(key=lambda r: (len(r["missing_ingredients"]), -r["priority_score"],
                                r["recipe_id"]))
    return results
