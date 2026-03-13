from typing import Union
import re

def validate_symbol(symbol: str) -> str:
    symbol = symbol.upper()
    if not re.match(r'^[A-Z]{3,5}USDT$', symbol):
        raise ValueError(f"Invalid symbol '{symbol}'. Must be like BTCUSDT, ETHUSDT (upper case, ends with USDT).")
    return symbol

def validate_side(side: str) -> str:
    side = side.upper()
    if side not in ('BUY', 'SELL'):
        raise ValueError(f"Invalid side '{side}'. Must be BUY or SELL.")
    return side

def validate_quantity(qty_str: str) -> float:
    try:
        qty = float(qty_str)
        if qty <= 0:
            raise ValueError("Quantity must be positive.")
        return round(qty, 3)  # Futures often 3 decimals
    except ValueError as e:
        raise ValueError(f"Invalid quantity '{qty_str}'. Must be positive number.") from e

def validate_price(price_str: str) -> float:
    try:
        price = float(price_str)
        if price <= 0:
            raise ValueError("Price must be positive.")
        return round(price, 2)
    except ValueError as e:
        raise ValueError(f"Invalid price '{price_str}'. Must be positive number.") from e

def validate_order_type(order_type: str) -> str:
    order_type = order_type.upper()
    if order_type not in ('MARKET', 'LIMIT'):
        raise ValueError(f"Invalid order type '{order_type}'. Must be MARKET or LIMIT.")
    return order_type

def validate_order_inputs(symbol: str, side: str, order_type: str, quantity: str, price: str = None) -> tuple[str, str, str, float, Union[float, None]]:
    symbol = validate_symbol(symbol)
    side = validate_side(side)
    order_type = validate_order_type(order_type)
    qty = validate_quantity(quantity)
    price_val = None
    if order_type == 'LIMIT':
        if not price:
            raise ValueError("Price required for LIMIT orders.")
        price_val = validate_price(price)
    return symbol, side, order_type, qty, price_val

