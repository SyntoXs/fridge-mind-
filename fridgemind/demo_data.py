"""Sunum için örnek verili demo veritabanı (4. kişi).

Gerçek veritabanına (data/fridgemind.db) dokunulmaz: demo ayrı bir dosyada (data/demo.db) kurulur
ve uygulama FRIDGEMIND_DB ortam değişkeniyle o dosyaya yönlendirilir. Başlatıcı: scripts/demo.py.

Tarihler kurulduğu güne göre hesaplanır; demo hangi gün açılırsa açılsın "yakında dolacak" ve
"tarihi geçmiş" ürünler, son haftaların tüketim/israf olayları ve pişirme geçmişi doğru görünür.
Veriler yalnız modüllerin ortak fonksiyonlarıyla eklenir; geçmişe tarih vermek için yalnız olay ve
pişirme kayıtlarının tarih alanları güncellenir.
"""
from __future__ import annotations

import sqlite3
from datetime import date, datetime, timedelta
from pathlib import Path

from . import database, history, inventory, preferences
from .recipe_engine import load_recipes

ENV_VAR = "FRIDGEMIND_DB"
DEMO_DB_PATH = database.DEFAULT_DB_PATH.parent / "demo.db"

# (ad, miktar, birim, bugünden kaç gün sonra son kullanma; None = tarihsiz)
DEMO_INVENTORY = [
    ("tomato", 6, "piece", 2), ("egg", 10, "piece", 9), ("milk", 1.5, "l", 3), ("cheese", 400, "g", 1),
    ("pepper", 3, "piece", 4), ("onion", 4, "piece", 21), ("potato", 1.5, "kg", 18), ("pasta", 500, "g", 200),
    ("rice", 1, "kg", 300), ("butter", 250, "g", 25), ("flour", 1, "kg", 120), ("mushroom", 250, "g", 2),
    ("yogurt", 500, "g", -2), ("spinach", 200, "g", -1), ("banana", 4, "piece", 5), ("garlic", 5, "piece", None),
]

# (ad, birim, "used" ya da "wasted", miktar, kaç gün önce, israf nedeni)
DEMO_EVENTS = [
    ("milk", "l", "used", 0.5, 33, None), ("bread", "piece", "wasted", 4, 31, "spoiled"),
    ("egg", "piece", "used", 4, 29, None), ("tomato", "piece", "used", 3, 26, None),
    ("yogurt", "g", "wasted", 250, 24, "expired"), ("potato", "kg", "used", 1, 22, None),
    ("cheese", "g", "used", 150, 19, None), ("banana", "piece", "wasted", 3, 17, "spoiled"),
    ("milk", "l", "used", 1, 15, None), ("onion", "piece", "used", 2, 12, None),
    ("spinach", "g", "wasted", 150, 10, "expired"), ("egg", "piece", "used", 3, 8, None),
    ("pasta", "g", "used", 250, 6, None), ("tomato", "piece", "wasted", 2, 5, "leftover"),
    ("milk", "l", "used", 0.5, 3, None), ("cheese", "g", "used", 100, 2, None),
    ("egg", "piece", "used", 2, 1, None), ("pepper", "piece", "used", 1, 0, None),
]

# (tarif id, kişi sayısı, kaç gün önce)
DEMO_COOKS = [(1, 2, 34), (4, 2, 27), (1, 3, 20), (6, 2, 16), (3, 2, 11), (1, 2, 6), (5, 4, 4), (2, 2, 1)]
DEMO_FAVORITES = [1, 3, 11]


def use_database(path) -> Path:
    """Uygulamanın bütün modüllerini verilen veritabanı dosyasına yönlendirir."""
    path = Path(path)
    inventory.DB_PATH = history.DB_PATH = preferences.DB_PATH = path
    return path


def _stock_for_events(name: str, unit: str, amount: float) -> int:
    """Geçmiş olaylar ve pişirmeler için geçici stok (kullanılınca 0'da kalır, listede görünmez)."""
    return inventory.add_ingredient(name, amount, unit)


