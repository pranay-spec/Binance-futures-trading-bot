from bot.logging_config import logger
from bot.client import get_client
from bot.validators import validate_order


def place_order(symbol, side, order_type, quantity, price=None):
    """
    Places a MARKET or LIMIT order on Binance Futures Testnet.
    """

    # Validate user input
    order = validate_order(symbol, side, order_type, quantity, price)

    # Get Binance client
    client = get_client()

    # MARKET Order
    try:
        if order["order_type"] == "MARKET":
            response = client.futures_create_order(
            symbol=order["symbol"],
            side=order["side"],
            type="MARKET",
            quantity=order["quantity"]
        )

        elif order["order_type"] == "LIMIT":
            response = client.futures_create_order(
            symbol=order["symbol"],
            side=order["side"],
            type="LIMIT",
            quantity=order["quantity"],
            price=order["price"],
            timeInForce="GTC"
        )

        logger.info(f"Order Response -> {response}")

        return response

    except Exception as e:
        logger.error(f"Order Failed -> {e}")
        raise