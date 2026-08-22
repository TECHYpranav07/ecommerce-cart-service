# Shopping Cart & Tax Calculation Service

## Project Overview
The Shopping Cart & Tax Calculation Service is a Python module designed to calculate line item subtotals and compute tax for shopping cart items based on their tax categories (standard, reduced, exempt).

## Installation
Install the required dependencies using `pip`:

```bash
pip install pytest
```

## Usage Examples

Import and use `calculate_item_total` and `calculate_cart_tax` from `src.cart`:

```python
from src.cart import calculate_item_total, calculate_cart_tax

# Calculate line item subtotal
item_total = calculate_item_total(price=29.99, quantity=2)
print(f"Item Subtotal: {item_total}")

# Calculate total tax for cart items
cart_items = [
    {"price": 100.0, "quantity": 1, "category": "standard"},
    {"price": 20.0, "quantity": 2, "category": "reduced"},
    {"price": 15.0, "quantity": 1, "category": "exempt"},
]
cart_tax = calculate_cart_tax(cart_items)
print(f"Cart Tax: {cart_tax}")
```

## Running Tests

Run the test suite with `pytest`:

```bash
pytest
```
# ecommerce-cart-service
