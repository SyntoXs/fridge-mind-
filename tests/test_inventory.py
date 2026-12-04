"""Envanter modülü testleri (Kişi 2) — V3 sözleşmesi. unittest ve pytest ile çalışır."""
import math
import sqlite3
import tempfile
import unittest
from datetime import date, datetime, timedelta
from pathlib import Path

from fridgemind import database, inventory
from fridgemind.database import get_connection, init_db
from fridgemind.inventory import Inventory
from fridgemind.models import (ALIASES, DuplicatePhotoError, Ingredient, ValidationError,
                               normalize_name, parse_date, validate_quantity)

TODAY = date.today()


def memory_inventory():
    conn = get_connection(":memory:")
    init_db(conn=conn)
    return Inventory(conn=conn)


# ---------------------------------------------------------------- modeller
class TestNormalizeName(unittest.TestCase):
    def test_aliases(self):
        self.assertEqual(normalize_name("  Tomatoes "), "tomato")
        self.assertEqual(normalize_name("EGGS"), "egg")
        self.assertEqual(normalize_name("berries"), "berry")

    def test_no_suffix_stripping(self):
        for word in ("asparagus", "hummus", "swiss cheese", "molasses"):
            self.assertEqual(normalize_name(word), word)

    def test_idempotent_and_whitespace(self):
        self.assertEqual(normalize_name(normalize_name("Tomatoes")), "tomato")
        self.assertEqual(normalize_name("  Bell   PEPPER "), "bell pepper")

    # Kişi 1 modelinin 9 sınıfı ve Kişi 3'ün data/recipes.json'daki 37 malzemesi (100 tarif)
    MODEL_CLASSES = ["apple", "banana", "tomato", "potato", "carrot", "broccoli",
                     "egg", "milk", "cheese"]
    RECIPE_INGREDIENTS = [
        "apple", "banana", "bean", "beef", "bread", "broccoli", "bulgur", "butter", "cabbage",
        "carrot", "cheese", "chicken", "chickpea", "cream", "cucumber", "egg", "eggplant", "fish",
        "flour", "garlic", "leek", "lemon", "lentil", "milk", "mushroom", "onion", "pasta", "pea",
        "pepper", "potato", "rice", "sausage", "spinach", "sugar", "tomato", "yogurt", "zucchini"]

    def test_canonical_names_unchanged(self):
        for name in self.MODEL_CLASSES + self.RECIPE_INGREDIENTS:
            self.assertEqual(normalize_name(name), name)

    def test_plurals_and_typos_map_to_canonical(self):
        cases = {"Mushrooms": "mushroom", "LENTILS": "lentil", "Tomatoe": "tomato",
                 "potatoe": "potato", "Brocoli": "broccoli", "Onions": "onion",
                 "Cheeses": "cheese", "Apples": "apple", "Chickpeas": "chickpea",
                 "peas": "pea", "Zucchinis": "zucchini", "Sausages": "sausage"}
        for raw, expected in cases.items():
            self.assertEqual(normalize_name(raw), expected, raw)

    def test_alias_table_is_consistent(self):
        for key, value in ALIASES.items():
            self.assertEqual(key, " ".join(key.lower().split()), f"anahtar normalize değil: {key!r}")
            self.assertNotIn(value, ALIASES, f"zincirleme alias: {key!r} -> {value!r}")
            self.assertEqual(normalize_name(value), value)

    def test_empty_rejected(self):
        for bad in ("", "   ", None, 5):
            with self.assertRaises(ValidationError):
                normalize_name(bad)


class TestValidateQuantity(unittest.TestCase):
    def test_rejects_bad_values(self):
        for bad in (float("nan"), float("inf"), -float("inf"), -1, "abc", None, True, False, "nan"):
            with self.assertRaises(ValidationError, msg=repr(bad)):
                validate_quantity(bad)

    def test_positive_flag(self):
        self.assertEqual(validate_quantity(0), 0.0)
        with self.assertRaises(ValidationError):
            validate_quantity(0, positive=True)
        self.assertEqual(validate_quantity("2.5", positive=True), 2.5)


