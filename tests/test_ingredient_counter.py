from fridgemind.ingredient_counter import (
    calculate_iou,
    remove_duplicate_detections,
    group_ingredients,
    is_valid_bbox
)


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


# 1. Eski IoU testi
def test_calculate_iou():
    box1 = {"x1": 0, "y1": 0, "x2": 100, "y2": 100}
    box2 = {"x1": 50, "y1": 50, "x2": 150, "y2": 150}

    result = calculate_iou(box1, box2)

    assert round(result, 5) == 0.14286


# 2. Eski tekrar tespit testi
def test_remove_duplicate_detections():
    detected_items = [
        create_detection("apple", 0.90, 0, 0, 100, 100),
        create_detection("apple", 0.80, 5, 5, 105, 105),
        create_detection("banana", 0.85, 200, 200, 300, 300)
    ]

    results = remove_duplicate_detections(detected_items)

    assert len(results) == 2
    assert results[0]["name"] == "apple"
    assert results[0]["confidence"] == 0.90
    assert results[1]["name"] == "banana"


# 3. Güncellenmiş eski gruplama testi
def test_group_ingredients():
    detected_items = [
        create_detection("apple", 0.90, 0, 0, 100, 100),
        create_detection("apple", 0.85, 150, 150, 250, 250),
        create_detection("banana", 0.95, 300, 300, 400, 400)
    ]

    results = group_ingredients(detected_items)

    assert len(results) == 2

    apple = next(item for item in results if item["name"] == "apple")
    banana = next(item for item in results if item["name"] == "banana")

    assert apple["detected_count"] == 2
    assert banana["detected_count"] == 1
    assert apple["source"] == "image"
    assert len(apple["detections"]) == 2


# 4. Boş liste testi
def test_empty_detections():
    assert group_ingredients([]) == []


# 5. Geçerli bbox testi
def test_valid_bbox():
    box = {"x1": 0, "y1": 0, "x2": 10, "y2": 10}

    assert is_valid_bbox(box) is True


# 6. Geçersiz bbox testi
def test_invalid_bbox():
    box = {"x1": 10, "y1": 0, "x2": 5, "y2": 10}

    assert is_valid_bbox(box) is False


# 7. Sonsuz koordinat testi
def test_infinite_bbox():
    box = {"x1": 0, "y1": 0, "x2": float("inf"), "y2": 10}

    assert is_valid_bbox(box) is False


# 8. Aynı kutuların IoU testi
def test_same_box_iou():
    box = {"x1": 0, "y1": 0, "x2": 10, "y2": 10}

    assert calculate_iou(box, box) == 1.0


# 9. Ayrı kutuların IoU testi
def test_separate_boxes_iou():
    box1 = {"x1": 0, "y1": 0, "x2": 10, "y2": 10}
    box2 = {"x1": 20, "y1": 20, "x2": 30, "y2": 30}

    assert calculate_iou(box1, box2) == 0.0


# 10. Geçersiz kutuların IoU testi
def test_invalid_box_iou():
    box1 = {"x1": 0, "y1": 0, "x2": 10, "y2": 10}
    box2 = {"x1": 10, "y1": 0, "x2": 5, "y2": 10}

    assert calculate_iou(box1, box2) == 0.0


# 11. Tekrarlı nesnelerin sayım testi
def test_duplicate_detections():
    detections = [
        create_detection("apple", 0.9, 0, 0, 10, 10),
        create_detection("apple", 0.8, 0, 0, 10, 10),
        create_detection("apple", 0.7, 20, 20, 30, 30)
    ]

    result = group_ingredients(detections)

    assert len(result) == 1
    assert result[0]["name"] == "apple"
    assert result[0]["detected_count"] == 2


# 12. Üç ayrı süt kutusu testi
def test_three_separate_milk_boxes():
    detections = [
        create_detection("milk", 0.9, 0, 0, 10, 10),
        create_detection("milk", 0.8, 20, 20, 30, 30),
        create_detection("milk", 0.7, 40, 40, 50, 50)
    ]

    result = group_ingredients(detections)

    assert len(result) == 1
    assert result[0]["detected_count"] == 3
    assert "quantity" not in result[0]


# 13. Sayısal ve None confidence testi
def test_mixed_confidence():
    detections = [
        create_detection("egg", 0.9, 0, 0, 10, 10),
        create_detection("egg", None, 20, 20, 30, 30)
    ]

    result = group_ingredients(detections)

    assert result[0]["confidence"] == 0.9
    assert result[0]["detected_count"] == 2


# 14. Tüm confidence değerleri None testi
def test_all_none_confidence():
    detections = [
        create_detection("egg", None, 0, 0, 10, 10)
    ]

    result = group_ingredients(detections)

    assert result[0]["confidence"] is None