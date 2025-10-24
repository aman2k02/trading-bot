import argparse
import os
from binance_client import BinanceFuturesClient
from utils import validate_symbol, validate_side, validate_order_type
from logger_setup import setup_logger

# --------------------------------------------------------
# ✅ Directly set your Binance Testnet API keys here
# (replace with your real testnet keys)
BINANCE_API_KEY = "aman@123456"
BINANCE_API_SECRET = "aman#123456"
# --------------------------------------------------------

logger = setup_logger("main")

def parse_args():
    p = argparse.ArgumentParser(description="Simplified Binance Futures Testnet Trading Bot (CLI)")
    p.add_argument("--symbol", required=True, help="Symbol, e.g., BTCUSDT")
    p.add_argument("--side", required=True, choices=["BUY", "SELL"], help="Order side: BUY or SELL")
    p.add_argument("--type", required=True, choices=["MARKET", "LIMIT", "STOP_LIMIT"], help="Order type")
    p.add_argument("--quantity", required=True, type=float, help="Order quantity (contract qty for futures)")
    p.add_argument("--price", type=float, default=None, help="Price for LIMIT order")
    p.add_argument("--stop-price", type=float, default=None, help="Stop price (for STOP_LIMIT)")
    p.add_argument("--time-in-force", default="GTC", help="Time in force for LIMIT orders (GTC, IOC, FOK)")
    return p.parse_args()

def main():
    args = parse_args()

    # Validate basic inputs
    if not validate_symbol(args.symbol):
        logger.error("Invalid symbol format. Example valid: BTCUSDT")
        return

    if not validate_side(args.side):
        logger.error("Invalid side. Use BUY or SELL")
        return

    if not validate_order_type(args.type):
        logger.error("Invalid order type")
        return

    # ✅ Use hardcoded credentials
    api_key = BINANCE_API_KEY
    api_secret = BINANCE_API_SECRET

    try:
        client = BinanceFuturesClient(api_key=api_key, api_secret=api_secret)
    except Exception as e:
        logger.error(f"Failed to create client: {e}")
        return

    # Additional validation
    if args.type == "LIMIT" and args.price is None:
        logger.error("Limit order requires --price")
        return
    if args.type == "STOP_LIMIT" and args.stop_price is None:
        logger.error("Stop-limit requires --stop-price")
        return

    logger.info(f"Placing {args.type} {args.side} order for {args.symbol} qty={args.quantity} price={args.price} stop={args.stop_price}")
    resp = client.place_order(
        symbol=args.symbol,
        side=args.side,
        order_type=args.type,
        quantity=args.quantity,
        price=args.price,
        time_in_force=args.time_in_force,
        stop_price=args.stop_price
    )

    # Print nicely
    if isinstance(resp, dict) and resp.get("error"):
        logger.error(f"Order failed: {resp}")
    else:
        logger.info("✅ Order response:")
        logger.info(resp)

if __name__ == "__main__":
    main()
