
from pathlib import Path
from PIL import Image, UnidentifiedImageError
from ultralytics import YOLO


def detect_ingredients(image_path: str) -> list[dict]:
    image_file = Path(image_path)

    # Check supported image formats
    if image_file.suffix.lower() not in [".jpg", ".jpeg", ".png", ".webp"]:
        raise ValueError("Unsupported image format.")

    # Check if the image file exists
    if not image_file.exists():
        raise FileNotFoundError(
            f"Image file not found: {image_path}"
        )

    # Check if the file is a valid image
    try:
        with Image.open(image_file) as image:
            image.verify()
    except (UnidentifiedImageError, OSError):
        raise ValueError("The selected file is not a valid image.")

    # Locate the trained model
    model_path = (
        Path(__file__).resolve().parent
        / "models"
        / "fridgemind_best.pt"
    )

    # Check if the model file exists
    if not model_path.is_file():
        raise FileNotFoundError(
            f"Model file not found: {model_path}"
        )

    model = YOLO(str(model_path))

    # Detect ingredients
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
