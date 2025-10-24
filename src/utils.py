import time
import re
from urllib.parse import urlencode
import hmac
import hashlib

def timestamp_ms():
    return int(time.time() * 1000)

def sign(query_string: str, secret: str) -> str:
    """HMAC SHA256 signature for Binance signed endpoints."""
    return hmac.new(secret.encode('utf-8'), query_string.encode('utf-8'), hashlib.sha256).hexdigest()

def validate_symbol(symbol: str) -> bool:
    # basic symbol check: letters + maybe numbers, e.g., BTCUSDT or ETHUSDT
    return bool(re.match(r"^[A-Z0-9]{3,20}$", symbol.upper()))

def validate_side(side: str) -> bool:
    return side.upper() in {"BUY", "SELL"}

def validate_order_type(order_type: str) -> bool:
    return order_type.upper() in {"MARKET", "LIMIT", "STOP_LIMIT"}

def to_query(params: dict) -> str:
    # provider-friendly ordering
    return urlencode({k: v for k, v in params.items() if v is not None})
