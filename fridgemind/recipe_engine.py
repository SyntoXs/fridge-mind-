"""
recipe_engine.py — Tarif eşleştirme ve öneri motoru.
Kişi 3 sorumluluğu ama entegrasyon için burada.

Ortak veri sözleşmesi:
- recipes: list[dict]  → [{"id": int, "name": str, "ingredients": list[str], ...}]
- available_ingredients: list[dict]  → Ingredient formatı (name, expiry_date, ...)
- today: str  → "YYYY-MM-DD"

Çıktı: list[RecipeMatch]
RecipeMatch = {
    "recipe_id": int,
    "recipe_name": str,
    "matched_ingredients": list[str],
    "missing_ingredients": list[str],
    "match_ratio": float,
    "priority_score": float
}
"""

from datetime import datetime, timedelta
from typing import Optional


def find_missing_ingredients(
    required: list[str],
    available: list[str],
) -> list[str]:
    """
    Tarifte gereken malzemelerden envanterde olmayanları döndürür.
    """
    available_set = set(a.lower().strip() for a in available)
    return [r for r in required if r.lower().strip() not in available_set]


def calculate_match_ratio(
    required: list[str],
    available: list[str],
) -> float:
    """
    Eşleşme oranı = mevcut malzeme sayısı / toplam gereken malzeme sayısı.
    Tarif malzeme listesi boşsa 0.0 döndürür (sıfıra bölme hatası önlenir).
    """
    if not required:
        return 0.0

    available_set = set(a.lower().strip() for a in available)
    matched = sum(1 for r in required if r.lower().strip() in available_set)
    return matched / len(required)


def recommend_recipes(
    recipes: list[dict],
    available_ingredients: list[dict],
    today: str,
) -> list[dict]:
    """
    Mevcut malzemelere göre tarifleri eşleştirir ve sıralar.

    priority_score hesaplaması:
    - Temel puan: match_ratio * 100
    - Bonus: Son kullanma tarihi yaklaşan (≤3 gün) malzemeyi kullanan
      tariflere +10 puan (açıklanabilir ek puan).

    Sonuç match_ratio'ya göre azalan sırada döner.
    """
    if not recipes:
        return []

    # Mevcut malzeme isimleri (küçük harf)
    available_names = [
        ing["name"].lower().strip()
        for ing in (available_ingredients or [])
        if ing.get("name")
    ]

    # Tarih yaklaşan malzemelerin isimleri
    expiring_names: set[str] = set()
    try:
        today_dt = datetime.strptime(today, "%Y-%m-%d").date()
    except (ValueError, TypeError):
        today_dt = datetime.now().date()

    cutoff = today_dt + timedelta(days=3)

    for ing in (available_ingredients or []):
        exp = ing.get("expiry_date")
        if not exp:
            continue
        try:
            exp_dt = datetime.strptime(exp, "%Y-%m-%d").date()
        except (ValueError, TypeError):
            continue
        # Geçmiş veya yaklaşan (bugün dahil, cutoff dahil)
        if exp_dt <= cutoff:
            expiring_names.add(ing["name"].lower().strip())

    results = []

    for recipe in recipes:
        required = recipe.get("ingredients", [])
        if not required:
            continue

        matched = [r for r in required if r.lower().strip() in available_names]
        missing = [r for r in required if r.lower().strip() not in available_names]

        ratio = len(matched) / len(required) if required else 0.0

        # Öncelik puanı: temel + yaklaşan tarih bonusu
        priority = ratio * 100.0
        # Tarif yaklaşan malzemelerden en az birini kullanıyorsa bonus
        uses_expiring = any(r.lower().strip() in expiring_names for r in matched)
        if uses_expiring:
            priority += 10.0

        results.append({
            "recipe_id": recipe.get("id"),
            "recipe_name": recipe.get("name", "Bilinmeyen Tarif"),
            "matched_ingredients": matched,
            "missing_ingredients": missing,
            "match_ratio": ratio,
            "priority_score": round(priority, 2),
        })

    # match_ratio'ya göre azalan sıra
    results.sort(key=lambda x: x["match_ratio"], reverse=True)
    return results