class TestParseDate(unittest.TestCase):
    def test_accepts(self):
        self.assertIsNone(parse_date(None))
        self.assertEqual(parse_date("2026-12-01"), date(2026, 12, 1))
        self.assertEqual(parse_date(date(2026, 12, 1)), date(2026, 12, 1))

    def test_rejects(self):
        for bad in ("20260201", "2026-02-30", "", "01.12.2026", "2026-12-01T10:00",
                    datetime(2026, 12, 1, 10, 0), 20261201):
            with self.assertRaises(ValidationError, msg=repr(bad)):
                parse_date(bad)


class TestIngredientModel(unittest.TestCase):
    def test_invalid_fields(self):
        with self.assertRaises(ValidationError):
            Ingredient("milk", -1, "l")
        with self.assertRaises(ValidationError):
            Ingredient("milk", 1, "liter")          # eski örnek; artık 'l'
        with self.assertRaises(ValidationError):
            Ingredient("milk", 1, "l", source="camera")
        with self.assertRaises(ValidationError):
            Ingredient("milk", float("nan"), "l")

    def test_to_dict_contract(self):
        d = Ingredient("Tomatoes", 3, "piece", "2026-12-01", "image").to_dict()
        for key in ("id", "name", "quantity", "unit", "expiry_date", "source"):
            self.assertIn(key, d)
        self.assertEqual(d["name"], "tomato")
        self.assertEqual(d["expiry_date"], "2026-12-01")
        self.assertIsInstance(d["quantity"], float)


# ---------------------------------------------------------------- envanter sınıfı
class TestInventoryCrud(unittest.TestCase):
    def setUp(self):
        self.inv = memory_inventory()
        self.addCleanup(self.inv.conn.close)

    def test_crud(self):
        egg = self.inv.add(Ingredient("egg", 6, "piece"))
        self.assertEqual(self.inv.get(egg.id).quantity, 6)
        self.inv.update(egg.id, quantity=10)
        self.assertEqual(self.inv.get(egg.id).quantity, 10)
        self.inv.delete(egg.id)
        with self.assertRaises(KeyError):
            self.inv.get(egg.id)

    def test_duplicate_merges_quantity(self):
        a = self.inv.add(Ingredient("egg", 6, "piece"))
        self.inv.add(Ingredient("Eggs", 4, "piece"))
        self.assertEqual(len(self.inv.list_all()), 1)
        self.assertEqual(self.inv.get(a.id).quantity, 10)

    def test_different_expiry_is_separate_record(self):
        self.inv.add(Ingredient("milk", 1, "l", "2026-12-01"))
        self.inv.add(Ingredient("milk", 1, "l", "2026-12-05"))
        self.assertEqual(len(self.inv.list_all()), 2)

    def test_source_saved(self):
        a = self.inv.add(Ingredient("flour", 500, "g"))
        self.assertEqual(self.inv.get(a.id).source, "manual")

    def test_update_whitelist(self):
        a = self.inv.add(Ingredient("egg", 6, "piece"))
        for bad in ({"id": 99}, {"source": "image"}, {"created_at": "x"}):
            with self.assertRaises(ValidationError):
                self.inv.update(a.id, **bad)
        self.assertEqual(self.inv.get(a.id).to_dict()["id"], a.id)

    def test_update_invalid_value_rejected(self):
        a = self.inv.add(Ingredient("egg", 6, "piece"))
        with self.assertRaises(ValidationError):
            self.inv.update(a.id, quantity=float("inf"))
        with self.assertRaises(ValidationError):
            self.inv.update(a.id, expiry_date="2026-02-30")
        self.assertEqual(self.inv.get(a.id).quantity, 6)

    def test_update_unique_conflict_leaves_db_unchanged(self):
        self.inv.add(Ingredient("milk", 1, "l", "2026-12-01"))
        b = self.inv.add(Ingredient("milk", 2, "l", "2026-12-05"))
        with self.assertRaises(ValidationError):
            self.inv.update(b.id, expiry_date="2026-12-01")
        self.assertEqual(self.inv.get(b.id).to_dict()["expiry_date"], "2026-12-05")
        # bağlantı hâlâ kullanılabilir (açık transaction kalmadı)
        self.assertFalse(self.inv.conn.in_transaction)
        self.inv.add(Ingredient("egg", 1, "piece"))

    def test_empty_inventory(self):
        self.assertEqual(self.inv.list_all(), [])
        self.assertEqual(self.inv.available_names(), set())
        self.assertEqual(self.inv.events(), [])


