"""
Test fixture — Kişi 2'nin fridgemind.models sözleşmesinin küçük bir kopyası.
Finalde kullanılmaz; gerçek dosya Kişi 2'ye aittir.
"""

import math
from datetime import date

VALID_UNITS = {"piece", "g", "kg", "ml", "l"}
WASTE_REASONS = {"expired", "spoiled", "over_purchase", "leftover", "other"}


class ValidationError(ValueError):
    """Geçersiz veri."""


class InsufficientIngredientsError(ValidationError):
    def __init__(self, missing):
        self.missing = list(missing)
        super().__init__("Envanterde yetersiz malzeme")


class DuplicatePhotoError(ValidationError):
    """Bu fotoğrafın malzemeleri daha önce kaydedildi."""


def normalize_name(name):
    if not isinstance(name, str) or not name.strip():
        raise ValidationError("Malzeme adi bos olamaz")
    return " ".join(name.lower().split())


def validate_quantity(value, positive=False):
    try:
        if isinstance(value, bool):
            raise ValueError()
        q = float(value)
    except (TypeError, ValueError, OverflowError):
        raise ValidationError("Gecersiz miktar")
    if not math.isfinite(q) or q < 0 or (positive and q == 0):
        raise ValidationError("Gecersiz miktar")
    return q


def validate_unit(unit):
    if unit not in VALID_UNITS:
        raise ValidationError(f"Gecersiz birim: {unit}")
    return unit


def validate_date(value):
    if value is None:
        return None
    if not isinstance(value, str) or not value:
        raise ValidationError("Gecersiz tarih")
    try:
        parsed = date.fromisoformat(value)
    except ValueError:
        raise ValidationError("Gecersiz tarih")
    if parsed.isoformat() != value:
        raise ValidationError("Gecersiz tarih")
    return value
