import pytest
from src.cart import calculate_item_total, calculate_cart_tax

def test_standard_cart_tax():
    items = [
        {"name": "Laptop", "price": 1000.0, "quantity": 1, "category": "standard"},
        {"name": "E-Book", "price": 20.0, "quantity": 2, "category": "exempt"},
    ]
    # 1000 * 0.10 + 40 * 0.0 = 100.0
    assert calculate_cart_tax(items) == 100.0

def test_unknown_or_missing_category_defaults_to_standard():
    """If category is custom or unrecognized, default to 'standard' (0.10) instead of KeyError."""
    items = [
        {"name": "Coffee Mug", "price": 15.0, "quantity": 2, "category": "merchandise"},
    ]
    # 30.0 * 0.10 = 3.0
    assert calculate_cart_tax(items) == 3.0

def test_invalid_quantity_ignored():
    """Negative or zero quantity items should evaluate to 0.0 total."""
    assert calculate_item_total(50.0, 0) == 0.0
    assert calculate_item_total(50.0, -2) == 0.0