class TestDates(unittest.TestCase):
    def setUp(self):
        self.inv = memory_inventory()
        self.addCleanup(self.inv.conn.close)

    def test_expired_not_mixed_with_expiring(self):
        self.inv.add(Ingredient("yogurt", 1, "piece", TODAY - timedelta(days=1)))
        self.inv.add(Ingredient("milk", 1, "l", TODAY))                      # bugün dahil
        self.inv.add(Ingredient("cheese", 1, "piece", TODAY + timedelta(days=3)))
        self.inv.add(Ingredient("butter", 1, "piece", TODAY + timedelta(days=4)))
        self.inv.add(Ingredient("flour", 1, "kg"))                           # tarih yok
        self.assertEqual({i.name for i in self.inv.expiring_soon(3)}, {"milk", "cheese"})
        self.assertEqual([i.name for i in self.inv.expired()], ["yogurt"])
        self.assertEqual(self.inv.available_names(), {"milk", "cheese", "butter", "flour"})


class TestEvents(unittest.TestCase):
    def setUp(self):
        self.inv = memory_inventory()
        self.addCleanup(self.inv.conn.close)

    def test_use_10_eggs_minus_3(self):
        egg = self.inv.add(Ingredient("egg", 10, "piece"))
        self.assertEqual(self.inv.consume(egg.id, 3).quantity, 7)
        ev = self.inv.events()
        self.assertEqual(len(ev), 1)
        self.assertEqual(ev[0]["event_type"], "used")
        self.assertEqual(ev[0]["quantity"], 3)
        self.assertIsNone(ev[0]["reason"])
        with self.assertRaises(ValidationError):
            self.inv.consume(egg.id, 8)
        self.assertEqual(self.inv.get(egg.id).quantity, 7)
        self.assertEqual(len(self.inv.events()), 1)

    def test_waste_milk_with_reason(self):
        milk = self.inv.add(Ingredient("milk", 2, "l"))
        self.assertEqual(self.inv.discard(milk.id, 0.5, "expired").quantity, 1.5)
        ev = self.inv.events("wasted")[0]
        self.assertEqual((ev["reason"], ev["quantity"], ev["unit"]), ("expired", 0.5, "l"))

    def test_event_contract_fields(self):
        egg = self.inv.add(Ingredient("egg", 10, "piece"))
        self.inv.consume(egg.id, 1)
        ev = self.inv.events()[0]
        self.assertEqual(set(ev), {"id", "ingredient_id", "ingredient_name", "event_type",
                                   "quantity", "unit", "event_date", "reason"})
        self.assertEqual(ev["event_date"], TODAY.isoformat())
        self.assertEqual(ev["ingredient_name"], "egg")

    def test_invalid_reason_and_amount(self):
        milk = self.inv.add(Ingredient("milk", 2, "l"))
        for bad_reason in (None, "", "bilmiyorum"):
            with self.assertRaises(ValidationError):
                self.inv.discard(milk.id, 0.5, bad_reason)
        for bad_amount in (0, -1, float("nan"), float("inf"), "abc", True):
            with self.assertRaises(ValidationError):
                self.inv.consume(milk.id, bad_amount)
        self.assertEqual(self.inv.get(milk.id).quantity, 2)
        self.assertEqual(self.inv.events(), [])

    def test_use_all_float_leaves_zero(self):
        milk = self.inv.add(Ingredient("milk", 0.3, "l"))
        self.inv.consume(milk.id, 0.1)
        self.inv.consume(milk.id, 0.2)
        self.assertEqual(self.inv.get(milk.id).quantity, 0)
        self.assertEqual(self.inv.list_all(), [])          # sıfır stok listede görünmez

    def test_event_write_failure_rolls_back_stock(self):
        egg = self.inv.add(Ingredient("egg", 10, "piece"))
        self.inv.conn.execute(
            "CREATE TRIGGER fail_event BEFORE INSERT ON consumption_events "
            "BEGIN SELECT RAISE(ABORT, 'test hatasi'); END")
        with self.assertRaises(sqlite3.Error):
            self.inv.consume(egg.id, 3)
        self.assertEqual(self.inv.get(egg.id).quantity, 10)
        self.assertFalse(self.inv.conn.in_transaction)

    def test_delete_keeps_history(self):
        egg = self.inv.add(Ingredient("egg", 10, "piece"))
        self.inv.consume(egg.id, 3)
        self.inv.delete(egg.id)
        ev = self.inv.events()
        self.assertEqual(len(ev), 1)
        self.assertIsNone(ev[0]["ingredient_id"])
        self.assertEqual(ev[0]["ingredient_name"], "egg")


