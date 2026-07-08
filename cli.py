import typer
from bot.orders import place_order

app = typer.Typer()


@app.command()
def trade(
    symbol: str = typer.Option(..., help="Trading symbol (e.g. BTCUSDT)"),
    side: str = typer.Option(..., help="BUY or SELL"),
    order_type: str = typer.Option(..., "--type", help="MARKET or LIMIT"),
    quantity: float = typer.Option(..., help="Order quantity"),
    price: float = typer.Option(None, help="Price (required for LIMIT orders)")
):
    try:
        response = place_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )

        print("\n========== ORDER SUMMARY ==========")
        print(f"Symbol         : {response.get('symbol')}")
        print(f"Side           : {response.get('side')}")
        print(f"Order Type     : {response.get('type')}")
        print(f"Order ID       : {response.get('orderId')}")
        print(f"Status         : {response.get('status')}")
        print(f"Quantity       : {response.get('origQty')}")
        print(f"Executed Qty   : {response.get('executedQty')}")
        print(f"Average Price  : {response.get('avgPrice', 'N/A')}")
        print("===================================")

    except Exception as e:
        print("\n Order Failed!")
        print(e)


if __name__ == "__main__":
    app()