import pytest
from PIL import Image

import fridgemind.image_recognition as recognition
from fridgemind.image_recognition import detect_ingredients


# Yardimci fonksiyon
def create_detection(name, confidence, x1, y1, x2, y2):
    return {
        "name": name,
        "confidence": confidence,
        "source": "image",
        "bbox": {
            "x1": x1,
            "y1": y1,
            "x2": x2,
            "y2": y2
        }
    }


# 1. Olmayan fotograf testi
def test_missing_image(tmp_path):
    image_path = tmp_path / "olmayan_fotograf.jpg"

    with pytest.raises(FileNotFoundError):
        detect_ingredients(str(image_path))


# 2. Desteklenmeyen format testi
def test_unsupported_format():
    with pytest.raises(ValueError, match="Unsupported image format"):
        detect_ingredients("belge.pdf")


# 3. Bozuk fotograf testi
def test_corrupted_image(tmp_path):
    image_path = tmp_path / "bozuk_test.jpg"

    image_path.write_text("Bu bir fotograf degil")

    with pytest.raises(ValueError, match="not a valid image"):
        detect_ingredients(str(image_path))


# 4. Gecerli fotograf ve gercek model testi
def test_valid_image():
    results = detect_ingredients("test_images/fridge_test.png")

    assert isinstance(results, list)
    assert len(results) > 0

    for item in results:
        assert "name" in item
        assert "confidence" in item
        assert "detected_count" in item
        assert "detections" in item

        assert item["source"] == "image"
        assert item["detected_count"] > 0
        assert "quantity" not in item

        if item["confidence"] is not None:
            assert 0.0 <= item["confidence"] <= 1.0

        assert len(item["detections"]) == item["detected_count"]

        for detection in item["detections"]:
            assert "bbox" in detection

            assert all(
                key in detection["bbox"]
                for key in ("x1", "y1", "x2", "y2")
            )


# 5. Bos tespit testi
def test_empty_detection(monkeypatch):
    monkeypatch.setattr(
        recognition,
        "_detect_raw",
        lambda image_path: []
    )

    results = detect_ingredients("test.jpg")

    assert results == []


# 6. Tekrarli nesnelerin gruplanmasi
def test_grouped_detection(monkeypatch):
    detections = [
        create_detection("apple", 0.90, 0, 0, 10, 10),
        create_detection("apple", 0.80, 0, 0, 10, 10),
        create_detection("apple", 0.85, 20, 20, 30, 30)
    ]

    monkeypatch.setattr(
        recognition,
        "_detect_raw",
        lambda image_path: detections
    )

    results = detect_ingredients("test.jpg")

    assert len(results) == 1
    assert results[0]["name"] == "apple"
    assert results[0]["detected_count"] == 2


# 7. Desteklenmeyen nesnenin elenmesi
def test_unsupported_detection(monkeypatch):
    detections = [
        create_detection("apple", 0.90, 0, 0, 10, 10),
        create_detection("flour", 0.85, 20, 20, 30, 30)
    ]

    monkeypatch.setattr(
        recognition,
        "_detect_raw",
        lambda image_path: detections
    )

    results = detect_ingredients("test.jpg")

    assert len(results) == 1
    assert results[0]["name"] == "apple"


# 8. Tum nesnelerin desteklenmemesi
def test_all_unsupported_detections(monkeypatch):
    detections = [
        create_detection("flour", 0.90, 0, 0, 10, 10)
    ]

    monkeypatch.setattr(
        recognition,
        "_detect_raw",
        lambda image_path: detections
    )

    results = detect_ingredients("test.jpg")

    assert results == []


# 9. Model dosyasinin bulunamamasi
def test_missing_model(monkeypatch, tmp_path):
    recognition.load_model.cache_clear()

    monkeypatch.setattr(
        recognition,
        "__file__",
        str(tmp_path / "image_recognition.py")
    )

    try:
        with pytest.raises(FileNotFoundError, match="Model file not found"):
            recognition.load_model()
    finally:
        recognition.load_model.cache_clear()


# 10. Modelin tekrar yuklenmemesi
def test_model_cache():
    recognition.load_model.cache_clear()

    try:
        model1 = recognition.load_model()
        model2 = recognition.load_model()

        assert model1 is model2
        assert recognition.load_model.cache_info().misses == 1
        assert recognition.load_model.cache_info().hits == 1

    finally:
        recognition.load_model.cache_clear()
def test_normalize_detected_name(monkeypatch):
    import fridgemind.image_recognition as recognition

    raw = [
        {
            "name": "  Tomatoes  ",
            "confidence": 0.90,
            "source": "image",
            "bbox": {
                "x1": 0,
                "y1": 0,
                "x2": 100,
                "y2": 100
            }
        }
    ]

    monkeypatch.setattr(
        recognition, "_detect_raw", lambda path: raw
    )

    result = recognition.detect_ingredients("dummy.jpg")

    assert len(result) == 1
    assert result[0]["name"] == "tomato"
    assert result[0]["detected_count"] == 1
def test_normalized_names_grouped(monkeypatch):
    import fridgemind.image_recognition as recognition

    raw = [
        {
            "name": "Tomatoes",
            "confidence": 0.90,
            "source": "image",
            "bbox": {
                "x1": 0,
                "y1": 0,
                "x2": 100,
                "y2": 100
            }
        },
        {
            "name": "tomato",
            "confidence": 0.80,
            "source": "image",
            "bbox": {
                "x1": 200,
                "y1": 200,
                "x2": 300,
                "y2": 300
            }
        }
    ]

    monkeypatch.setattr(
        recognition, "_detect_raw", lambda path: raw
    )

    result = recognition.detect_ingredients("dummy.jpg")

    assert len(result) == 1
    assert result[0]["name"] == "tomato"
    assert result[0]["detected_count"] == 2
def test_normalized_unsupported_name(monkeypatch):
    import fridgemind.image_recognition as recognition

    raw = [
        {
            "name": "  Flour  ",
            "confidence": 0.95,
            "source": "image",
            "bbox": {
                "x1": 0,
                "y1": 0,
                "x2": 100,
                "y2": 100
            }
        }
    ]

    monkeypatch.setattr(
        recognition, "_detect_raw", lambda path: raw
    )

    result = recognition.detect_ingredients("dummy.jpg")

    assert result == []

# 14. Hata turleri: arayuz dogru mesaji gosterebilsin diye ayri siniflar
def test_error_classes_keep_old_base_classes():
    assert issubclass(recognition.InvalidImageError, ValueError)
    assert issubclass(recognition.UnsupportedImageFormatError, recognition.InvalidImageError)
    assert issubclass(recognition.ModelNotFoundError, FileNotFoundError)


def test_corrupted_image_raises_invalid_image_error(tmp_path):
    image_path = tmp_path / "bozuk.jpg"
    image_path.write_text("Bu bir fotograf degil")

    with pytest.raises(recognition.InvalidImageError):
        detect_ingredients(str(image_path))


def test_unsupported_format_raises_specific_error():
    with pytest.raises(recognition.UnsupportedImageFormatError):
        detect_ingredients("belge.pdf")


def test_missing_model_raises_model_not_found_error(monkeypatch, tmp_path):
    recognition.load_model.cache_clear()
    monkeypatch.setattr(recognition, "__file__", str(tmp_path / "image_recognition.py"))
    try:
        with pytest.raises(recognition.ModelNotFoundError):
            recognition.load_model()
    finally:
        recognition.load_model.cache_clear()
