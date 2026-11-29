from pathlib import Path
from functools import lru_cache
from threading import Lock
from PIL import Image, UnidentifiedImageError

from .ingredient_counter import group_ingredients, is_valid_bbox
from .ingredient_filter import filter_ingredients
from .models import normalize_name

_model_lock = Lock()


# Arayüzün hata türüne göre doğru mesajı gösterebilmesi için ayrı hata sınıfları.
# Mevcut ValueError / FileNotFoundError sınıflarının alt sınıflarıdır; onları
# yakalayan kod ve testler aynen çalışır.
class InvalidImageError(ValueError):
    """Seçilen dosya geçerli bir resim değil (bozuk veya resim olmayan dosya)."""


class UnsupportedImageFormatError(InvalidImageError):
    """Dosya uzantısı desteklenmiyor (yalnız jpg, jpeg, png, webp)."""


class ModelNotFoundError(FileNotFoundError):
    """Model ağırlık dosyası (weights/fridgemind_best.pt) bulunamadı."""


@lru_cache(maxsize=1)
def load_model():

    from ultralytics import YOLO

    model_path = (
        Path(__file__).resolve().parent
        / "weights"
        / "fridgemind_best.pt"
    )

    if not model_path.is_file():
        raise ModelNotFoundError(
            f"Model file not found: {model_path}"
        )

    return YOLO(str(model_path))


def _detect_raw(image_path: str) -> list[dict]:
    image_file = Path(image_path)

    # Check supported image formats
    if image_file.suffix.lower() not in [".jpg", ".jpeg", ".png", ".webp"]:
        raise UnsupportedImageFormatError("Unsupported image format.")

    # Check if the image file exists
    if not image_file.is_file():
        raise FileNotFoundError(
            f"Image file not found: {image_path}"
        )

    # Check if the file is a valid image
    try:
        with Image.open(image_file) as image:
            image.verify()

        with Image.open(image_file) as image:
            image.load()

    except (UnidentifiedImageError, OSError):
        raise InvalidImageError("The selected file is not a valid image.")

    # Load model and detect ingredients
    with _model_lock:

        model = load_model()

        results = model.predict(
            source=str(image_file),
            imgsz=416,
            conf=0.25,
            device="cpu",
            verbose=False
    )

    detected_items = []

    for result in results:
        for box in result.boxes:
            class_id = int(box.cls[0])
            name = model.names[class_id]
            confidence = float(box.conf[0])

            x1, y1, x2, y2 = box.xyxy[0].tolist()

            bbox = {
                "x1": x1,
                "y1": y1,
                "x2": x2,
                "y2": y2
                }

            if not is_valid_bbox(bbox):
                continue

            detected_items.append({
                "name": name,
                "confidence": confidence,
                "source": "image",
                "bbox": bbox
            })

            detected_items.append({
                "name": name,
                "confidence": confidence,
                "source": "image",
                "bbox": {
                    "x1": x1,
                    "y1": y1,
                    "x2": x2,
                    "y2": y2
                }
            })

    return detected_items

def detect_ingredients(image_path: str) -> list[dict]:
    raw = _detect_raw(image_path)

    for item in raw:
        item["name"] = normalize_name(item["name"])

    grouped = group_ingredients(raw)
    filtered = filter_ingredients(grouped)

    return filtered["ingredients"]
