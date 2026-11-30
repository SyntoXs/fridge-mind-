"""Pişirme geçmişi ve favoriler (fridgemind/history.py) testleri — 4. kişi."""

import sqlite3
from datetime import date, datetime, timedelta

import pytest

from fridgemind import database, history, inventory
from fridgemind.models import InsufficientIngredientsError, ValidationError

EGG_DISH = {"id": 25, "name": "Eggs with Tomato", "ingredients": ["egg", "tomato"], "servings": 2,
            "quantities": {"egg": {"amount": 2, "unit": "piece"}, "tomato": {"amount": 1, "unit": "piece"}}}
MILK_DISH = {"id": 39, "name": "Rice Pudding", "ingredients": ["milk", "rice"], "servings": 2,
             "quantities": {"milk": {"amount": 500, "unit": "ml"}, "rice": {"amount": 100, "unit": "g"}}}


@pytest.fixture(autouse=True)
def db(tmp_path, monkeypatch):
    path = tmp_path / "fridgemind.db"
    database.init_db(path)
    monkeypatch.setattr(history, "DB_PATH", path)
    monkeypatch.setattr(inventory, "DB_PATH", path)
    return path


def stock():
    """{(ad, birim): toplam miktar} — 0'da tutulan satırlar dahil."""
    conn = sqlite3.connect(history.DB_PATH)
    rows = conn.execute("SELECT name, unit, SUM(quantity) FROM ingredients GROUP BY name, unit").fetchall()
    conn.close()
    return {(n, u): round(q, 6) for n, u, q in rows}


def table_count(table):
    conn = sqlite3.connect(history.DB_PATH)
    n = conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
    conn.close()
    return n


def set_cooked_at(history_id, when):
    conn = sqlite3.connect(history.DB_PATH)
    conn.execute("UPDATE cooking_history SET cooked_at = ? WHERE id = ?", (when, history_id))
    conn.commit()
    conn.close()


# ------------------------------------------------------------- şema
def test_init_db_adds_cooking_tables_to_existing_db_without_losing_data(db):
    inventory.add_ingredient("egg", 6, "piece")
    conn = sqlite3.connect(db)
    for table in ("cooking_history_items", "cooking_history", "favorites"):
        conn.execute(f"DROP TABLE {table}")
    conn.commit()
    conn.close()
    database.init_db(db)
    database.init_db(db)
    assert table_count("cooking_history") == 0 and table_count("favorites") == 0
    assert stock() == {("egg", "piece"): 6}


# ------------------------------------------------------------- preview
def test_preview_lists_needs_and_does_not_change_database():
    inventory.add_ingredient("egg", 6, "piece")
    before = stock()
    preview = history.preview_cooking(EGG_DISH, 2)
    assert preview == [
        {"ad": "egg", "birim": "piece", "gereken": 2, "envanterde_olan": 6, "düşülecek": 2, "yetersiz_mi": False},
        {"ad": "tomato", "birim": "piece", "gereken": 1, "envanterde_olan": 0, "düşülecek": 0, "yetersiz_mi": True},
    ]
    assert stock() == before and table_count("cooking_history") == 0 and table_count("consumption_events") == 0


# ------------------------------------------------------------- cook_recipe
def test_acceptance_six_eggs_cook_two_egg_recipe_leaves_four_and_undo_restores_six():
    inventory.add_ingredient("egg", 6, "piece")
    inventory.add_ingredient("tomato", 3, "piece")
    history_id = history.cook_recipe(EGG_DISH, 2)
    assert stock() == {("egg", "piece"): 4, ("tomato", "piece"): 2}
    history.undo_cook(history_id)
    assert stock() == {("egg", "piece"): 6, ("tomato", "piece"): 3}
    assert table_count("cooking_history") == 0 and table_count("cooking_history_items") == 0
    assert table_count("consumption_events") == 0


