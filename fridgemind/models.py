"""
models.py — Ortak veri modelleri ve doğrulama yardımcıları.
Kişi 2 sorumluluğu ama entegrasyon için burada tutuyoruz.
"""

from datetime import datetime


VALID_UNITS = {"piece", "g", "kg", "ml", "l"}


def validate_quantity(quantity) -> float:
    """Miktar negatif olamaz."""
    q = float(quantity or 0.0)
    if q < 0:
        raise ValueError(f"Miktar negatif olamaz: {q}")
    return q


def validate_unit(unit: str) -> str:
    """Birim geçerli olmalı."""
    u = (unit or "piece").strip().lower()
    if u not in VALID_UNITS:
        raise ValueError(f"Geçersiz birim: {u}. Geçerli birimler: {VALID_UNITS}")
    return u


def validate_expiry_date(date_str) -> str | None:
    """Tarih YYYY-MM-DD formatında olmalı veya None."""
    if not date_str:
        return None
    try:
        datetime.strptime(str(date_str), "%Y-%m-%d")
        return str(date_str)
    except ValueError:
        raise ValueError(f"Geçersiz tarih formatı: {date_str}. Beklenen: YYYY-MM-DD")


def validate_name(name: str) -> str:
    """Malzeme adı boş olamaz, küçük harfe çevrilir."""
    n = (name or "").strip().lower()
    if not n:
        raise ValueError("Malzeme adı boş olamaz.")
    return n