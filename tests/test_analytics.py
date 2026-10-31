"""analytics modülü testleri"""

import pytest
from datetime import date, timedelta

from fridgemind.analytics import (
    get_expiring_soon,
    summarize_consumption,
    summarize_waste,
    get_top_wasted_ingredients,
)


TODAY = date.today().isoformat()


# --- get_expiring_soon ---
def test_expiring_soon_returns_empty_for_empty_list():
    assert get_expiring_soon([], TODAY) == []


def test_expiring_soon_ignores_none_expiry():
    ings = [{"name": "egg", "expiry_date": None}]
    assert get_expiring_soon(ings, TODAY, days=3) == []


def test_expiring_soon_catches_near_expiry():
    from datetime import timedelta
    soon = (date.today() + timedelta(days=2)).isoformat()
    ings = [{"name": "milk", "expiry_date": soon}]
    result = get_expiring_soon(ings, TODAY, days=3)
    assert len(result) == 1
    assert result[0]["name"] == "milk"


def test_expiring_soon_ignores_far_expiry():
    far = (date.today() + timedelta(days=30)).isoformat()
    ings = [{"name": "cheese", "expiry_date": far}]
    assert get_expiring_soon(ings, TODAY, days=3) == []


# --- summarize_consumption ---
def test_summarize_consumption_empty():
    assert summarize_consumption([])["total_events"] == 0


def test_summarize_consumption_counts_used_only():
    events = [
        {"event_type": "used", "ingredient_name": "egg", "quantity": 2, "unit": "piece"},
        {"event_type": "wasted", "ingredient_name": "egg", "quantity": 1, "unit": "piece"},
    ]
    s = summarize_consumption(events)
    assert s["total_events"] == 1
    assert s["total_by_ingredient"]["egg"] == 2.0


# --- summarize_waste ---
def test_summarize_waste_empty():
    assert summarize_waste([])["total_events"] == 0


def test_summarize_waste_groups_by_reason():
    events = [
        {"event_type": "wasted", "ingredient_name": "milk", "quantity": 1, "unit": "l", "reason": "expired"},
        {"event_type": "wasted", "ingredient_name": "bread", "quantity": 1, "unit": "piece", "reason": "expired"},
        {"event_type": "wasted", "ingredient_name": "cheese", "quantity": 1, "unit": "g", "reason": "moldy"},
    ]
    s = summarize_waste(events)
    assert s["total_events"] == 3
    assert s["by_reason"]["expired"] == 2


# --- get_top_wasted_ingredients ---
def test_top_wasted_empty():
    assert get_top_wasted_ingredients([]) == []


def test_top_wasted_ranking():
    events = [
        {"event_type": "wasted", "ingredient_name": "milk", "quantity": 3, "unit": "l"},
        {"event_type": "wasted", "ingredient_name": "egg", "quantity": 5, "unit": "piece"},
        {"event_type": "wasted", "ingredient_name": "bread", "quantity": 1, "unit": "piece"},
    ]
    top = get_top_wasted_ingredients(events, limit=2)
    assert len(top) == 2
    assert top[0]["ingredient_name"] == "egg"
    assert top[1]["ingredient_name"] == "milk"