class TestBatchAdd(unittest.TestCase):
    def setUp(self):
        self.inv = memory_inventory()
        self.addCleanup(self.inv.conn.close)

    def test_add_from_detections(self):
        added = self.inv.add_from_detections([
            {"name": "Tomatoes", "quantity": 2, "unit": "piece", "expiry_date": None},
            {"name": "milk", "quantity": 1, "unit": "l", "expiry_date": "2026-12-01"},
        ])
        self.assertTrue(all(i.source == "image" for i in added))
        self.assertEqual({i.name for i in self.inv.list_all()}, {"tomato", "milk"})

    def test_quantity_and_unit_required(self):
        with self.assertRaises(ValidationError):
            self.inv.add_from_detections([{"name": "pepper"}])
        with self.assertRaises(ValidationError):
            self.inv.add_from_detections([{"name": "milk", "quantity": 1}])
        self.assertEqual(self.inv.list_all(), [])

    def test_second_bad_item_adds_nothing(self):
        with self.assertRaises(ValidationError):
            self.inv.add_from_detections([
                {"name": "tomato", "quantity": 2, "unit": "piece"},
                {"name": "milk", "quantity": float("nan"), "unit": "l"},
            ])
        self.assertEqual(self.inv.list_all(include_empty=True), [])

    def test_db_error_mid_batch_rolls_back(self):
        self.inv.conn.execute(
            "CREATE TRIGGER fail_milk BEFORE INSERT ON ingredients WHEN NEW.name = 'milk' "
            "BEGIN SELECT RAISE(ABORT, 'test hatasi'); END")
        with self.assertRaises(sqlite3.Error):
            self.inv.add_from_detections([
                {"name": "tomato", "quantity": 2, "unit": "piece"},
                {"name": "milk", "quantity": 1, "unit": "l"},
            ])
        self.assertEqual(self.inv.list_all(include_empty=True), [])


# ---------------------------------------------------------------- fotoğrafın parmak izi
PHOTO_A = "a" * 64
PHOTO_B = "b" * 64
ITEMS = [{"name": "egg", "quantity": 4, "unit": "piece"},
         {"name": "milk", "quantity": 1.5, "unit": "l"}]


