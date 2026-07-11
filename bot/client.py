import os
from dotenv import load_dotenv
from binance.client import Client
from bot.logging_config import setup_logger

load_dotenv()

logger = setup_logger()


class BinanceClient:
    def __init__(self):
        try:
            self.api_key = os.getenv("API_KEY")
            self.api_secret = os.getenv("API_SECRET")

            if not self.api_key or not self.api_secret:
                raise ValueError(
                    "API_KEY and API_SECRET not found in .env"
                )

            self.client = Client(
                api_key=self.api_key,
                api_secret=self.api_secret,
                testnet=True
            )

            # Binance Futures Testnet URL
            self.client.FUTURES_URL = (
                "https://testnet.binancefuture.com/fapi"
            )

            logger.info("Binance Futures Testnet client initialized")

        except Exception as e:
            logger.error(f"Binance client initialization failed: {e}")
            raise

    def get_client(self):
        return self.client