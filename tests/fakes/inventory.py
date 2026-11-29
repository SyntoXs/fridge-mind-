"""
Test fixture — Kişi 2'nin ortak API sözleşmesini (V3 §01) taklit eden
bellek içi envanter. Yalnız UI testleri ve geliştirme içindir; finalde
gerçek fridgemind.inventory kullanılır.
"""

from datetime import date

from .models import (
    DuplicatePhotoError,
    ValidationError,
    WASTE_REASONS,
    normalize_name,
    validate_date,
    validate_quantity,
    validate_unit,
)

_ingredients: dict[int, dict] = {}
_events: list[dict] = []
_photos: set[str] = set()   # Kişi 2'nin photo_uploads tablosunun taklidi
_next_ids = {"ingredient": 1, "event": 1}

# Testlerde DB hatası simülasyonu için: True ise get_events istisna atar.
FAIL_GET_EVENTS = False


def reset() -> None:
    global FAIL_GET_EVENTS
    _ingredients.clear()
    _events.clear()
    _photos.clear()
    _next_ids.update(ingredient=1, event=1)
    FAIL_GET_EVENTS = False


def _new_id(kind: str) -> int:
    value = _next_ids[kind]
    _next_ids[kind] += 1
    return value


def _build(name, quantity, unit, expiry_date, source) -> dict:
    return {
        "name": normalize_name(name),
        "quantity": validate_quantity(quantity),
        "unit": validate_unit(unit),
        "expiry_date": validate_date(expiry_date),
        "source": source,
    }


def init_db() -> None:
    return None


def add_ingredient(name, quantity, unit, expiry_date=None, source="manual") -> int:
    item = _build(name, quantity, unit, expiry_date, source)
    new_id = _new_id("ingredient")
    _ingredients[new_id] = {"id": new_id, **item}
    return new_id


def get_ingredients() -> list[dict]:
    return [dict(i) for i in sorted(_ingredients.values(), key=lambda x: x["name"])]


def update_ingredient(ingredient_id, **changes) -> bool:
    allowed = {"name", "quantity", "unit", "expiry_date"}
    if set(changes) - allowed:
        raise ValidationError("Gecersiz guncelleme alani")
    if ingredient_id not in _ingredients:
        return False
    current = _ingredients[ingredient_id]
    merged = {**current, **changes}
    item = _build(merged["name"], merged["quantity"], merged["unit"],
                  merged["expiry_date"], current["source"])
    current.update(item)
    return True


def delete_ingredient(ingredient_id) -> bool:
    return _ingredients.pop(ingredient_id, None) is not None


def _record(ingredient_id, amount, event_type, reason):
    amount = validate_quantity(amount, positive=True)
    item = _ingredients.get(ingredient_id)
    if item is None:
        return None
    if amount > item["quantity"]:
        raise ValidationError("Yetersiz stok")
    item["quantity"] -= amount
    _events.append({
        "id": _new_id("event"),
        "ingredient_id": ingredient_id,
        "ingredient_name": item["name"],
        "event_type": event_type,
        "quantity": amount,
        "unit": item["unit"],
        "event_date": date.today().isoformat(),
        "reason": reason,
    })
    return item


def use_ingredient(ingredient_id, amount) -> bool:
    return _record(ingredient_id, amount, "used", None) is not None


def record_waste(ingredient_id, amount, reason) -> None:
    if reason not in WASTE_REASONS:
        raise ValidationError("Gecersiz israf nedeni")
    if _record(ingredient_id, amount, "wasted", reason) is None:
        raise KeyError(ingredient_id)


def get_events() -> list[dict]:
    if FAIL_GET_EVENTS:
        raise RuntimeError("simulated database failure")
    return [dict(e) for e in _events]


def is_photo_saved(photo_hash: str) -> bool:
    return photo_hash in _photos


def add_confirmed_ingredients(confirmed: list[dict], photo_hash=None) -> list[int]:
    # Atomik: önce fotoğraf özetini ve hepsini doğrula, sonra yaz.
    if photo_hash is not None and photo_hash in _photos:
        raise DuplicatePhotoError("photo already saved")
    items = [
        _build(d["name"], d["quantity"], d["unit"], d.get("expiry_date"), "image")
        for d in confirmed
    ]
    ids = []
    for item in items:
        new_id = _new_id("ingredient")
        _ingredients[new_id] = {"id": new_id, **item}
        ids.append(new_id)
    if photo_hash is not None:
        _photos.add(photo_hash)
    return ids
