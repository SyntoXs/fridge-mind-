"""Envanter modülü (Kişi 2): Inventory sınıfı + UI'nın çağırdığı modül seviyesi adaptörler.

Ortak API (V3 §01) — Kişi 4 yalnızca bunları import eder, SQL çalıştırmaz:
    init_db() -> None
    add_ingredient(name, quantity, unit, expiry_date=None, source="manual") -> int
    get_ingredients() -> list[dict]
    update_ingredient(ingredient_id, **changes) -> bool
    delete_ingredient(ingredient_id) -> bool
    use_ingredient(ingredient_id, amount) -> bool
    record_waste(ingredient_id, amount, reason) -> None
    get_events() -> list[dict]
    add_confirmed_ingredients(confirmed: list[dict], photo_hash=None) -> list[int]
    is_photo_saved(photo_hash) -> bool

Hata davranışı: olmayan ID -> bool fonksiyonlarda False; geçersiz veri -> ValidationError
(ValueError alt sınıfı). record_waste başarısızsa istisna (KeyError / ValidationError).
Aynı fotoğraf (photo_hash) ikinci kez kaydedilirse DuplicatePhotoError (ValidationError alt
sınıfı) ve hiçbir malzeme eklenmez.
"""
from __future__ import annotations

import re
import sqlite3
from contextlib import contextmanager
from datetime import date, datetime, timedelta
from typing import Iterable, Optional

from . import database
from .database import get_connection
from .models import (DuplicatePhotoError, Ingredient, ValidationError, EVENT_TYPES,
                     validate_quantity, validate_reason)

# Adaptörlerin kullandığı veritabanı yolu. Testler bunu geçici bir dosyaya çevirebilir.
DB_PATH = database.DEFAULT_DB_PATH

UPDATABLE_FIELDS = {"name", "quantity", "unit", "expiry_date"}
_EPS = 1e-9
_PHOTO_HASH_RE = re.compile(r"[0-9a-f]{64}")


def validate_photo_hash(photo_hash) -> str:
    """Fotoğrafın parmak izi: dosyanın SHA-256 hash'i, küçük harfli 64 karakter hex."""
    if not isinstance(photo_hash, str) or not _PHOTO_HASH_RE.fullmatch(photo_hash):
        raise ValidationError("Fotoğrafın parmak izi 64 karakterlik SHA-256 hex olmalı.")
    return photo_hash


