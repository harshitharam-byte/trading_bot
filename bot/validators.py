# bot/validators.py

VALID_SIDES = ["BUY", "SELL"]
VALID_ORDER_TYPES = ["MARKET", "LIMIT"]


def validate_symbol(symbol):
    """Validate trading symbol."""
    if not symbol or len(symbol) < 6:
        raise ValueError("Invalid symbol. Example: BTCUSDT")
    return symbol.upper()


def validate_side(side):
    """Validate BUY or SELL."""
    side = side.upper()
    if side not in VALID_SIDES:
        raise ValueError("Side must be BUY or SELL")
    return side


def validate_order_type(order_type):
    """Validate MARKET or LIMIT."""
    order_type = order_type.upper()
    if order_type not in VALID_ORDER_TYPES:
        raise ValueError("Order type must be MARKET or LIMIT")
    return order_type


def validate_quantity(quantity):
    """Validate quantity."""
    quantity = float(quantity)
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")
    return quantity


def validate_price(price, order_type):
    """Validate price for LIMIT orders."""
    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders")
        price = float(price)
        if price <= 0:
            raise ValueError("Price must be greater than 0")
        return price
    return None