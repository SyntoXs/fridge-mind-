import unittest
from datetime import date, timedelta

from fridgemind.database import get_connection
from fridgemind.inventory import Inventory
from fridgemind.models import Ingredient, ValidationError, normalize_name

TODAY = date.today()


class TestModels(unittest.TestCase):
    def test_name_normalization(self):
        self.assertEqual(normalize_name("  Tomatoes "), "tomato")
        self.assertEqual(normalize_name("EGGS"), "egg")

    def test_negative_quantity_rejected(self):
        with self.assertRaises(ValidationError):
            Ingredient("milk", -1, "l")

    def test_bad_unit_and_date_rejected(self):
        with self.assertRaises(ValidationError):
            Ingredient("milk", 1, "bardak")
        with self.assertRaises(ValidationError):
            Ingredient("milk", 1, "l", expiry_date="20.11.2026")


class TestInventory(unittest.TestCase):
    def setUp(self):
        self.inv = Inventory(conn=get_connection(":memory:"))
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

    def test_consume_below_zero_rejected(self):
        milk = self.inv.add(Ingredient("milk", 1, "l"))
        with self.assertRaises(ValidationError):
            self.inv.consume(milk.id, 2)
        self.assertEqual(self.inv.get(milk.id).quantity, 1)   # değişmemiş olmalı
        self.assertEqual(self.inv.events(), [])

    def test_consume_and_discard_logged(self):
        milk = self.inv.add(Ingredient("milk", 2, "l"))
        self.inv.consume(milk.id, 0.5)
        self.inv.discard(milk.id)
        self.assertEqual(self.inv.get(milk.id).quantity, 0)
        self.assertEqual([e["event_type"] for e in self.inv.events()], ["consumed", "wasted"])

    def test_expired_not_mixed_with_expiring(self):
        self.inv.add(Ingredient("yogurt", 1, "piece", expiry_date=TODAY - timedelta(days=1)))
        self.inv.add(Ingredient("cheese", 1, "piece", expiry_date=TODAY + timedelta(days=2)))
        self.assertEqual([i.name for i in self.inv.expiring_soon(3)], ["cheese"])
        self.assertEqual([i.name for i in self.inv.expired()], ["yogurt"])
        self.assertEqual(self.inv.available_names(), {"cheese"})

    def test_add_from_detections(self):
        added = self.inv.add_from_detections([
            {"name": "tomato", "quantity": 3, "unit": "piece", "expiry_date": None},
            {"name": "pepper"},
        ])
        self.assertTrue(all(i.source == "image" for i in added))
        self.assertEqual(self.inv.available_names(), {"tomato", "pepper"})

    def test_empty_inventory(self):
        self.assertEqual(self.inv.list_all(), [])
        self.assertEqual(self.inv.available_names(), set())


if __name__ == "__main__":
    unittest.main()
