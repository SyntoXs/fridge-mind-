import pytest
from fridgemind.image_recognition import detect_ingredients


def test_missing_image():
    with pytest.raises(FileNotFoundError):
        detect_ingredients("olmayan_fotograf.jpg")

def test_unsupported_format():
    with pytest.raises(ValueError, match="Unsupported image format"):
        detect_ingredients("belge.pdf")


def test_corrupted_image():
    with open("bozuk_test.jpg", "w") as file:
        file.write("Bu bir fotograf degil")

    with pytest.raises(ValueError, match="not a valid image"):
        detect_ingredients("bozuk_test.jpg")

def test_valid_image():
    results = detect_ingredients("test_images/fridge_test.png")

    assert isinstance(results, list)
    assert len(results) > 0

    for item in results:
        assert "name" in item
        assert "confidence" in item
        assert 0.0 <= item["confidence"] <= 1.0
        assert item["source"] == "image"
        assert "bbox" in item

        assert all(
            key in item["bbox"]
            for key in ("x1", "y1", "x2", "y2")
        )