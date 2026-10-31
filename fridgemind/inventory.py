"""
inventory.py — Envanter CRUD işlemleri.
Kişi 2 sorumluluğu.
"""

from datetime import date
from fridgemind.database import get_db_connection, init_db
from fridgemind.models import (
    validate_name,
    validate_quantity,
    validate_unit,
    validate_expiry_date,
)


def add_ingredient(
    name: str,
    quantity: float,
    unit: str,
    expiry_date: str | None = None,
    source: str = "manual",
) -> int:
    """
    Yeni malzeme ekler. Eklenen kaydın id değerini döndürür.
    """
    name = validate_name(name)
    quantity = validate_quantity(quantity)
    unit = validate_unit(unit)
    expiry_date = validate_expiry_date(expiry_date)

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO ingredients (name, quantity, unit, expiry_date, source)
        VALUES (?, ?, ?, ?, ?)
        """,
        (name, quantity, unit, expiry_date, source),
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return new_id


def get_ingredients() -> list[dict]:
    """Tüm malzemeleri listeler."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM ingredients ORDER BY name")
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]


def update_ingredient(ingredient_id: int, **changes) -> bool:
    """
    Belirli bir malzemeyi günceller.
    changes sözlüğünde: quantity, unit, expiry_date, name olabilir.
    """
    if not changes:
        return False

    allowed = {"name", "quantity", "unit", "expiry_date"}
    if not set(changes.keys()).issubset(allowed):
        raise ValueError(f"İzin verilmeyen alanlar: {set(changes.keys()) - allowed}")

    # Doğrulama
    if "name" in changes:
        changes["name"] = validate_name(changes["name"])
    if "quantity" in changes:
        changes["quantity"] = validate_quantity(changes["quantity"])
    if "unit" in changes:
        changes["unit"] = validate_unit(changes["unit"])
    if "expiry_date" in changes:
        changes["expiry_date"] = validate_expiry_date(changes["expiry_date"])

    set_clause = ", ".join(f"{k} = ?" for k in changes)
    values = list(changes.values()) + [ingredient_id]

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        f"UPDATE ingredients SET {set_clause} WHERE id = ?",
        values,
    )
    conn.commit()
    updated = cursor.rowcount > 0
    conn.close()
    return updated


def delete_ingredient(ingredient_id: int) -> bool:
    """Malzemeyi siler. Başarılıysa True döndürür."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM ingredients WHERE id = ?", (ingredient_id,))
    conn.commit()
    deleted = cursor.rowcount > 0
    conn.close()
    return deleted


def use_ingredient(ingredient_id: int, amount: float) -> bool:
    """
    Malzeme miktarından 'amount' kadar düşer.
    Tüketim olayını consumption_events tablosuna kaydeder.
    Stok negatife düşerse işlem yapmaz, False döndürür.
    """
    amount = validate_quantity(amount)
    if amount <= 0:
        return False

    conn = get_db_connection()
    cursor = conn.cursor()

    # Mevcut miktarı oku
    cursor.execute("SELECT * FROM ingredients WHERE id = ?", (ingredient_id,))
    row = cursor.fetchone()
    if not row:
        conn.close()
        return False

    ing = dict(row)
    if ing["quantity"] < amount:
        conn.close()
        return False  # Yeterli stok yok

    # Miktarı düş
    new_qty = ing["quantity"] - amount
    cursor.execute(
        "UPDATE ingredients SET quantity = ? WHERE id = ?",
        (new_qty, ingredient_id),
    )

    # Tüketim olayını kaydet
    cursor.execute(
        """
        INSERT INTO consumption_events
        (ingredient_id, ingredient_name, event_type, quantity, unit, event_date, reason)
        VALUES (?, ?, 'used', ?, ?, ?, NULL)
        """,
        (ingredient_id, ing["name"], amount, ing["unit"], date.today().isoformat()),
    )

    conn.commit()
    conn.close()
    return True


def record_waste(ingredient_id: int, amount: float, reason: str) -> bool:
    """
    Atılan miktarı consumption_events tablosuna kaydeder.
    Envanterden de düşer.
    """
    amount = validate_quantity(amount)
    if amount <= 0:
        return False

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM ingredients WHERE id = ?", (ingredient_id,))
    row = cursor.fetchone()
    if not row:
        conn.close()
        return False

    ing = dict(row)

    # Envanterden düş (stok kontrolü yap)
    if ing["quantity"] < amount:
        # Tüm stok israf olarak kaydedilsin
        amount = ing["quantity"]

    new_qty = ing["quantity"] - amount
    cursor.execute(
        "UPDATE ingredients SET quantity = ? WHERE id = ?",
        (new_qty, ingredient_id),
    )

    # İsraf olayını kaydet
    cursor.execute(
        """
        INSERT INTO consumption_events
        (ingredient_id, ingredient_name, event_type, quantity, unit, event_date, reason)
        VALUES (?, ?, 'wasted', ?, ?, ?, ?)
        """,
        (ingredient_id, ing["name"], amount, ing["unit"], date.today().isoformat(), reason),
    )

    conn.commit()
    conn.close()
    return True