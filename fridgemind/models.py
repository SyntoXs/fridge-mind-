"""Ortak veri modelleri. Diğer modüller bu sınıfları/sözlük biçimlerini kullanır."""
from __future__ import annotations

from dataclasses import dataclass, field, asdict
from datetime import date, datetime
from typing import Optional

ALLOWED_UNITS = {"g", "kg", "ml", "l", "piece"}
ALLOWED_SOURCES = {"manual", "image"}
EVENT_TYPES = {"consumed", "wasted"}


class ValidationError(ValueError):
    """Geçersiz envanter verisi için kontrollü hata."""


def normalize_name(name: str) -> str:
    """'  Tomatoes ' -> 'tomato'. Ekip ortak isim kuralını kesinleştirince burası güncellenir."""
    if not isinstance(name, str) or not name.strip():
        raise ValidationError("Malzeme adı boş olamaz.")
    n = " ".join(name.strip().lower().split())
    if n.endswith("oes"):          # tomatoes -> tomato
        n = n[:-2]
    elif n.endswith("s") and not n.endswith("ss"):
        n = n[:-1]                 # eggs -> egg
    return n


def parse_date(value) -> Optional[date]:
    if value is None or value == "":
        return None
    if isinstance(value, date):
        return value
    try:
        return date.fromisoformat(str(value))
    except ValueError:
        raise ValidationError(f"Tarih YYYY-MM-DD biçiminde olmalı: {value!r}")


@dataclass
class Ingredient:
    name: str
    quantity: float
    unit: str
    expiry_date: Optional[date] = None
    source: str = "manual"
    id: Optional[int] = None
    created_at: str = field(default_factory=lambda: datetime.now().isoformat(timespec="seconds"))

    def __post_init__(self):
        self.name = normalize_name(self.name)
        try:
            self.quantity = float(self.quantity)
        except (TypeError, ValueError):
            raise ValidationError(f"Miktar sayı olmalı: {self.quantity!r}")
        if self.quantity < 0:
            raise ValidationError("Miktar negatif olamaz.")
        if self.unit not in ALLOWED_UNITS:
            raise ValidationError(f"Geçersiz birim {self.unit!r}. İzin verilenler: {sorted(ALLOWED_UNITS)}")
        if self.source not in ALLOWED_SOURCES:
            raise ValidationError(f"Geçersiz kaynak {self.source!r}.")
        self.expiry_date = parse_date(self.expiry_date)

    def is_expired(self, today: Optional[date] = None) -> bool:
        today = today or date.today()
        return self.expiry_date is not None and self.expiry_date < today

    def days_left(self, today: Optional[date] = None) -> Optional[int]:
        if self.expiry_date is None:
            return None
        return (self.expiry_date - (today or date.today())).days

    def to_dict(self) -> dict:
        """Kişi 3 ve Kişi 4'e verilecek ortak biçim."""
        d = asdict(self)
        d["expiry_date"] = self.expiry_date.isoformat() if self.expiry_date else None
        return d

    @classmethod
    def from_row(cls, row) -> "Ingredient":
        return cls(id=row["id"], name=row["name"], quantity=row["quantity"], unit=row["unit"],
                   expiry_date=row["expiry_date"], source=row["source"], created_at=row["created_at"])
