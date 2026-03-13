#!/usr/bin/env python3
import argparse
import sys
from bot import (
    TradingClient,
    validate_order_inputs,
    place_market_order,
    place_limit_order,
    get_logger
)

logger = get_logger(__name__)

def main():
    parser = argparse.ArgumentParser(description='Simplified Binance Futures Testnet Trading Bot')
    parser.add_argument('--symbol', required=True, help='Trading pair e.g. BTCUSDT')
    parser.add_argument('--side', required=True, choices=['BUY', 'SELL'], help='Order side')
    parser.add_argument('--type', required=True, choices=['MARKET', 'LIMIT'], help='Order type')
    parser.add_argument('--quantity', required=True, type=str, help='Order quantity e.g. 0.001')
    parser.add_argument('--price', type=str, help='Price for LIMIT orders')
    
    args = parser.parse_args()
    
    try:
        # Validate inputs
        symbol, side, order_type, qty, price = validate_order_inputs(
            args.symbol, args.side, args.type, args.quantity, args.price
        )
        
        # Print summary
        summary = f"Placing {order_type} {side} {symbol} {qty}"
        if order_type == 'LIMIT':
            summary += f" @ {price}"
        print(summary)
        logger.info(summary)
        
        # Place order
        client = TradingClient()
        order_response = None
        
        if order_type == 'MARKET':
            order_response = place_market_order(client, symbol, side, qty)
        else:  # LIMIT
            order_response = place_limit_order(client, symbol, side, qty, price)
        
        # Print response details
        print("\nOrder Response:")
        print(f"  Order ID: {order_response['orderId']}")
        print(f"  Status: {order_response['status']}")
        print(f"  Executed Qty: {order_response.get('executedQty', 'N/A')}")
        print(f"  Average Price: {order_response.get('avgPrice', 'N/A')}")
        print(f"  Symbol: {order_response['symbol']}")
        print("\n✅ Order placed successfully!")
        logger.info(f"Order success: {order_response}")
        
    except ValueError as e:
        print(f"❌ Input Error: {e}", file=sys.stderr)
        logger.error(f"Validation error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Failed to place order: {e}", file=sys.stderr)
        logger.error(f"Order failure: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()