def test_cook_records_history_items_and_consumption_events():
    inventory.add_ingredient("egg", 6, "piece")
    inventory.add_ingredient("tomato", 3, "piece")
    history_id = history.cook_recipe(EGG_DISH, 2)
    [entry] = history.get_history()
    assert entry["id"] == history_id and entry["recipe_id"] == "25" and entry["servings"] == 2
    events = inventory.get_events()
    assert sorted((e["ingredient_name"], e["event_type"], e["quantity"]) for e in events) == [
        ("egg", "used", 2), ("tomato", "used", 1)]


def test_insufficient_ingredients_raise_and_inventory_is_unchanged():
    inventory.add_ingredient("egg", 1, "piece")
    inventory.add_ingredient("tomato", 3, "piece")
    before = stock()
    with pytest.raises(InsufficientIngredientsError) as err:
        history.cook_recipe(EGG_DISH, 2)
    assert isinstance(err.value, ValidationError)
    assert err.value.missing == [{"name": "egg", "required": 2, "available": 1, "unit": "piece"}]
    assert stock() == before                                  # rollback: domates de düşülmedi
    assert table_count("cooking_history") == 0 and table_count("consumption_events") == 0


def test_allow_partial_deducts_what_is_available_and_keeps_zero_rows():
    inventory.add_ingredient("egg", 1, "piece")
    history_id = history.cook_recipe(EGG_DISH, 2, allow_partial=True)
    assert stock() == {("egg", "piece"): 0}                   # 0'a inen satır silinmez (envanter kuralı)
    assert [i["name"] for i in inventory.get_ingredients()] == []   # ama listede görünmez
    history.undo_cook(history_id)
    assert stock() == {("egg", "piece"): 1}


def test_deducts_soonest_expiring_first_and_skips_expired_stock():
    today = date.today()
    inventory.add_ingredient("egg", 5, "piece", expiry_date=(today - timedelta(days=1)).isoformat())   # geçmiş
    late = inventory.add_ingredient("egg", 3, "piece", expiry_date=(today + timedelta(days=9)).isoformat())
    soon = inventory.add_ingredient("egg", 1, "piece", expiry_date=(today + timedelta(days=1)).isoformat())
    inventory.add_ingredient("tomato", 1, "piece")
    assert history.preview_cooking(EGG_DISH, 2)[0]["envanterde_olan"] == 4
    history.cook_recipe(EGG_DISH, 2)
    left = {i["id"]: i["quantity"] for i in inventory.get_ingredients()}
    assert soon not in left and left[late] == 2               # önce yarın dolan, sonra kalan
    assert sum(i["quantity"] for i in inventory.get_ingredients() if i["name"] == "egg"
               and i["expiry_date"] < today.isoformat()) == 5


def test_units_convert_within_family_only():
    inventory.add_ingredient("milk", 1, "l")
    inventory.add_ingredient("rice", 0.5, "kg")
    history.cook_recipe(MILK_DISH, 2)
    assert stock() == {("milk", "l"): 0.5, ("rice", "kg"): 0.4}
    inventory.add_ingredient("tomato", 2, "kg")               # tarif adet istiyor: kg sayılmaz
    inventory.add_ingredient("egg", 2, "piece")
    preview = history.preview_cooking(EGG_DISH, 2)
    assert preview[1]["envanterde_olan"] == 0 and preview[1]["yetersiz_mi"]


def test_servings_scale_amounts_with_scale_servings():
    inventory.add_ingredient("egg", 6, "piece")
    inventory.add_ingredient("tomato", 6, "piece")
    preview = history.preview_cooking(EGG_DISH, 3)
    assert [(p["ad"], p["gereken"]) for p in preview] == [("egg", 3), ("tomato", 2)]   # 1,5 adet → 2
    history.cook_recipe(EGG_DISH, 6)
    assert stock() == {("egg", "piece"): 0, ("tomato", "piece"): 3}