class TestPhotoUploads(unittest.TestCase):
    def setUp(self):
        self.inv = memory_inventory()
        self.addCleanup(self.inv.conn.close)

    def test_hash_saved_with_items(self):
        self.assertFalse(self.inv.is_photo_saved(PHOTO_A))
        self.inv.add_from_detections(ITEMS, photo_hash=PHOTO_A)
        self.assertTrue(self.inv.is_photo_saved(PHOTO_A))
        self.assertFalse(self.inv.is_photo_saved(PHOTO_B))
        row = self.inv.conn.execute("SELECT item_count FROM photo_uploads").fetchone()
        self.assertEqual(row[0], 2)

    def test_same_photo_twice_adds_nothing(self):
        self.inv.add_from_detections(ITEMS, photo_hash=PHOTO_A)
        with self.assertRaises(DuplicatePhotoError):
            self.inv.add_from_detections(ITEMS, photo_hash=PHOTO_A)
        stock = {(i.name, i.quantity) for i in self.inv.list_all()}
        self.assertEqual(stock, {("egg", 4.0), ("milk", 1.5)})   # miktarlar iki katına çıkmadı

    def test_duplicate_error_is_validation_error(self):
        self.assertTrue(issubclass(DuplicatePhotoError, ValidationError))
        self.assertTrue(issubclass(DuplicatePhotoError, ValueError))

    def test_failed_batch_does_not_record_hash(self):
        with self.assertRaises(ValidationError):
            self.inv.add_from_detections(
                [{"name": "egg", "quantity": 4, "unit": "piece"},
                 {"name": "milk", "quantity": float("nan"), "unit": "l"}], photo_hash=PHOTO_A)
        self.assertFalse(self.inv.is_photo_saved(PHOTO_A))
        self.inv.add_from_detections(ITEMS, photo_hash=PHOTO_A)  # düzeltilip tekrar kaydedilebilir
        self.assertTrue(self.inv.is_photo_saved(PHOTO_A))

    def test_db_error_mid_batch_does_not_record_hash(self):
        self.inv.conn.execute(
            "CREATE TRIGGER fail_milk BEFORE INSERT ON ingredients WHEN NEW.name = 'milk' "
            "BEGIN SELECT RAISE(ABORT, 'test hatasi'); END")
        with self.assertRaises(sqlite3.Error):
            self.inv.add_from_detections(ITEMS, photo_hash=PHOTO_A)
        self.assertFalse(self.inv.is_photo_saved(PHOTO_A))
        self.assertEqual(self.inv.list_all(include_empty=True), [])

    def test_without_hash_behaves_as_before(self):
        self.inv.add_from_detections(ITEMS)
        self.inv.add_from_detections(ITEMS)
        self.assertEqual({i.name: i.quantity for i in self.inv.list_all()}, {"egg": 8.0, "milk": 3.0})
        self.assertEqual(self.inv.conn.execute("SELECT COUNT(*) FROM photo_uploads").fetchone()[0], 0)

    def test_invalid_hash_rejected(self):
        for bad in ("", "abc", "A" * 64, "g" * 64, 123, None):
            with self.subTest(bad=bad), self.assertRaises(ValidationError):
                self.inv.is_photo_saved(bad)
        with self.assertRaises(ValidationError):
            self.inv.add_from_detections(ITEMS, photo_hash="kısa")
        self.assertEqual(self.inv.list_all(), [])


