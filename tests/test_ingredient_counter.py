from fridgemind.ingredient_counter import calculate_iou
from fridgemind.ingredient_counter import remove_duplicate_detections
from fridgemind.ingredient_counter import group_ingredients




def test_calculate_iou():
    box1 = {
        "x1": 0,
        "y1": 0,
        "x2": 100,
        "y2": 100
    }

    box2 = {
        "x1": 50,
        "y1": 50,
        "x2": 150,
        "y2": 150
    }

    result = calculate_iou(box1, box2)

    assert round(result, 5) == 0.14286

def test_remove_duplicate_detections():
    detected_items = [
        {
            "name": "apple",
            "confidence": 0.90,
            "bbox": {"x1": 0, "y1": 0, "x2": 100, "y2": 100}
        },
        {
            "name": "apple",
            "confidence": 0.80,
            "bbox": {"x1": 5, "y1": 5, "x2": 105, "y2": 105}
        },
        {
            "name": "banana",
            "confidence": 0.85,
            "bbox": {"x1": 200, "y1": 200, "x2": 300, "y2": 300}
        }
    ]

    results = remove_duplicate_detections(detected_items)

    assert len(results) == 2
    assert results[0]["name"] == "apple"
    assert results[0]["confidence"] == 0.90
    assert results[1]["name"] == "banana"

def test_group_ingredients():
    detected_items = [
        {
            "name": "apple",
            "confidence": 0.90,
            "source": "image",
            "bbox": {"x1": 0, "y1": 0, "x2": 100, "y2": 100}
        },
        {
            "name": "apple",
            "confidence": 0.85,
            "source": "image",
            "bbox": {"x1": 150, "y1": 150, "x2": 250, "y2": 250}
        },
        {
            "name": "banana",
            "confidence": 0.95,
            "source": "image",
            "bbox": {"x1": 300, "y1": 300, "x2": 400, "y2": 400}
        }
    ]

    results = group_ingredients(detected_items)

    assert len(results) == 2

    apple = next(item for item in results if item["name"] == "apple")
    banana = next(item for item in results if item["name"] == "banana")

    assert apple["quantity"] == 2
    assert banana["quantity"] == 1

    assert apple["source"] == "image"
    assert len(apple["detections"]) == 2