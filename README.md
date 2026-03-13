# Simplified Binance Futures Testnet Trading Bot

A clean Python app to place MARKET and LIMIT orders (BUY/SELL) on Binance Futures Testnet (USDT-M).

## Features
- CLI interface (argparse)
- Input validation
- Structured JSON logging to `logs/trading_bot.log`
- Error handling (validation, API, network)
- Uses `python-binance` library
- Testnet only: https://testnet.binancefuture.com

## Setup
1. **Binance Testnet Account**:
   - Register at https://testnet.binancefuture.com
   - Generate API Key/Secret (read/write permissions for futures)

2. **Environment**:
   ```
   pip install -r requirements.txt
   ```

3. **API Keys**:
   ```
   cp .env.example .env
   # Edit .env with your testnet API_KEY and API_SECRET
   ```

## Usage
Run from project root: `python cli.py [options]`

### Examples

**MARKET BUY**:
```
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```
Output:
```
Placing MARKET BUY BTCUSDT 0.001

Order Response:
  Order ID: 123456789
  Status: FILLED
  Executed Qty: 0.001
  Average Price: 65000.00
  Symbol: BTCUSDT

✅ Order placed successfully!
```

**LIMIT SELL**:
```
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 65000
```

**Invalid input** (auto-handled):
```
python cli.py --symbol INVALID --quantity -1  # Errors with clear messages
```

## Logs
- File: `logs/trading_bot.log` (rotating, JSON)
- Console: Human-readable

Example log entry:
```
{"time": "2024-01-01 12:00:00", "name": "bot.client", "level": "INFO", "module": "client", "message": "Connected to Binance Futures Testnet successfully.", "extra": null}
```

## Project Structure
```
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py      # Binance wrapper
│   ├── orders.py      # Order logic
│   ├── validators.py  # Input validation
│   └── logging_config.py
├── cli.py             # CLI entry
├── requirements.txt
├── README.md
└── .env.example
```

## Assumptions
- Symbol format: XXXUSDT (e.g. BTCUSDT)
- Quantity: positive float (rounded 3 decimals)
- Price: positive float (rounded 2 decimals, LIMIT only)
- Valid testnet API keys with futures permissions

## Troubleshooting
- Check logs for API errors
- Verify .env keys
- Test connection: Run any command (pings testnet)
- Min order sizes enforced by Binance (test small qty)

Tested on Python 3.10+ macOS.

