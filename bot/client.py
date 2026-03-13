import os
from dotenv import load_dotenv
from binance.client import Client
from binance.exceptions import BinanceAPIException
from .logging_config import get_logger
from .validators import validate_symbol

load_dotenv()

logger = get_logger(__name__)

class TradingClient:
    def __init__(self):
        api_key = os.getenv('API_KEY')
        api_secret = os.getenv('API_SECRET')
        
        if not api_key or not api_secret:
            raise ValueError("API_KEY and API_SECRET must be set in .env file. See .env.example.")
        
        # Binance Futures Testnet USDT-M
        self.client = Client(api_key, api_secret, testnet=True)
        self._test_connection()
    
    def _test_connection(self):
        """Ping testnet to validate keys."""
        try:
            self.client.futures_ping()
            logger.info("Connected to Binance Futures Testnet successfully.")
        except BinanceAPIException as e:
            logger.error(f"Testnet connection failed: {e}")
            raise ConnectionError(f"Failed to connect to testnet: {e}") from e
    
    def create_futures_order(self, symbol: str, side: str, order_type: str, quantity: float, price: float = None):
        """Place futures order."""
        symbol = validate_symbol(symbol)
        try:
            params = {
                'symbol': symbol,
                'side': side,
                'type': order_type,
                'quantity': quantity
            }
            if order_type == Client.ORDER_TYPE_LIMIT and price:
                params['price'] = price
                params['timeInForce'] = Client.TIME_IN_FORCE_GTC  # Good 'til cancelled
            
            logger.info(f"Placing order: {params}")
            order = self.client.futures_create_order(**params)
            logger.info(f"Order placed successfully: {order}")
            return order
        except BinanceAPIException as e:
            logger.error(f"Binance API error: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error placing order: {e}")
            raise

