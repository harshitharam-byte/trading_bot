# bot/orders.py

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
                f"MARKET Order Request: {symbol} {side} {quantity}"
            )

            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

            logger.info(f"Response: {order}")

            return order

        except BinanceAPIException as e:
            logger.error(f"API Error: {e}")
            raise

        except BinanceRequestException as e:
            logger.error(f"Network Error: {e}")
            raise

        except Exception as e:
            logger.error(str(e))
            raise

    def place_limit_order(self, symbol, side, quantity, price):
        """Place a LIMIT order."""

        try:
            logger.info(
                f"LIMIT Order Request: {symbol} {side} {quantity} @ {price}"
            )

            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

            logger.info(f"Response: {order}")

            return order

        except BinanceAPIException as e:
            logger.error(f"API Error: {e}")
            raise

        except BinanceRequestException as e:
            logger.error(f"Network Error: {e}")
            raise

        except Exception as e:
            logger.error(str(e))
            raise