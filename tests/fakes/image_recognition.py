"""
Test fixture — Kişi 1'in detect_ingredients(image_path) -> list[dict]
sözleşmesini taklit eder. Gerçek tespit DEĞİLDİR; yalnız UI testleri içindir.
"""

DETECTIONS = [
    {"name": "tomato", "confidence": 0.85, "source": "image", "detected_count": 3},
    {"name": "milk", "confidence": 0.62, "source": "image", "detected_count": 1},
]

class InvalidImageError(ValueError):
    """Kişi 1'in hata sınıfının taklidi."""


class UnsupportedImageFormatError(InvalidImageError):
    """Kişi 1'in hata sınıfının taklidi."""


class ModelNotFoundError(FileNotFoundError):
    """Kişi 1'in hata sınıfının taklidi."""


# Testlerde istisna simülasyonu (ör. FileNotFoundError: model yok).
RAISE: Exception | None = None
CALLS: list[str] = []


def reset() -> None:
    global RAISE
    RAISE = None
    CALLS.clear()


def detect_ingredients(image_path: str) -> list[dict]:
    CALLS.append(image_path)
    if RAISE is not None:
        raise RAISE
    return [dict(d) for d in DETECTIONS]
