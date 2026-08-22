"""
Shopping Cart & Tax Calculation Module.
"""

TAX_RATES = {
    "standard": 0.10,    # 10% tax
    "reduced": 0.05,     # 5% tax
    "exempt": 0.0,       # 0% tax (gift cards, books)
}

def calculate_item_total(price: float, quantity: int) -> float:
    """
    Calculates line item subtotal.
    Bug: Negative or zero quantities corrupt subtotal calculations.
    """
    if quantity <= 0:
        return 0.0
    return price * quantity

def calculate_cart_tax(items: list) -> float:
    """
    Calculates total tax for all items in the cart.
    
    Bug: If an item has an unknown or missing 'category', 
    indexing TAX_RATES[category] crashes with KeyError!
    """
    total_tax = 0.0
    for item in items:
        category = item.get("category", "standard")
        rate = TAX_RATES.get(category, TAX_RATES["standard"])
        total_tax += item["price"] * item["quantity"] * rate
    return round(total_tax, 2)