@pytest.mark.parametrize("servings", [0, 13, 2.5, "2", True])
def test_invalid_servings_rejected(servings):
    with pytest.raises(ValidationError):
        history.preview_cooking(EGG_DISH, servings)


def test_recipe_without_quantities_rejected():
    with pytest.raises(ValidationError):
        history.cook_recipe({"id": 1, "name": "X", "ingredients": ["egg"]}, 2)


def test_undo_restores_deleted_stock_row():
    inventory.add_ingredient("egg", 2, "piece", expiry_date="2099-01-01")
    inventory.add_ingredient("tomato", 1, "piece")
    history_id = history.cook_recipe(EGG_DISH, 2)
    conn = sqlite3.connect(history.DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("DELETE FROM ingredients WHERE name = 'egg'")        # kullanıcı boş satırı sildi
    conn.commit()
    conn.close()
    history.undo_cook(history_id)
    eggs = [i for i in inventory.get_ingredients() if i["name"] == "egg"]
    assert [(e["quantity"], e["expiry_date"]) for e in eggs] == [(2, "2099-01-01")]


def test_undo_unknown_history_raises():
    with pytest.raises(ValidationError):
        history.undo_cook(999)


# ------------------------------------------------------------- geçmiş
def test_history_newest_first_and_day_filter():
    inventory.add_ingredient("egg", 20, "piece")
    inventory.add_ingredient("tomato", 20, "piece")
    old = history.cook_recipe(EGG_DISH, 2)
    mid = history.cook_recipe(EGG_DISH, 2)
    new = history.cook_recipe(EGG_DISH, 2)
    now = datetime.now().replace(microsecond=0)
    set_cooked_at(old, (now - timedelta(days=40)).isoformat())
    set_cooked_at(mid, (now - timedelta(days=10)).isoformat())
    assert [h["id"] for h in history.get_history()] == [new, mid, old]
    assert [h["id"] for h in history.get_history(days=30)] == [new, mid]
    assert [h["id"] for h in history.get_history(days=7)] == [new]
    with pytest.raises(ValidationError):
        history.get_history(days=0)


# ------------------------------------------------------------- favoriler
def test_toggle_favorite_add_and_remove_and_persist():
    assert history.is_favorite(25) is False
    assert history.toggle_favorite(EGG_DISH) is True
    assert history.toggle_favorite(MILK_DISH) is True
    assert history.is_favorite("25") and history.is_favorite(39)
    assert {f["recipe_id"] for f in history.get_favorites()} == {"25", "39"}
    assert history.toggle_favorite(EGG_DISH) is False
    assert [f["recipe_name"] for f in history.get_favorites()] == ["Rice Pudding"]


# ------------------------------------------------------------- analiz
def test_most_cooked_counts_and_orders():
    inventory.add_ingredient("egg", 50, "piece")
    inventory.add_ingredient("tomato", 50, "piece")
    inventory.add_ingredient("milk", 10, "l")
    inventory.add_ingredient("rice", 5, "kg")
    for _ in range(3):
        history.cook_recipe(EGG_DISH, 2)
    history.cook_recipe(MILK_DISH, 2)
    assert history.most_cooked() == [("Eggs with Tomato", 3), ("Rice Pudding", 1)]
    assert history.most_cooked(limit=1) == [("Eggs with Tomato", 3)]


def test_most_cooked_ties_put_most_recently_cooked_first():
    inventory.add_ingredient("egg", 50, "piece")
    inventory.add_ingredient("tomato", 50, "piece")
    inventory.add_ingredient("milk", 10, "l")
    inventory.add_ingredient("rice", 5, "kg")
    egg = history.cook_recipe(EGG_DISH, 2)
    milk = history.cook_recipe(MILK_DISH, 2)
    set_cooked_at(egg, "2026-11-28T10:00:00")
    set_cooked_at(milk, "2026-11-20T10:00:00")
    assert history.most_cooked() == [("Eggs with Tomato", 1), ("Rice Pudding", 1)]
    set_cooked_at(milk, "2026-11-29T10:00:00")
    assert history.most_cooked() == [("Rice Pudding", 1), ("Eggs with Tomato", 1)]


def test_cooks_per_week_fills_empty_weeks_with_zero():
    inventory.add_ingredient("egg", 50, "piece")
    inventory.add_ingredient("tomato", 50, "piece")
    today = date(2026, 11, 29)                                   # pazar; haftanın pazartesisi 23 Kasım
    ids = [history.cook_recipe(EGG_DISH, 2) for _ in range(3)]
    set_cooked_at(ids[0], "2026-11-24T19:00:00")
    set_cooked_at(ids[1], "2026-11-29T12:00:00")
    set_cooked_at(ids[2], "2026-11-03T08:00:00")
    weeks = history.cooks_per_week(4, today=today)
    assert weeks == [("2026-11-02", 1), ("2026-11-09", 0), ("2026-11-16", 0), ("2026-11-23", 2)]
    assert len(history.cooks_per_week(today=today)) == 8
    assert history.cooks_per_week(1, today=date(2026, 12, 7)) == [("2026-12-07", 0)]


def test_preview_with_stock_matches_database_preview():
    today = date.today()
    inventory.add_ingredient("egg", 1, "piece", expiry_date=(today + timedelta(days=1)).isoformat())
    inventory.add_ingredient("egg", 5, "piece", expiry_date=(today - timedelta(days=1)).isoformat())   # geçmiş
    inventory.add_ingredient("tomato", 2, "kg")                                                     # birim uyuşmuyor
    stock = inventory.get_ingredients()
    assert history.preview_with_stock(EGG_DISH, 2, stock) == history.preview_cooking(EGG_DISH, 2)
    assert history.preview_with_stock(EGG_DISH, 2, stock)[0]["envanterde_olan"] == 1


def test_not_deducted_lists_ingredients_of_partial_cooks():
    inventory.add_ingredient("egg", 1, "piece")                    # 2 gerekiyor
    inventory.add_ingredient("tomato", 5, "piece")
    inventory.add_ingredient("milk", 1, "l")                       # tarif ml istiyor: birim çevrilir
    inventory.add_ingredient("rice", 1, "kg")
    partial = history.cook_recipe(EGG_DISH, 2, allow_partial=True)
    full = history.cook_recipe(MILK_DISH, 2)
    items = history.get_history_items([partial, full])
    assert history.not_deducted(EGG_DISH, 2, items[partial]) == ["egg"]
    assert history.not_deducted(MILK_DISH, 2, items[full]) == []    # 0,5 l düşüldü = 500 ml
    assert history.not_deducted(EGG_DISH, 2, []) == ["egg", "tomato"]
    assert history.not_deducted({"id": 1, "name": "Toast", "ingredients": ["bread"]}, 2, []) == []   # miktar yok


def test_get_history_items_sums_rows_per_ingredient():
    today = date.today()
    inventory.add_ingredient("egg", 1, "piece", expiry_date=(today + timedelta(days=1)).isoformat())
    inventory.add_ingredient("egg", 5, "piece", expiry_date=(today + timedelta(days=9)).isoformat())
    inventory.add_ingredient("tomato", 3, "piece")
    cooked = history.cook_recipe(EGG_DISH, 2)                      # yumurta iki satırdan düşülür
    empty = history.cook_recipe(MILK_DISH, 2, allow_partial=True)  # süt ve pirinç yok: hiçbir şey düşülmez
    items = history.get_history_items([cooked, empty])
    assert items[cooked] == [{"name": "egg", "amount": 2, "unit": "piece"},
                             {"name": "tomato", "amount": 1, "unit": "piece"}]
    assert items[empty] == []
    assert history.get_history_items([]) == {}
