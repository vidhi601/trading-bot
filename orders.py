from client import binance_client

def place_order(symbol, side, order_type, quantity, price=None):
    try:
        order = binance_client.futures_create_order(
            symbol=symbol,
            side=side,
            type=order_type,
            quantity=quantity
        )
        return order

    except Exception as e:
        return str(e)