import logging
from decimal import Decimal
from typing import Optional

from .client import BinanceClient, BinanceAPIError
from .validators import (
    ValidationError,
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
    validate_stop_price,
)

logger = logging.getLogger("trading_bot.orders")


def place_order(
    client: BinanceClient,
    symbol: str,
    side: str,
    order_type: str,
    quantity: str,
    price: Optional[str] = None,
    stop_price: Optional[str] = None,
) -> dict:
    """Validate inputs and delegate to the Binance client."""

    # --- validate ---
    sym = validate_symbol(symbol)
    sd = validate_side(side)
    ot = validate_order_type(order_type)
    qty = validate_quantity(quantity)
    prc = validate_price(price, ot)
    stp = validate_stop_price(stop_price, ot)

    logger.info(
        "Order validated | symbol=%s side=%s type=%s qty=%s price=%s stop=%s",
        sym, sd, ot, qty, prc, stp,
    )

    return client.place_order(
        symbol=sym,
        side=sd,
        order_type=ot,
        quantity=qty,
        price=prc,
        stop_price=stp,
    )
