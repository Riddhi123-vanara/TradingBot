from typing import Dict, Any
from .client import TradingClient
from .logging_config import get_logger

logger = get_logger(__name__)

def place_market_order(client: TradingClient, symbol: str, side: str, quantity: float) -> Dict[str, Any]:
    """Place MARKET order."""
    try:
        order = client.create_futures_order(symbol, side, 'MARKET', quantity)
        logger.info(f"MARKET {side} {symbol} {quantity} executed. Order ID: {order['orderId']}")
        return order
    except Exception as e:
        logger.error(f"Failed to place MARKET order: {e}")
        raise

def place_limit_order(client: TradingClient, symbol: str, side: str, quantity: float, price: float) -> Dict[str, Any]:
    """Place LIMIT order."""
    try:
        order = client.create_futures_order(symbol, side, 'LIMIT', quantity, price)
        logger.info(f"LIMIT {side} {symbol} {quantity} @ {price} placed. Order ID: {order['orderId']}")
        return order
    except Exception as e:
        logger.error(f"Failed to place LIMIT order: {e}")
        raise

