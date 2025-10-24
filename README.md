# Simplified Binance Futures Testnet Trading Bot (Python)

## What this does
- Places USDT-M Futures orders on Binance **Futures Testnet** (`https://testnet.binancefuture.com`)
- Supports MARKET, LIMIT, STOP_LIMIT orders
- CLI interface, logging, input validation, and error handling

## Setup
1. Create & activate virtual environment (see setup commands above).
2. Copy `.env.example` -> `.env` and set `BINANCE_API_KEY` and `BINANCE_API_SECRET` with your **testnet** futures keys.
   - You can also pass them on CLI as `--api-key` and `--api-secret`.
3. Install:
   ```bash
   pip install -r requirements.txt
# Simplified Binance Futures Testnet Trading Bot (Python)

## What this does
- Places USDT-M Futures orders on Binance **Futures Testnet** (`https://testnet.binancefuture.com`)
- Supports MARKET, LIMIT, STOP_LIMIT orders
- CLI interface, logging, input validation, and error handling

## Setup
1. Create & activate virtual environment (see setup commands above).
2. Copy `.env.example` -> `.env` and set `BINANCE_API_KEY` and `BINANCE_API_SECRET` with your **testnet** futures keys.
   - You can also pass them on CLI as `--api-key` and `--api-secret`.
3. Install:
   ```bash
   pip install -r requirements.txt


## Output 

2025-10-24 18:30:05,521 [INFO] main - Placing MARKET BUY order for BTCUSDT qty=0.001 price=None stop=None
2025-10-24 18:34:30,004 [ERROR] main - Failed to create client: API key and secret must be provided (env or args).
2025-10-24 18:38:20,142 [INFO] main - Placing MARKET BUY order for BTCUSDT qty=0.001 price=None stop=None
2025-10-24 18:38:20,146 [DEBUG] binance_client - Request URL: https://testnet.binancefuture.com/fapi/v1/order | payload: symbol=BTCUSDT&side=BUY&type=MARKET&quantity=0.001&recvWindow=5000&timestamp=1761311300143
2025-10-24 18:38:21,721 [DEBUG] binance_client - Response [401]: {"code":-2014,"msg":"API-key format invalid."}
2025-10-24 18:38:21,721 [ERROR] binance_client - HTTP error: 401 Client Error: Unauthorized for url: https://testnet.binancefuture.com/fapi/v1/order
2025-10-24 18:38:21,722 [ERROR] main - Order failed: {'error': '401 Client Error: Unauthorized for url: https://testnet.binancefuture.com/fapi/v1/order'}
2025-10-24 18:40:38,518 [INFO] main - Placing MARKET BUY order for BTCUSDT qty=0.001 price=None stop=None
2025-10-24 18:40:38,543 [DEBUG] binance_client - Request URL: https://testnet.binancefuture.com/fapi/v1/order | payload: symbol=BTCUSDT&side=BUY&type=MARKET&quantity=0.001&recvWindow=5000&timestamp=1761311438521
2025-10-24 18:40:41,339 [DEBUG] binance_client - Response [401]: {"code":-2014,"msg":"API-key format invalid."}
2025-10-24 18:40:41,339 [ERROR] binance_client - HTTP error: 401 Client Error: Unauthorized for url: https://testnet.binancefuture.com/fapi/v1/order
2025-10-24 18:40:41,339 [ERROR] main - Order failed: {'error': '401 Client Error: Unauthorized for url: https://testnet.binancefuture.com/fapi/v1/order'}
2025-10-24 18:43:50,311 [INFO] main - Placing MARKET BUY order for BTCUSDT qty=0.001 price=None stop=None
2025-10-24 18:43:50,316 [DEBUG] binance_client - Request URL: https://testnet.binancefuture.com/fapi/v1/order | payload: symbol=BTCUSDT&side=BUY&type=MARKET&quantity=0.001&recvWindow=5000&timestamp=1761311630313
2025-10-24 18:43:52,585 [DEBUG] binance_client - Response [401]: {"code":-2014,"msg":"API-key format invalid."}
2025-10-24 18:43:52,585 [ERROR] binance_client - HTTP error: 401 Client Error: Unauthorized for url: https://testnet.binancefuture.com/fapi/v1/order
2025-10-24 18:43:52,586 [ERROR] main - Order failed: {'error': '401 Client Error: Unauthorized for url: https://testnet.binancefuture.com/fapi/v1/order'}