def build_demo_database(path=DEMO_DB_PATH, today: date | None = None) -> Path:
    """
    Demo veritabanını sıfırdan kurar ve yolunu döndürür (var olan demo dosyası silinir).
    Gerçek veritabanı yolu verilirse reddedilir.
    """
    path = Path(path).resolve()
    if path == database.DEFAULT_DB_PATH.resolve():
        raise ValueError("Demo verisi gerçek veritabanına yazılamaz.")
    today = today or date.today()
    path.parent.mkdir(parents=True, exist_ok=True)
    for suffix in ("", "-wal", "-shm", "-journal"):
        Path(f"{path}{suffix}").unlink(missing_ok=True)

    previous = (inventory.DB_PATH, history.DB_PATH, preferences.DB_PATH)
    use_database(path)
    try:
        database.init_db(path)
        _fill(path, today)
    finally:
        inventory.DB_PATH, history.DB_PATH, preferences.DB_PATH = previous
    return path


def _fill(path: Path, today: date) -> None:
    def day(offset: int) -> str:
        return (today + timedelta(days=offset)).isoformat()

    # 1) Geçmiş tüketim ve israf: geçici stokla ortak fonksiyonlarla kaydedilir, sonra tarihi verilir.
    event_days = []
    for name, unit, kind, amount, days_ago, reason in DEMO_EVENTS:
        item_id = _stock_for_events(name, unit, amount)
        if kind == "used":
            inventory.use_ingredient(item_id, amount)
        else:
            inventory.record_waste(item_id, amount, reason)
        event_days.append(day(-days_ago))

    # 2) Pişirme geçmişi: her pişirmeden önce tam gereken miktar geçici stok olarak eklenir, böylece
    #    geçmişte eksik pişirme görünmez ve bugünkü envanter (3. adım) pişirmelerden etkilenmez.
    recipes = {r["id"]: r for r in load_recipes()}
    for recipe_id, servings, _ in DEMO_COOKS:
        for row in history.preview_cooking(recipes[recipe_id], servings):
            _stock_for_events(row["ad"], row["birim"], row["gereken"])
        history.cook_recipe(recipes[recipe_id], servings)

    # 3) Bugünkü envanter.
    for name, quantity, unit, expires_in in DEMO_INVENTORY:
        inventory.add_ingredient(name, quantity, unit, None if expires_in is None else day(expires_in))

    for recipe_id in DEMO_FAVORITES:
        history.toggle_favorite(recipes[recipe_id])
    preferences.save_preferences(preferences.DEFAULT_DIET, preferences.DEFAULT_SERVINGS)

    # 4) Tarihleri geçmişe taşı: olaylar eklenme sırasıyla, pişirmeler DEMO_COOKS sırasıyla.
    conn = sqlite3.connect(path)
    try:
        event_ids = [r[0] for r in conn.execute("SELECT id FROM consumption_events ORDER BY id")]
        for event_id, event_day in zip(event_ids, event_days):
            conn.execute("UPDATE consumption_events SET event_date = ? WHERE id = ?", (event_day, event_id))
        cook_ids = [r[0] for r in conn.execute("SELECT id FROM cooking_history ORDER BY id")]
        for (cook_id, (_, _, days_ago)) in zip(cook_ids, DEMO_COOKS):
            cooked_at = datetime.combine(today - timedelta(days=days_ago), datetime.min.time()).replace(hour=19)
            conn.execute("UPDATE cooking_history SET cooked_at = ? WHERE id = ?",
                         (cooked_at.isoformat(timespec="seconds"), cook_id))
            # Pişirmenin düştüğü malzemelerin tüketim olayları da aynı güne taşınır.
            conn.execute(
                "UPDATE consumption_events SET event_date = ? WHERE id IN "
                "(SELECT event_id FROM cooking_history_items WHERE history_id = ? AND event_id IS NOT NULL)",
                (cooked_at.date().isoformat(), cook_id))
        conn.commit()
    finally:
        conn.close()
