from fridgemind.ingredient_filter import filter_ingredients


def test_filter_supported_and_unsupported_ingredients():
    detected_objects = [
        {"name": "apple", "confidence": 0.95, "source": "image"},
        {"name": "banana", "confidence": 0.90, "source": "image"},
        {"name": "bottle", "confidence": 0.85, "source": "image"},
        {"name": "carrot", "confidence": 0.88, "source": "image"}
    ]

    results = filter_ingredients(detected_objects)

    supported_names = [
        item["name"] for item in results["ingredients"]
    ]

    unsupported_names = [
        item["name"] for item in results["unsupported"]
    ]

    assert "apple" in supported_names
    assert "banana" in supported_names
    assert "carrot" in supported_names

    assert "bottle" in unsupported_names