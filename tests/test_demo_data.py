"""Sunum demo veritabanı (fridgemind/demo_data.py, scripts/demo.py) testleri — 4. kişi."""
import sqlite3
from datetime import date

import pytest

from fridgemind import database, demo_data, history, inventory, preferences

TODAY = date(2026, 12, 4)


@pytest.fixture
def demo_db(tmp_path):
    saved = (inventory.DB_PATH, history.DB_PATH, preferences.DB_PATH)
    path = demo_data.build_demo_database(tmp_path / "demo.db", today=TODAY)
    yield path
    inventory.DB_PATH, history.DB_PATH, preferences.DB_PATH = saved


def test_build_does_not_change_module_paths_and_refuses_real_db(tmp_path):
    before = (inventory.DB_PATH, history.DB_PATH, preferences.DB_PATH)
    demo_data.build_demo_database(tmp_path / "demo.db", today=TODAY)
    assert (inventory.DB_PATH, history.DB_PATH, preferences.DB_PATH) == before
    with pytest.raises(ValueError):
        demo_data.build_demo_database(database.DEFAULT_DB_PATH, today=TODAY)


def test_demo_inventory_has_expiring_expired_and_fresh_items(demo_db):
    demo_data.use_database(demo_db)
    items = inventory.get_ingredients()
    assert len(items) == len(demo_data.DEMO_INVENTORY)              # pişirmeler bugünkü stoğu azaltmadı
    days = [(date.fromisoformat(i["expiry_date"]) - TODAY).days for i in items if i["expiry_date"]]
    assert sum(1 for d in days if 0 <= d <= 3) >= 3 and sum(1 for d in days if d < 0) == 2
    assert {i["unit"] for i in items} >= {"piece", "g", "kg", "l"}


def test_demo_events_and_cooking_are_spread_over_past_weeks(demo_db):
    conn = sqlite3.connect(demo_db)
    dates = [date.fromisoformat(r[0]) for r in conn.execute("SELECT event_date FROM consumption_events")]
    kinds = {r[0] for r in conn.execute("SELECT event_type FROM consumption_events")}
    reasons = {r[0] for r in conn.execute("SELECT reason FROM consumption_events WHERE reason IS NOT NULL")}
    cooked = [r[0] for r in conn.execute("SELECT cooked_at FROM cooking_history ORDER BY cooked_at")]
    conn.close()
    assert kinds == {"used", "wasted"} and reasons == {"expired", "spoiled", "leftover"}
    assert max(dates) == TODAY and (TODAY - min(dates)).days >= 30 and all(d <= TODAY for d in dates)
    assert len(cooked) == len(demo_data.DEMO_COOKS) and cooked[-1].startswith("2026-12-03")
    demo_data.use_database(demo_db)
    assert history.most_cooked(1)[0][0] == "Menemen" and len(history.get_favorites()) == 3
    for entry in history.get_history():                             # geçmişte eksik pişirme yok
        assert history.get_history_items([entry["id"]])[entry["id"]]


def test_rebuild_starts_fresh(tmp_path):
    path = demo_data.build_demo_database(tmp_path / "demo.db", today=TODAY)
    demo_data.build_demo_database(path, today=TODAY)
    conn = sqlite3.connect(path)
    assert conn.execute("SELECT COUNT(*) FROM cooking_history").fetchone()[0] == len(demo_data.DEMO_COOKS)
    conn.close()


def test_demo_script_builds_and_starts_streamlit_with_demo_db(tmp_path, monkeypatch):
    import importlib.util
    from pathlib import Path
    spec = importlib.util.spec_from_file_location(
        "demo_script", Path(__file__).resolve().parent.parent / "scripts" / "demo.py")
    script = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(script)
    monkeypatch.setattr(demo_data, "DEMO_DB_PATH", tmp_path / "demo.db")
    calls = {}
    monkeypatch.setattr(script.subprocess, "call",
                        lambda cmd, cwd, env: calls.update(cmd=cmd, env=env) or 0)
    assert script.main(["--port", "8599"]) == 0
    assert (tmp_path / "demo.db").exists()
    assert calls["env"][demo_data.ENV_VAR] == str(tmp_path / "demo.db")
    assert calls["cmd"][-2:] == ["--server.port", "8599"] and "streamlit" in calls["cmd"]
