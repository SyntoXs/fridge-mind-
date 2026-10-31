"""FridgeMind 2.0 - Smart Kitchen Inventory System"""

from fridgemind.analytics import (
    get_expiring_soon,
    summarize_consumption,
    summarize_waste,
    get_top_wasted_ingredients,
)

__all__ = [
    "get_expiring_soon",
    "summarize_consumption",
    "summarize_waste",
    "get_top_wasted_ingredients",
]