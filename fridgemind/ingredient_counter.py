from math import isfinite


def is_valid_bbox(box: dict) -> bool:

    try:
        x1 = box["x1"]
        y1 = box["y1"]
        x2 = box["x2"]
        y2 = box["y2"]

        if not all(isfinite(v) for v in [x1, y1, x2, y2]):
            return False

        if x2 <= x1 or y2 <= y1:
            return False

        return True

    except (KeyError, TypeError, ValueError, OverflowError):
        return False


def calculate_iou(box1: dict, box2: dict) -> float:
    """
    Calculate the overlap ratio between two bounding boxes.
    """

    # Check bounding boxes
    if not is_valid_bbox(box1) or not is_valid_bbox(box2):
        return 0.0

    # Intersection coordinates
    x_left = max(box1["x1"], box2["x1"])
    y_top = max(box1["y1"], box2["y1"])
    x_right = min(box1["x2"], box2["x2"])
    y_bottom = min(box1["y2"], box2["y2"])

    # No intersection
    if x_right <= x_left or y_bottom <= y_top:
        return 0.0

    intersection = (
        (x_right - x_left) *
        (y_bottom - y_top)
    )

    # Bounding box areas
    area1 = (
        (box1["x2"] - box1["x1"]) *
        (box1["y2"] - box1["y1"])
    )

    area2 = (
        (box2["x2"] - box2["x1"]) *
        (box2["y2"] - box2["y1"])
    )

    # Union area
    union = area1 + area2 - intersection

    if union <= 0 or not isfinite(union):
        return 0.0

    return intersection / union


def remove_duplicate_detections(
    detected_items: list[dict],
    iou_threshold: float = 0.7
) -> list[dict]:
    """
    Remove highly overlapping detections of the same object.
    Keep the detection with the highest confidence.
    """

    sorted_items = sorted(
        detected_items,
        key=lambda item: item["confidence"] if item["confidence"] is not None else 0,
        reverse=True
    )

    kept_items = []

    for item in sorted_items:
        is_duplicate = False

        for kept_item in kept_items:

            # Compare only objects with the same name
            if item["name"] != kept_item["name"]:
                continue

            iou = calculate_iou(
                item["bbox"],
                kept_item["bbox"]
            )

            if iou > iou_threshold:
                is_duplicate = True
                break

        if not is_duplicate:
            kept_items.append(item)

    return kept_items


def group_ingredients(detected_items: list[dict]) -> list[dict]:

    detected_items = remove_duplicate_detections(detected_items)

    grouped = {}

    for item in detected_items:
        name = item["name"]

        if name not in grouped:
            grouped[name] = []

        grouped[name].append(item)

    ingredients = []

    for name, detections in grouped.items():

        confidence_values = []

        for item in detections:
            if item["confidence"] is not None:
                confidence_values.append(item["confidence"])

        if len(confidence_values) > 0:
            average_confidence = sum(confidence_values) / len(confidence_values)
        else:
            average_confidence = None

        ingredients.append({
            "name": name,
            "detected_count": len(detections),
            "confidence": average_confidence,
            "source": "image",
            "detections": detections
        })

    return ingredients