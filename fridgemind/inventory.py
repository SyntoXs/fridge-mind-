"""Envanter modülü: CRUD, doğrulama, fotoğraf sonuçlarının aktarımı, tüketim/israf kayıtları."""
from __future__ import annotations

import sqlite3
from datetime import date, datetime, timedelta
from typing import Iterable, Optional

from .database import get_connection, DEFAULT_DB_PATH
from .models import Ingredient, ValidationError, EVENT_TYPES, normalize_name


class Inventory:
    def __init__(self, db_path=DEFAULT_DB_PATH, conn: Optional[sqlite3.Connection] = None):
        self.conn = conn or get_connection(db_path)

    # ---------- CREATE ----------
    def add(self, ingredient: Ingredient) -> Ingredient:
        """Aynı isim+birim+tarih varsa miktarı artırır (yinelenen kayıt oluşturmaz)."""
        existing = self._find_same(ingredient)
        if existing:
            existing.quantity += ingredient.quantity
            return self.update(existing.id, quantity=existing.quantity)
        cur = self.conn.execute(
            "INSERT INTO ingredients (name, quantity, unit, expiry_date, source, created_at) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (ingredient.name, ingredient.quantity, ingredient.unit,
             ingredient.to_dict()["expiry_date"], ingredient.source, ingredient.created_at),
        )
        self.conn.commit()
        ingredient.id = cur.lastrowid
        return ingredient

    def add_from_detections(self, confirmed: Iterable[dict]) -> list[Ingredient]:
        """Kişi 1 + Kişi 4 akışı: kullanıcının onayladığı ve miktar/birim/tarih tamamladığı tespitler.
        Beklenen öğe: {"name": "tomato", "quantity": 3, "unit": "piece", "expiry_date": "2026-11-20"}"""
        added = []
        for d in confirmed:
            added.append(self.add(Ingredient(
                name=d["name"], quantity=d.get("quantity", 1), unit=d.get("unit", "piece"),
                expiry_date=d.get("expiry_date"), source="image")))
        return added

    # ---------- READ ----------
    def get(self, ingredient_id: int) -> Ingredient:
        row = self.conn.execute("SELECT * FROM ingredients WHERE id = ?", (ingredient_id,)).fetchone()
        if row is None:
            raise KeyError(f"Malzeme bulunamadı: id={ingredient_id}")
        return Ingredient.from_row(row)

    def list_all(self, include_empty: bool = False) -> list[Ingredient]:
        sql = "SELECT * FROM ingredients"
        if not include_empty:
            sql += " WHERE quantity > 0"
        sql += " ORDER BY expiry_date IS NULL, expiry_date, name"
        return [Ingredient.from_row(r) for r in self.conn.execute(sql)]

    def available_names(self) -> set[str]:
        """Kişi 3'ün tarif motoru için: süresi geçmemiş ve miktarı > 0 olan malzeme isimleri."""
        return {i.name for i in self.list_all() if not i.is_expired()}

    def expiring_soon(self, days: int = 3, today: Optional[date] = None) -> list[Ingredient]:
        """Süresi henüz GEÇMEMİŞ ama `days` gün içinde dolacak ürünler."""
        today = today or date.today()
        return [i for i in self.list_all()
                if i.expiry_date and today <= i.expiry_date <= today + timedelta(days=days)]

    def expired(self, today: Optional[date] = None) -> list[Ingredient]:
        return [i for i in self.list_all() if i.is_expired(today)]

    # ---------- UPDATE ----------
    def update(self, ingredient_id: int, **fields) -> Ingredient:
        current = self.get(ingredient_id)
        data = current.to_dict()
        data.update(fields)
        updated = Ingredient(**data)          # doğrulama tekrar çalışır
        self.conn.execute(
            "UPDATE ingredients SET name=?, quantity=?, unit=?, expiry_date=? WHERE id=?",
            (updated.name, updated.quantity, updated.unit, updated.to_dict()["expiry_date"], ingredient_id),
        )
        self.conn.commit()
        return updated

    # ---------- DELETE ----------
    def delete(self, ingredient_id: int) -> None:
        self.get(ingredient_id)               # yoksa KeyError
        self.conn.execute("DELETE FROM ingredients WHERE id = ?", (ingredient_id,))
        self.conn.commit()

    # ---------- TÜKETİM / İSRAF ----------
    def consume(self, ingredient_id: int, amount: float) -> Ingredient:
        return self._record_event(ingredient_id, amount, "consumed")

    def discard(self, ingredient_id: int, amount: Optional[float] = None) -> Ingredient:
        """amount verilmezse kalan miktarın tamamı atılmış sayılır."""
        if amount is None:
            amount = self.get(ingredient_id).quantity
        return self._record_event(ingredient_id, amount, "wasted")

    def events(self, event_type: Optional[str] = None) -> list[dict]:
        """Kişi 4'ün analiz modülü için ham olay kayıtları."""
        sql, params = "SELECT * FROM events", ()
        if event_type:
            sql, params = sql + " WHERE event_type = ?", (event_type,)
        return [dict(r) for r in self.conn.execute(sql + " ORDER BY created_at", params)]

    # ---------- yardımcılar ----------
    def _record_event(self, ingredient_id: int, amount: float, event_type: str) -> Ingredient:
        assert event_type in EVENT_TYPES
        item = self.get(ingredient_id)
        if amount is None or amount <= 0:
            raise ValidationError("Miktar pozitif olmalı.")
        if amount > item.quantity:
            raise ValidationError(
                f"Envanterde {item.quantity} {item.unit} {item.name} var; {amount} düşülemez.")
        with self.conn:                       # iki yazma tek işlemde (atomik)
            self.conn.execute(
                "INSERT INTO events (ingredient_id, name, quantity, unit, event_type, created_at) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (item.id, item.name, amount, item.unit, event_type,
                 datetime.now().isoformat(timespec="seconds")),
            )
            self.conn.execute("UPDATE ingredients SET quantity = quantity - ? WHERE id = ?",
                              (amount, item.id))
        return self.get(ingredient_id)

    def _find_same(self, ing: Ingredient) -> Optional[Ingredient]:
        row = self.conn.execute(
            "SELECT * FROM ingredients WHERE name=? AND unit=? AND IFNULL(expiry_date,'')=?",
            (ing.name, ing.unit, ing.to_dict()["expiry_date"] or ""),
        ).fetchone()
        return Ingredient.from_row(row) if row else None