# ---------------------------------------------------------------- migration
class TestMigration(unittest.TestCase):
    LEGACY_SCHEMA = """
        CREATE TABLE ingredients (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL,
            quantity REAL NOT NULL, unit TEXT NOT NULL, expiry_date TEXT,
            source TEXT NOT NULL DEFAULT 'manual', created_at TEXT NOT NULL);
        CREATE TABLE events (id INTEGER PRIMARY KEY AUTOINCREMENT, ingredient_id INTEGER,
            name TEXT NOT NULL, quantity REAL NOT NULL, unit TEXT NOT NULL,
            event_type TEXT NOT NULL, created_at TEXT NOT NULL);
        INSERT INTO ingredients VALUES (1, 'egg', 7, 'piece', NULL, 'manual', '2026-11-01T10:00:00');
        INSERT INTO events VALUES (1, 1, 'egg', 3, 'piece', 'consumed', '2026-11-02T09:15:00');
        INSERT INTO events VALUES (2, 1, 'egg', 1, 'piece', 'wasted', '2026-11-03T20:00:00');
    """

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.db = Path(self.tmp.name) / "old.db"
        conn = sqlite3.connect(self.db)
        conn.executescript(self.LEGACY_SCHEMA)
        conn.close()

    def test_migrates_once_with_backup(self):
        init_db(self.db)
        init_db(self.db)                                    # ikinci kez: çift kayıt yok
        inv = Inventory(db_path=self.db)
        self.addCleanup(inv.conn.close)
        ev = inv.events()
        self.assertEqual(len(ev), 2)
        self.assertEqual([e["event_type"] for e in ev], ["used", "wasted"])
        self.assertEqual(ev[0]["event_date"], "2026-11-02")
        self.assertIsNone(ev[1]["reason"])                  # uydurma neden yok
        self.assertEqual(sum(e["quantity"] for e in ev), 4)
        self.assertEqual(inv.get(1).quantity, 7)            # stok korunur
        self.assertEqual(len(list(Path(self.tmp.name).glob("old.db.bak-*"))), 1)
        tables = {r[0] for r in inv.conn.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        self.assertNotIn("events", tables)
        self.assertIn("events_legacy_backup", tables)


# ---------------------------------------------------------------- adaptörler (UI API'si)
class TestAdapters(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self._old_path = inventory.DB_PATH
        inventory.DB_PATH = Path(self.tmp.name) / "fridgemind.db"
        self.addCleanup(setattr, inventory, "DB_PATH", self._old_path)
        inventory.init_db()

    def test_return_types(self):
        iid = inventory.add_ingredient("Tomatoes", 3, "piece")
        self.assertIsInstance(iid, int)
        items = inventory.get_ingredients()
        self.assertIsInstance(items, list)
        self.assertEqual(items[0]["name"], "tomato")
        self.assertIsNone(items[0]["expiry_date"])
        self.assertIs(inventory.update_ingredient(iid, quantity=5), True)
        self.assertIs(inventory.use_ingredient(iid, 2), True)
        self.assertIsNone(inventory.record_waste(iid, 1, "spoiled"))
        self.assertEqual([e["event_type"] for e in inventory.get_events()], ["used", "wasted"])
        self.assertIs(inventory.delete_ingredient(iid), True)
        self.assertEqual(inventory.get_ingredients(), [])

    def test_missing_id_returns_false(self):
        self.assertIs(inventory.update_ingredient(999, quantity=1), False)
        self.assertIs(inventory.delete_ingredient(999), False)
        self.assertIs(inventory.use_ingredient(999, 1), False)
        with self.assertRaises(KeyError):
            inventory.record_waste(999, 1, "expired")

    def test_invalid_data_raises(self):
        iid = inventory.add_ingredient("egg", 10, "piece")
        with self.assertRaises(ValidationError):
            inventory.update_ingredient(iid, id=5)
        with self.assertRaises(ValidationError):
            inventory.use_ingredient(iid, 11)
        with self.assertRaises(ValueError):                 # UI ValueError yakalayabilir
            inventory.record_waste(iid, 1, "bilinmiyor")
        with self.assertRaises(ValidationError):
            inventory.add_ingredient("", 1, "piece")

    def test_add_confirmed_ingredients(self):
        ids = inventory.add_confirmed_ingredients([
            {"name": "tomato", "quantity": 2, "unit": "piece", "expiry_date": None},
            {"name": "milk", "quantity": 1, "unit": "l", "expiry_date": "2026-12-01"},
        ])
        self.assertEqual(len(ids), 2)
        self.assertTrue(all(isinstance(i, int) for i in ids))
        self.assertEqual({i["source"] for i in inventory.get_ingredients()}, {"image"})

    def test_photo_hash_across_connections(self):
        """Her adaptör çağrısı yeni bağlantı açar: farklı oturumları temsil eder."""
        self.assertIs(inventory.is_photo_saved(PHOTO_A), False)
        inventory.add_confirmed_ingredients(ITEMS, photo_hash=PHOTO_A)
        self.assertIs(inventory.is_photo_saved(PHOTO_A), True)
        with self.assertRaises(DuplicatePhotoError):
            inventory.add_confirmed_ingredients(ITEMS, photo_hash=PHOTO_A)
        self.assertEqual(len(inventory.get_ingredients()), 2)

    def test_existing_db_gets_photo_table(self):
        """photo_uploads tablosu olmayan eski veritabanı init_db ile tabloyu alır, veri kalır."""
        with inventory.open_inventory() as inv:
            inv.conn.execute("DROP TABLE photo_uploads")
        iid = inventory.add_ingredient("egg", 2, "piece")
        inventory.init_db()
        self.assertIs(inventory.is_photo_saved(PHOTO_A), False)
        self.assertEqual([i["id"] for i in inventory.get_ingredients()], [iid])

    def test_init_twice_keeps_data_and_calls_share_db(self):
        inventory.add_ingredient("egg", 6, "piece")
        inventory.init_db()
        self.assertEqual(len(inventory.get_ingredients()), 1)

    def test_empty_db(self):
        self.assertEqual(inventory.get_ingredients(), [])
        self.assertEqual(inventory.get_events(), [])

    def test_get_connection_does_not_create_schema(self):
        conn = database.get_connection(Path(self.tmp.name) / "bos.db")
        self.addCleanup(conn.close)
        tables = conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
        self.assertEqual(tables, [])


if __name__ == "__main__":
    unittest.main()