class Inventory:
    def __init__(self, db_path=None, conn: Optional[sqlite3.Connection] = None):
        """conn verilirse o bağlantı kullanılır (testlerde :memory:). Şema için önce init_db çağrılmalı."""
        self.conn = conn or get_connection(db_path if db_path is not None else DB_PATH)

    # ---------- işlem yardımcısı ----------
    @contextmanager
    def _transaction(self):
        """BEGIN IMMEDIATE ... COMMIT; hata olursa ROLLBACK ve istisna yeniden fırlatılır."""
        self.conn.execute("BEGIN IMMEDIATE")
        try:
            yield
        except BaseException:
            self.conn.execute("ROLLBACK")
            raise
        else:
            self.conn.execute("COMMIT")

    # ---------- CREATE ----------
    def add(self, ingredient: Ingredient) -> Ingredient:
        """Aynı isim+birim+tarih varsa miktarı artırır (yinelenen kayıt oluşturmaz)."""
        with self._transaction():
            return self._add_no_commit(ingredient)

    def add_from_detections(self, confirmed: Iterable[dict],
                            photo_hash: Optional[str] = None) -> list[Ingredient]:
        """Kullanıcının onayladığı fotoğraf sonuçlarını TEK transaction'da kaydeder.
        Her öğede name, quantity, unit zorunlu; expiry_date isteğe bağlı.
        Biri hatalıysa hiçbiri eklenmez.
        photo_hash verilirse fotoğraf daha önce kaydedilmişse DuplicatePhotoError verir;
        başarılı kayıtta parmak izi aynı transaction içinde photo_uploads tablosuna yazılır."""
        if photo_hash is not None:
            photo_hash = validate_photo_hash(photo_hash)
        if isinstance(confirmed, (str, bytes, dict)):
            raise ValidationError("Onaylı malzemeler liste olmalı.")
        items = []
        for i, d in enumerate(confirmed):
            if not isinstance(d, dict):
                raise ValidationError(f"{i}. öğe sözlük olmalı.")
            missing = {"name", "quantity", "unit"} - d.keys()
            if missing:
                raise ValidationError(f"{i}. öğede eksik alan: {sorted(missing)}")
            items.append(Ingredient(name=d["name"], quantity=d["quantity"], unit=d["unit"],
                                    expiry_date=d.get("expiry_date"), source="image"))
        with self._transaction():
            if photo_hash is not None and self._photo_saved(photo_hash):
                raise DuplicatePhotoError("Bu fotoğrafın malzemeleri daha önce kaydedildi.")
            added = [self._add_no_commit(item) for item in items]
            if photo_hash is not None:
                try:
                    self.conn.execute(
                        "INSERT INTO photo_uploads (photo_hash, item_count, saved_at) VALUES (?, ?, ?)",
                        (photo_hash, len(added), datetime.now().isoformat(timespec="seconds")),
                    )
                except sqlite3.IntegrityError as exc:   # aynı anda iki kayıt
                    raise DuplicatePhotoError(
                        "Bu fotoğrafın malzemeleri daha önce kaydedildi.") from exc
            return added

    def is_photo_saved(self, photo_hash: str) -> bool:
        """Bu fotoğrafın malzemeleri daha önce kaydedildi mi?"""
        return self._photo_saved(validate_photo_hash(photo_hash))

    # ---------- READ ----------
    def get(self, ingredient_id: int) -> Ingredient:
        if isinstance(ingredient_id, bool) or not isinstance(ingredient_id, int):
            raise KeyError(f"Malzeme bulunamadı: id={ingredient_id!r}")
        row = self.conn.execute("SELECT * FROM ingredients WHERE id = ?", (ingredient_id,)).fetchone()
        if row is None:
            raise KeyError(f"Malzeme bulunamadı: id={ingredient_id}")
        return Ingredient.from_row(row)

    def list_all(self, include_empty: bool = False) -> list[Ingredient]:
        sql = "SELECT * FROM ingredients"
        if not include_empty:
            sql += " WHERE quantity > 0"
        sql += " ORDER BY expiry_date IS NULL, expiry_date, name, id"
        return [Ingredient.from_row(r) for r in self.conn.execute(sql)]

    def available_names(self, today: Optional[date] = None) -> set[str]:
        """Süresi geçmemiş (bugün dolan dahil) ve miktarı > 0 olan malzeme isimleri."""
        return {i.name for i in self.list_all() if not i.is_expired(today)}

    def expiring_soon(self, days: int = 3, today: Optional[date] = None) -> list[Ingredient]:
        """Süresi GEÇMEMİŞ ama bugün dahil `days` gün içinde dolacak ürünler."""
        today = today or date.today()
        return [i for i in self.list_all()
                if i.expiry_date and today <= i.expiry_date <= today + timedelta(days=days)]

    def expired(self, today: Optional[date] = None) -> list[Ingredient]:
        return [i for i in self.list_all() if i.is_expired(today)]

    def events(self, event_type: Optional[str] = None) -> list[dict]:
        """Ortak Event sözleşmesindeki sözlükler (Kişi 4'ün analizi için)."""
        sql, params = "SELECT * FROM consumption_events", ()
        if event_type is not None:
            if event_type not in EVENT_TYPES:
                raise ValidationError(f"Geçersiz olay türü: {event_type!r}")
            sql, params = sql + " WHERE event_type = ?", (event_type,)
        return [dict(r) for r in self.conn.execute(sql + " ORDER BY event_date, id", params)]

    # ---------- UPDATE ----------
    def update(self, ingredient_id: int, **fields) -> Ingredient:
        """Yalnızca name, quantity, unit, expiry_date güncellenebilir.
        Başka bir kayıtla çakışırsa (aynı isim+birim+tarih) veritabanı değişmez, ValidationError."""
        with self._transaction():
            return self._update_no_commit(ingredient_id, **fields)

    # ---------- DELETE ----------
    def delete(self, ingredient_id: int) -> None:
        """Malzemeyi siler; geçmiş olaylar korunur (ingredient_id NULL olur, isim kalır)."""
        with self._transaction():
            self.get(ingredient_id)               # yoksa KeyError
            self.conn.execute("DELETE FROM ingredients WHERE id = ?", (ingredient_id,))

    # ---------- TÜKETİM / İSRAF ----------
    def consume(self, ingredient_id: int, amount) -> Ingredient:
        return self._record_event(ingredient_id, amount, "used")

    def discard(self, ingredient_id: int, amount, reason: str) -> Ingredient:
        """reason: expired, spoiled, over_purchase, leftover, other."""
        return self._record_event(ingredient_id, amount, "wasted", reason)

    # ---------- iç yardımcılar (commit YAPMAZ; çağıran transaction açar) ----------
    def _add_no_commit(self, ing: Ingredient) -> Ingredient:
        existing = self._find_same(ing)
        if existing:
            return self._update_no_commit(existing.id, quantity=existing.quantity + ing.quantity)
        cur = self.conn.execute(
            "INSERT INTO ingredients (name, quantity, unit, expiry_date, source, created_at) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (ing.name, ing.quantity, ing.unit, ing.to_dict()["expiry_date"], ing.source, ing.created_at),
        )
        ing.id = cur.lastrowid
        return ing

    def _update_no_commit(self, ingredient_id: int, **fields) -> Ingredient:
        extra = set(fields) - UPDATABLE_FIELDS
        if extra:
            raise ValidationError(f"Geçersiz güncelleme alanı: {sorted(extra)}")
        data = self.get(ingredient_id).to_dict()
        data.update(fields)
        updated = Ingredient(**data)             # doğrulama tekrar çalışır
        try:
            self.conn.execute(
                "UPDATE ingredients SET name=?, quantity=?, unit=?, expiry_date=? WHERE id=?",
                (updated.name, updated.quantity, updated.unit,
                 updated.to_dict()["expiry_date"], ingredient_id),
            )
        except sqlite3.IntegrityError as exc:
            raise ValidationError(
                "Aynı isim, birim ve son kullanma tarihine sahip başka bir kayıt var.") from exc
        return updated

    def _record_event(self, ingredient_id: int, amount, event_type: str,
                      reason: Optional[str] = None) -> Ingredient:
        reason = validate_reason(event_type, reason)
        amount = validate_quantity(amount, positive=True)
        with self._transaction():                # stok okuma + azaltma + olay tek işlemde
            item = self.get(ingredient_id)
            if amount > item.quantity + _EPS:
                raise ValidationError(
                    f"Yetersiz stok: {item.quantity:g} {item.unit} {item.name} var, {amount:g} düşülemez.")
            remaining = item.quantity - amount
            if abs(remaining) < _EPS:
                remaining = 0.0
            self.conn.execute("UPDATE ingredients SET quantity = ? WHERE id = ?",
                              (remaining, item.id))
            self.conn.execute(
                "INSERT INTO consumption_events "
                "(ingredient_id, ingredient_name, event_type, quantity, unit, event_date, reason) "
                "VALUES (?, ?, ?, ?, ?, ?, ?)",
                (item.id, item.name, event_type, amount, item.unit,
                 date.today().isoformat(), reason),
            )
        return self.get(ingredient_id)

    def _photo_saved(self, photo_hash: str) -> bool:
        row = self.conn.execute(
            "SELECT 1 FROM photo_uploads WHERE photo_hash = ?", (photo_hash,)).fetchone()
        return row is not None

    def _find_same(self, ing: Ingredient) -> Optional[Ingredient]:
        row = self.conn.execute(
            "SELECT * FROM ingredients WHERE name=? AND unit=? AND IFNULL(expiry_date,'')=?",
            (ing.name, ing.unit, ing.to_dict()["expiry_date"] or ""),
        ).fetchone()
        return Ingredient.from_row(row) if row else None


