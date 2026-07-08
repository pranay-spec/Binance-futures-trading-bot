VALID_SIDES = ["BUY", "SELL"]
VALID_ORDER_TYPES = ["MARKET", "LIMIT"]


def validate_order(symbol, side, order_type, quantity, price=None):
    # Convert inputs to uppercase
    symbol = symbol.upper()
    side = side.upper()
    order_type = order_type.upper()

    # Validate symbol
    if not symbol.endswith("USDT"):
        raise ValueError("Symbol must end with USDT (e.g., BTCUSDT).")

    # Validate side
    if side not in VALID_SIDES:
        raise ValueError("Side must be BUY or SELL.")

    # Validate order type
    if order_type not in VALID_ORDER_TYPES:
        raise ValueError("Order type must be MARKET or LIMIT.")

    # Validate quantity
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0.")

    # Validate price for LIMIT orders
    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders.")
        if price <= 0:
            raise ValueError("Price must be greater than 0.")

    return {
        "symbol": symbol,
        "side": side,
        "order_type": order_type,
        "quantity": quantity,
        "price": price,
    }