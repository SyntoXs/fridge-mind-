"""Ortak veri modelleri ve doğrulama (Kişi 2).

Kişi 1 ve Kişi 3 isim normalleştirme için bu dosyadaki normalize_name'i import eder:
    from .models import normalize_name
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field, asdict
from datetime import date, datetime
from typing import Optional

ALLOWED_UNITS = {"piece", "g", "kg", "ml", "l"}
ALLOWED_SOURCES = {"manual", "image"}
EVENT_TYPES = {"used", "wasted"}
WASTE_REASONS = {"expired", "spoiled", "over_purchase", "leftover", "other"}

# Açık alias sözlüğü (V3 2.5). Genel "sondaki s'yi sil" kuralı YOK:
# asparagus, hummus gibi isimler bozulmaz. Yeni çoğul/eş anlamlı eklemek için
# yalnızca bu sözlüğü güncelleyin; anahtarlar küçük harf olmalı.
ALIASES = {
    # Kişi 1 model sınıfları (apple, banana, tomato, potato, carrot, broccoli, egg, milk, cheese)
    "apples": "apple",
    "bananas": "banana",
    "tomatoes": "tomato",
    "tomatoe": "tomato",          # veri setindeki yazım hatası
    "potatoes": "potato",
    "potatoe": "potato",          # veri setindeki yazım hatası
    "carrots": "carrot",
    "brocoli": "broccoli",        # veri setindeki yazım hatası
    "eggs": "egg",
    "cheeses": "cheese",
    # Kişi 3 tarif malzemeleri (data/recipes.json, 100 tarif / 37 malzeme)
    "beans": "bean",
    "breads": "bread",
    "chickpeas": "chickpea",
    "eggplants": "eggplant",
    "leeks": "leek",
    "lentils": "lentil",
    "mushrooms": "mushroom",
    "onions": "onion",
    "peas": "pea",
    "peppers": "pepper",
    "sausages": "sausage",
    "zucchinis": "zucchini",
    # Genel çoğullar
    "berries": "berry",
    "lemons": "lemon",
    "cucumbers": "cucumber",
}


class ValidationError(ValueError):
    """Geçersiz envanter verisi için kontrollü hata. ValueError alt sınıfıdır."""


class DuplicatePhotoError(ValidationError):
    """Bu fotoğrafın malzemeleri daha önce kaydedildi (photo_uploads tablosu)."""


class InsufficientIngredientsError(ValidationError):
    """Tarif pişirilirken envanterde yetersiz malzeme var (fridgemind/history.py).

    missing: [{"name", "required", "available", "unit"}, ...] — eksik malzemelerin listesi.
    """

    def __init__(self, missing):
        self.missing = list(missing)
        names = ", ".join(m["name"] for m in self.missing)
        super().__init__(f"Envanterde yetersiz malzeme: {names}")


def normalize_name(name) -> str:
    """'  Tomatoes ' -> 'tomato'. Idempotent: iki kez çağırmak aynı sonucu verir."""
    if not isinstance(name, str) or not name.strip():
        raise ValidationError("Malzeme adı boş olamaz.")
    n = " ".join(name.lower().split())
    return ALIASES.get(n, n)


def validate_quantity(value, positive: bool = False) -> float:
    """Sonlu sayı döndürür. Stokta >= 0, işlemde (positive=True) > 0 şartı."""
    try:
        if isinstance(value, bool):
            raise ValueError
        q = float(value)
    except (TypeError, ValueError, OverflowError):
        raise ValidationError(f"Geçersiz miktar: {value!r}")
    if not math.isfinite(q) or q < 0 or (positive and q == 0):
        raise ValidationError(f"Geçersiz miktar: {value!r}")
    return q


def parse_date(value) -> Optional[date]:
    """Yalnızca None, date (datetime hariç) veya tam 'YYYY-MM-DD' string kabul eder."""
    if value is None:
        return None
    if isinstance(value, datetime):
        raise ValidationError("Tarih saat içermemeli; YYYY-MM-DD kullanın.")
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        try:
            d = date.fromisoformat(value)
        except ValueError:
            d = None
        if d is not None and d.isoformat() == value:
            return d
    raise ValidationError(f"Tarih YYYY-MM-DD biçiminde olmalı: {value!r}")


def validate_unit(unit) -> str:
    if unit not in ALLOWED_UNITS:
        raise ValidationError(f"Geçersiz birim {unit!r}. İzin verilenler: {sorted(ALLOWED_UNITS)}")
    return unit


def validate_reason(event_type: str, reason) -> Optional[str]:
    """used için neden None olmalı; wasted için WASTE_REASONS içinden biri zorunlu."""
    if event_type not in EVENT_TYPES:
        raise ValidationError(f"Geçersiz olay türü: {event_type!r}")
    if event_type == "used":
        if reason is not None:
            raise ValidationError("Tüketim (used) olayında neden olmaz.")
        return None
    if reason not in WASTE_REASONS:
        raise ValidationError(f"Geçersiz israf nedeni {reason!r}. İzin verilenler: {sorted(WASTE_REASONS)}")
    return reason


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
        self.quantity = validate_quantity(self.quantity)
        self.unit = validate_unit(self.unit)
        if self.source not in ALLOWED_SOURCES:
            raise ValidationError(f"Geçersiz kaynak {self.source!r}. İzin verilenler: {sorted(ALLOWED_SOURCES)}")
        self.expiry_date = parse_date(self.expiry_date)

    def is_expired(self, today: Optional[date] = None) -> bool:
        today = today or date.today()
        return self.expiry_date is not None and self.expiry_date < today

    def days_left(self, today: Optional[date] = None) -> Optional[int]:
        if self.expiry_date is None:
            return None
        return (self.expiry_date - (today or date.today())).days

    def to_dict(self) -> dict:
        """Ortak Ingredient sözleşmesi (+ created_at ekstra alanı)."""
        d = asdict(self)
        d["expiry_date"] = self.expiry_date.isoformat() if self.expiry_date else None
        return d

    @classmethod
    def from_row(cls, row) -> "Ingredient":
        return cls(id=row["id"], name=row["name"], quantity=row["quantity"], unit=row["unit"],
                   expiry_date=row["expiry_date"], source=row["source"], created_at=row["created_at"])
