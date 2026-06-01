#!/usr/bin/env python3
"""
Trading Bot CLI – Binance Futures Testnet
Usage examples:
  python -m bot.cli --symbol BTCUSDT --side BUY  --type MARKET --quantity 0.001
  python -m bot.cli --symbol BTCUSDT --side SELL --type LIMIT  --quantity 0.001 --price 80000
  python -m bot.cli --symbol BTCUSDT --side BUY  --type STOP_MARKET --quantity 0.001 --stop-price 75000
"""

import argparse
import os
import sys
import textwrap

from .client import BinanceAPIError, BinanceClient
from .logging_config import setup_logging
from .orders import place_order
from .validators import ValidationError

# ── colour helpers (gracefully degrade on Windows without colorama) ────────
try:
    import colorama
    colorama.init(autoreset=True)
    GREEN  = colorama.Fore.GREEN
    RED    = colorama.Fore.RED
    CYAN   = colorama.Fore.CYAN
    YELLOW = colorama.Fore.YELLOW
    RESET  = colorama.Style.RESET_ALL
except ImportError:
    GREEN = RED = CYAN = YELLOW = RESET = ""


def _print_summary(args: argparse.Namespace) -> None:
    print(f"\n{CYAN}{'─'*50}")
    print(f"  Order Request Summary")
    print(f"{'─'*50}{RESET}")
    print(f"  Symbol     : {args.symbol.upper()}")
    print(f"  Side       : {args.side.upper()}")
    print(f"  Type       : {args.type.upper()}")
    print(f"  Quantity   : {args.quantity}")
    if args.price:
        print(f"  Price      : {args.price}")
    if args.stop_price:
        print(f"  Stop Price : {args.stop_price}")
    print(f"{CYAN}{'─'*50}{RESET}\n")


def _print_response(result: dict) -> None:
    print(f"\n{GREEN}✔  Order placed successfully!{RESET}")
    print(f"{GREEN}{'─'*50}{RESET}")
    print(f"  Order ID     : {result.get('orderId', 'N/A')}")
    print(f"  Status       : {result.get('status', 'N/A')}")
    print(f"  Symbol       : {result.get('symbol', 'N/A')}")
    print(f"  Side         : {result.get('side', 'N/A')}")
    print(f"  Type         : {result.get('type', 'N/A')}")
    print(f"  Orig Qty     : {result.get('origQty', 'N/A')}")
    print(f"  Executed Qty : {result.get('executedQty', 'N/A')}")
    avg = result.get('avgPrice') or result.get('price', 'N/A')
    print(f"  Avg Price    : {avg}")
    print(f"{GREEN}{'─'*50}{RESET}\n")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="trading_bot",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        description=textwrap.dedent(
            """\
            Binance Futures Testnet – Order Placement CLI
            ─────────────────────────────────────────────
            API credentials are read from environment variables:
              BINANCE_API_KEY    – your testnet API key
              BINANCE_API_SECRET – your testnet API secret
            """
        ),
    )

    parser.add_argument("--symbol",     required=True, help="Trading pair, e.g. BTCUSDT")
    parser.add_argument("--side",       required=True, choices=["BUY", "SELL", "buy", "sell"],
                        help="BUY or SELL")
    parser.add_argument("--type",       required=True,
                        choices=["MARKET", "LIMIT", "STOP_MARKET",
                                 "market", "limit", "stop_market"],
                        dest="type", help="Order type")
    parser.add_argument("--quantity",   required=True, help="Order quantity (e.g. 0.001)")
    parser.add_argument("--price",      default=None,  help="Limit price (required for LIMIT orders)")
    parser.add_argument("--stop-price", default=None,  dest="stop_price",
                        help="Stop price (required for STOP_MARKET orders)")

    return parser


def main() -> None:
    setup_logging()

    api_key    = os.getenv("BINANCE_API_KEY", "").strip()
    api_secret = os.getenv("BINANCE_API_SECRET", "").strip()

    if not api_key or not api_secret:
        print(
            f"{RED}✘  Missing credentials.{RESET}\n"
            "  Set BINANCE_API_KEY and BINANCE_API_SECRET environment variables.\n"
            "  Example:\n"
            "    export BINANCE_API_KEY=your_key\n"
            "    export BINANCE_API_SECRET=your_secret"
        )
        sys.exit(1)

    parser = build_parser()
    args   = parser.parse_args()

    _print_summary(args)

    try:
        client = BinanceClient(api_key, api_secret)
        result = place_order(
            client=client,
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price,
            stop_price=args.stop_price,
        )
        _print_response(result)

    except ValidationError as exc:
        print(f"{RED}✘  Validation error: {exc}{RESET}")
        sys.exit(2)

    except BinanceAPIError as exc:
        print(f"{RED}✘  Binance API error [{exc.code}]: {exc.message}{RESET}")
        sys.exit(3)

    except ConnectionError as exc:
        print(f"{RED}✘  Network error: {exc}{RESET}")
        sys.exit(4)

    except KeyboardInterrupt:
        print(f"\n{YELLOW}Aborted.{RESET}")
        sys.exit(0)


if __name__ == "__main__":
    main()
