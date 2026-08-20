def validate_side(side: str) -> bool:
    return side in {"BUY", "SELL"}

def validate_notional(quantity: int, price: float, max_notional: float = 10_000_000) -> bool:
    return quantity > 0 and price > 0 and quantity * price <= max_notional
