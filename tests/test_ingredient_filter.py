from fridgemind.ingredient_filter import filter_ingredients


# 1. Mevcut filtreleme testi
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


# 2. Bos liste testi
def test_empty_ingredients():
    results = filter_ingredients([])

    assert results["ingredients"] == []
    assert results["unsupported"] == []


# 3. Desteklenen dokuz sinifin testi
def test_all_supported_ingredients():
    names = [
        "apple", "banana", "tomato",
        "potato", "carrot", "broccoli",
        "egg", "milk", "cheese"
    ]

    detected_objects = []

    for name in names:
        detected_objects.append({
            "name": name,
            "confidence": 0.90,
            "source": "image"
        })

    results = filter_ingredients(detected_objects)

    assert len(results["ingredients"]) == 9
    assert results["unsupported"] == []


# 4. Tum malzemelerin desteklenmemesi
def test_all_unsupported_ingredients():
    detected_objects = [
        {"name": "flour", "confidence": 0.90},
        {"name": "chocolate", "confidence": 0.85}
    ]

    results = filter_ingredients(detected_objects)

    assert results["ingredients"] == []
    assert len(results["unsupported"]) == 2


# 5. Desteklenmeyen malzemenin elenmesi
def test_unsupported_ingredient_excluded():
    detected_objects = [
        {"name": "apple", "confidence": 0.90},
        {"name": "flour", "confidence": 0.85}
    ]

    results = filter_ingredients(detected_objects)

    assert len(results["ingredients"]) == 1
    assert results["ingredients"][0]["name"] == "apple"
    assert results["unsupported"][0]["name"] == "flour"


# 6. Malzeme bilgilerinin korunmasi
def test_ingredient_data_preserved():
    detected_objects = [
        {
            "name": "milk",
            "confidence": 0.95,
            "source": "image",
            "detected_count": 3
        }
    ]

    results = filter_ingredients(detected_objects)

    ingredient = results["ingredients"][0]

    assert ingredient["name"] == "milk"
    assert ingredient["confidence"] == 0.95
    assert ingredient["source"] == "image"
    assert ingredient["detected_count"] == 3