# =====================================================================
# Modül seviyesi adaptörler (V3 2.1) — her çağrı kendi bağlantısını açıp kapatır.
# =====================================================================
@contextmanager
def open_inventory():
    inv = Inventory(db_path=DB_PATH)
    try:
        yield inv
    finally:
        inv.conn.close()


def init_db() -> None:
    """Uygulama açılışında bir kez çağrılır. Tekrar çağrılması veri silmez."""
    database.init_db(DB_PATH)


def add_ingredient(name, quantity, unit, expiry_date=None, source="manual") -> int:
    with open_inventory() as inv:
        return inv.add(Ingredient(name, quantity, unit, expiry_date, source)).id


def get_ingredients() -> list[dict]:
    with open_inventory() as inv:
        return [i.to_dict() for i in inv.list_all()]


def update_ingredient(ingredient_id, **changes) -> bool:
    with open_inventory() as inv:
        try:
            inv.update(ingredient_id, **changes)
        except KeyError:
            return False
        return True


def delete_ingredient(ingredient_id) -> bool:
    with open_inventory() as inv:
        try:
            inv.delete(ingredient_id)
        except KeyError:
            return False
        return True


def use_ingredient(ingredient_id, amount) -> bool:
    with open_inventory() as inv:
        try:
            inv.consume(ingredient_id, amount)
        except KeyError:
            return False
        return True


def record_waste(ingredient_id, amount, reason) -> None:
    with open_inventory() as inv:
        inv.discard(ingredient_id, amount, reason)


def get_events() -> list[dict]:
    with open_inventory() as inv:
        return inv.events()


def add_confirmed_ingredients(confirmed: list[dict], photo_hash: Optional[str] = None) -> list[int]:
    with open_inventory() as inv:
        return [item.id for item in inv.add_from_detections(confirmed, photo_hash=photo_hash)]


def is_photo_saved(photo_hash: str) -> bool:
    with open_inventory() as inv:
        return inv.is_photo_saved(photo_hash)
