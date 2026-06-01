# Trading Bot – Binance Futures Testnet

A minimal, well-structured Python CLI for placing orders on the **Binance Futures USDT-M Testnet**.

---

## Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py          # Binance REST client (auth, signing, HTTP)
│   ├── orders.py          # Order placement logic
│   ├── validators.py      # Input validation
│   ├── logging_config.py  # Structured file + console logging
│   └── cli.py             # CLI entry point (argparse)
├── logs/                  # Auto-created; one log file per day
├── README.md
└── requirements.txt
```

---

## Setup

### 1. Get Testnet Credentials

1. Visit [https://testnet.binancefuture.com](https://testnet.binancefuture.com)
2. Log in with GitHub
3. Navigate to **API Key** tab → generate a key pair

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Environment Variables

```bash
export BINANCE_API_KEY=your_testnet_api_key
export BINANCE_API_SECRET=your_testnet_api_secret
```

> On Windows (PowerShell):
> ```powershell
> $env:BINANCE_API_KEY="your_key"
> $env:BINANCE_API_SECRET="your_secret"
> ```

---

## How to Run

Run from the **project root** (the folder that contains `bot/`):

```bash
python -m bot.cli [OPTIONS]
```

### Examples

**MARKET BUY**
```bash
python -m bot.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

**LIMIT SELL**
```bash
python -m bot.cli --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 72000
```

**STOP_MARKET BUY** *(bonus order type)*
```bash
python -m bot.cli --symbol BTCUSDT --side BUY --type STOP_MARKET --quantity 0.001 --stop-price 65000
```

### All Flags

| Flag | Required | Description |
|------|----------|-------------|
| `--symbol` | ✅ | Trading pair (e.g. `BTCUSDT`) |
| `--side` | ✅ | `BUY` or `SELL` |
| `--type` | ✅ | `MARKET`, `LIMIT`, or `STOP_MARKET` |
| `--quantity` | ✅ | Order quantity (e.g. `0.001`) |
| `--price` | Required for LIMIT | Limit price |
| `--stop-price` | Required for STOP_MARKET | Stop trigger price |

---

## Sample Output

```
──────────────────────────────────────────────────
  Order Request Summary
──────────────────────────────────────────────────
  Symbol     : BTCUSDT
  Side       : BUY
  Type       : MARKET
  Quantity   : 0.001
──────────────────────────────────────────────────

✔  Order placed successfully!
──────────────────────────────────────────────────
  Order ID     : 4024378521
  Status       : FILLED
  Symbol       : BTCUSDT
  Side         : BUY
  Type         : MARKET
  Orig Qty     : 0.001
  Executed Qty : 0.001
  Avg Price    : 67821.50
──────────────────────────────────────────────────
```

---

## Logging

Logs are written to `logs/trading_bot_YYYYMMDD.log`.  
Each entry records: timestamp, level, component, and a structured message covering API requests, responses, and errors.

---

## Assumptions

- Targets the **USDT-M Futures Testnet** only (`https://testnet.binancefuture.com`).
- All orders use `positionSide=BOTH` (one-way mode, the testnet default).
- LIMIT orders default to `timeInForce=GTC`.
- Credentials are supplied via environment variables (not CLI flags) to avoid leaking secrets in shell history.
- `colorama` is optional; the CLI degrades gracefully to plain text if it is not installed.
