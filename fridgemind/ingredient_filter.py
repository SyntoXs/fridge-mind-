from fridgemind.config import SUPPORTED_INGREDIENTS


def filter_ingredients(detected_objects: list[dict]) -> dict:
    ingredients = []
    unsupported = []

    for item in detected_objects:
        name = item["name"]

        if name in SUPPORTED_INGREDIENTS:
            ingredients.append(item)
        else:
            unsupported.append(item)

    return {
        "ingredients": ingredients,
        "unsupported": unsupported
    }