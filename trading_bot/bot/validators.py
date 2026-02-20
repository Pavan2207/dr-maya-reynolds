"""
Input validation for trading bot.
"""
import re
from typing import Optional, Tuple

from bot.logging_config import get_logger

logger = get_logger("trading_bot.validators")


class ValidationError(Exception):
    """Custom exception for validation errors."""
    pass


def validate_symbol(symbol: str) -> Tuple[bool, Optional[str]]:
    """
    Validate trading symbol.
    
    Args:
        symbol: Trading symbol (e.g., BTCUSDT)
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not symbol:
        return False, "Symbol cannot be empty"
    
    symbol = symbol.upper()
    
    # Check if symbol follows standard pattern (e.g., BTCUSDT, ETHUSDT)
    if not re.match(r'^[A-Z]{2,10}USDT$', symbol):
        # Allow some common patterns
        if not re.match(r'^[A-Z]{2,10}[A-Z]{2,10}$', symbol):
            return False, "Invalid symbol format. Example: BTCUSDT"
    
    return True, None


def validate_side(side: str) -> Tuple[bool, Optional[str]]:
    """
    Validate order side.
    
    Args:
        side: Order side (BUY or SELL)
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not side:
        return False, "Side cannot be empty"
    
    side = side.upper()
    
    if side not in ["BUY", "SELL"]:
        return False, "Side must be BUY or SELL"
    
    return True, None


def validate_order_type(order_type: str) -> Tuple[bool, Optional[str]]:
    """
    Validate order type.
    
    Args:
        order_type: Order type (MARKET, LIMIT, STOP, etc.)
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not order_type:
        return False, "Order type cannot be empty"
    
    order_type = order_type.upper()
    
    valid_types = ["MARKET", "LIMIT", "STOP", "STOP_MARKET", "TAKE_PROFIT", "TAKE_PROFIT_MARKET"]
    
    if order_type not in valid_types:
        return False, f"Invalid order type. Must be one of: {', '.join(valid_types)}"
    
    return True, None


def validate_quantity(quantity: str) -> Tuple[bool, Optional[float], Optional[str]]:
    """
    Validate order quantity.
    
    Args:
        quantity: Quantity as string
    
    Returns:
        Tuple of (is_valid, quantity_value, error_message)
    """
    if not quantity:
        return False, None, "Quantity cannot be empty"
    
    try:
        qty = float(quantity)
        if qty <= 0:
            return False, None, "Quantity must be positive"
        if qty < 0.001:
            return False, None, "Quantity must be at least 0.001"
        return True, qty, None
    except ValueError:
        return False, None, "Quantity must be a valid number"


def validate_price(price: str) -> Tuple[bool, Optional[float], Optional[str]]:
    """
    Validate order price.
    
    Args:
        price: Price as string
    
    Returns:
        Tuple of (is_valid, price_value, error_message)
    """
    if not price:
        return False, None, "Price cannot be empty"
    
    try:
        price_val = float(price)
        if price_val <= 0:
            return False, None, "Price must be positive"
        return True, price_val, None
    except ValueError:
        return False, None, "Price must be a valid number"


def validate_stop_price(stop_price: str) -> Tuple[bool, Optional[float], Optional[str]]:
    """
    Validate stop price.
    
    Args:
        stop_price: Stop price as string
    
    Returns:
        Tuple of (is_valid, stop_price_value, error_message)
    """
    if not stop_price:
        return False, None, "Stop price cannot be empty"
    
    try:
        stop_val = float(stop_price)
        if stop_val <= 0:
            return False, None, "Stop price must be positive"
        return True, stop_val, None
    except ValueError:
        return False, None, "Stop price must be a valid number"


def validate_time_in_force(tif: str) -> Tuple[bool, Optional[str], Optional[str]]:
    """
    Validate time in force.
    
    Args:
        tif: Time in force as string
    
    Returns:
        Tuple of (is_valid, tif_value, error_message)
    """
    if not tif:
        return True, "GTC", None  # Default value
    
    tif = tif.upper()
    
    valid_tif = ["GTC", "IOC", "FOK"]
    
    if tif not in valid_tif:
        return False, None, f"Time in force must be one of: {', '.join(valid_tif)}"
    
    return True, tif, None


def validate_api_credentials(api_key: str, api_secret: str) -> Tuple[bool, Optional[str]]:
    """
    Validate API credentials format.
    
    Args:
        api_key: API key
        api_secret: API secret
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not api_key:
        return False, "API key cannot be empty"
    
    if not api_secret:
        return False, "API secret cannot be empty"
    
    if len(api_key) < 10:
        return False, "API key seems too short"
    
    if len(api_secret) < 10:
        return False, "API secret seems too short"
    
    return True, None


def validate_order_inputs(
    symbol: str,
    side: str,
    order_type: str,
    quantity: str,
    price: Optional[str] = None,
    stop_price: Optional[str] = None,
    time_in_force: Optional[str] = None
) -> Tuple[bool, Optional[str]]:
    """
    Validate all order inputs together.
    
    Args:
        symbol: Trading symbol
        side: Order side
        order_type: Order type
        quantity: Order quantity
        price: Order price (optional)
        stop_price: Stop price (optional)
        time_in_force: Time in force (optional)
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    # Validate symbol
    is_valid, error = validate_symbol(symbol)
    if not is_valid:
        logger.error(f"Symbol validation failed: {error}")
        return False, error
    
    # Validate side
    is_valid, error = validate_side(side)
    if not is_valid:
        logger.error(f"Side validation failed: {error}")
        return False, error
    
    # Validate order type
    is_valid, error = validate_order_type(order_type)
    if not is_valid:
        logger.error(f"Order type validation failed: {error}")
        return False, error
    
    # Validate quantity
    is_valid, _, error = validate_quantity(quantity)
    if not is_valid:
        logger.error(f"Quantity validation failed: {error}")
        return False, error
    
    # Validate price for LIMIT orders
    order_type_upper = order_type.upper()
    if order_type_upper == "LIMIT":
        if not price:
            error = "Price is required for LIMIT orders"
            logger.error(f"Price validation failed: {error}")
            return False, error
        is_valid, _, error = validate_price(price)
        if not is_valid:
            logger.error(f"Price validation failed: {error}")
            return False, error
    
    # Validate price for STOP orders
    if order_type_upper == "STOP":
        if not price:
            error = "Price is required for STOP orders"
            logger.error(f"Price validation failed: {error}")
            return False, error
        is_valid, _, error = validate_price(price)
        if not is_valid:
            logger.error(f"Price validation failed: {error}")
            return False, error
        
        if not stop_price:
            error = "Stop price is required for STOP orders"
            logger.error(f"Stop price validation failed: {error}")
            return False, error
        is_valid, _, error = validate_stop_price(stop_price)
        if not is_valid:
            logger.error(f"Stop price validation failed: {error}")
            return False, error
    
    # Validate time in force
    if time_in_force:
        is_valid, _, error = validate_time_in_force(time_in_force)
        if not is_valid:
            logger.error(f"Time in force validation failed: {error}")
            return False, error
    
    logger.info("All validations passed")
    return True, None
