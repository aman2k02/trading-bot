import requests
import os
from dotenv import load_dotenv
from utils import timestamp_ms, sign, to_query
from logger_setup import setup_logger

logger = setup_logger(__name__)
load_dotenv()

BASE_URL = "https://testnet.binancefuture.com"

class BinanceFuturesClient:
    def __init__(self, api_key=None, api_secret=None):
        self.api_key = api_key or os.getenv("BINANCE_API_KEY")
        self.api_secret = api_secret or os.getenv("BINANCE_API_SECRET")
        if not self.api_key or not self.api_secret:
            raise ValueError("API key and secret must be provided (env or args).")
        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key,
            "Content-Type": "application/x-www-form-urlencoded"
        })

    def _send_signed_request(self, http_method, url_path, payload):
        payload['timestamp'] = timestamp_ms()
        qs = to_query(payload)
        signature = sign(qs, self.api_secret)
        qs_signed = qs + "&signature=" + signature
        url = BASE_URL + url_path
        try:
            logger.debug(f"Request URL: {url} | payload: {qs}")
            if http_method.upper() == "POST":
                resp = self.session.post(url, data=qs_signed, timeout=10)
            elif http_method.upper() == "GET":
                resp = self.session.get(url, params=qs_signed, timeout=10)
            else:
                raise ValueError("Unsupported HTTP method")
            logger.debug(f"Response [{resp.status_code}]: {resp.text}")
            resp.raise_for_status()
            return resp.json()
        except requests.RequestException as e:
            logger.error(f"HTTP error: {e}")
            return {"error": str(e)}
        except Exception as e:
            logger.exception("Unhandled exception")
            return {"error": str(e)}

    def place_order(self, symbol, side, order_type, quantity,
                    price=None, time_in_force="GTC", stop_price=None):
        path = "/fapi/v1/order"
        params = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": str(quantity),
            "timeInForce": time_in_force if order_type.upper() == "LIMIT" else None,
            "price": str(price) if price and order_type.upper() == "LIMIT" else None,
            "stopPrice": str(stop_price) if stop_price and order_type.upper() == "STOP_LIMIT" else None,
            "recvWindow": 5000,
        }
        # Remove None values
        params = {k: v for k, v in params.items() if v is not None}
        return self._send_signed_request("POST", path, params)
