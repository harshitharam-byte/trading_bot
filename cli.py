import argparse

from bot.orders import OrderManager
from bot.logging_config import setup_logger
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
)


def main():
    logger = setup_logger()
    logger.info("Trading bot started")

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True,
                        help="Trading Symbol (e.g., BTCUSDT)")

    parser.add_argument("--side", required=True,
                        choices=["BUY", "SELL"],
                        help="Order Side")

    parser.add_argument("--type", required=True,
                        choices=["MARKET", "LIMIT"],
                        help="Order Type")

    parser.add_argument("--quantity", required=True,
                        type=float,
                        help="Quantity")

    parser.add_argument("--price",
                        type=float,
                        help="Price (Required for LIMIT order)")

    args = parser.parse_args()

    try:

        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type)

        print("\n========== ORDER REQUEST ==========")
        print(f"Symbol     : {symbol}")
        print(f"Side       : {side}")
        print(f"Type       : {order_type}")
        print(f"Quantity   : {quantity}")

        if price:
            print(f"Price      : {price}")

        manager = OrderManager()

        logger.info(
            f"Placing {order_type} order: {side} {quantity} {symbol}"
        )

        if order_type == "MARKET":
            response = manager.place_market_order(
                symbol,
                side,
                quantity
            )
        else:
            response = manager.place_limit_order(
                symbol,
                side,
                quantity,
                price
            )

        print("\n========== ORDER RESPONSE ==========")

        print("Order ID :", response.get("orderId"))
        print("Status   :", response.get("status"))
        print("Executed :", response.get("executedQty"))
        print("Avg Price:", response.get("avgPrice", "N/A"))

        print("\n✅ Order placed successfully.")

        logger.info(
            f"Order successful. Order ID: {response.get('orderId')}"
        )

    except Exception as e:
        logger.error(f"Order failed: {e}")

        print("\n❌ Failed to place order.")
        print(e)


if __name__ == "__main__":
    main()
