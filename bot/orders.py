from binance.exceptions import BinanceAPIException, BinanceRequestException
from bot.client import BinanceClient
from bot.logging_config import setup_logger

logger = setup_logger()


class OrderManager:

    def __init__(self):
        self.client = BinanceClient().get_client()

    def place_market_order(self, symbol, side, quantity):
        """Place a MARKET order."""

        try:
            logger.info(
                f"MARKET order request: {side} {quantity} {symbol}"
            )

            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

            logger.info(
                f"MARKET order successful. ID: {order.get('orderId')}"
            )

            return order

        except BinanceAPIException as e:
            logger.error(f"Binance API error: {e}")
            raise

        except BinanceRequestException as e:
            logger.error(f"Binance network error: {e}")
            raise

        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            raise


    def place_limit_order(self, symbol, side, quantity, price):
        """Place a LIMIT order."""

        try:
            if price is None:
                raise ValueError(
                    "Price is required for LIMIT order"
                )

            logger.info(
                f"LIMIT order request: {side} {quantity} {symbol} @ {price}"
            )

            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

            logger.info(
                f"LIMIT order successful. ID: {order.get('orderId')}"
            )

            return order

        except BinanceAPIException as e:
            logger.error(f"Binance API error: {e}")
            raise

        except BinanceRequestException as e:
            logger.error(f"Binance network error: {e}")
            raise

        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            raise