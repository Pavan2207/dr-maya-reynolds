"""
Order placement logic for the trading bot.
"""
from typing import Optional, Dict, Any

from bot.client import BinanceClient, BinanceAPIException, NetworkException, ValidationException
from bot.validators import validate_order_inputs, ValidationError
from bot.logging_config import get_logger

logger = get_logger("trading_bot.orders")


class OrderResult:
    """Result of an order operation."""
    
    def __init__(
        self,
        success: bool,
        message: str,
        order_data: Optional[Dict[str, Any]] = None,
        error: Optional[str] = None
    ):
        self.success = success
        self.message = message
        self.order_data = order_data or {}
        self.error = error
    
    def __str__(self):
        if self.success:
            return f"✓ SUCCESS: {self.message}"
        else:
            return f"✗ FAILED: {self.message}"
    
    def to_dict(self):
        return {
            "success": self.success,
            "message": self.message,
            "order_data": self.order_data,
            "error": self.error
        }


class OrderManager:
    """Manager for placing and managing orders."""
    
    def __init__(self, client: BinanceClient):
        """
        Initialize the order manager.
        
        Args:
            client: Binance client instance
        """
        self.client = client
        logger.info("OrderManager initialized")
    
    def place_market_order(
        self,
        symbol: str,
        side: str,
        quantity: float
    ) -> OrderResult:
        """
        Place a market order.
        
        Args:
            symbol: Trading symbol
            side: Order side (BUY/SELL)
            quantity: Order quantity
        
        Returns:
            OrderResult with order details
        """
        logger.info(f"Placing MARKET order: {side} {quantity} {symbol}")
        
        # Validate inputs
        is_valid, error = validate_order_inputs(
            symbol=symbol,
            side=side,
            order_type="MARKET",
            quantity=str(quantity)
        )
        
        if not is_valid:
            logger.error(f"Validation failed: {error}")
            return OrderResult(
                success=False,
                message="Validation failed",
                error=error
            )
        
        try:
            # Get current price for logging
            try:
                current_price = self.client.get_ticker_price(symbol)
                logger.info(f"Current market price for {symbol}: {current_price}")
            except Exception as e:
                logger.warning(f"Could not fetch current price: {e}")
                current_price = None
            
            # Place the order
            response = self.client.create_order(
                symbol=symbol,
                side=side,
                order_type="MARKET",
                quantity=quantity
            )
            
            # Extract relevant information
            order_info = {
                "orderId": response.get("orderId"),
                "symbol": response.get("symbol"),
                "side": response.get("side"),
                "type": response.get("type"),
                "status": response.get("status"),
                "executedQty": response.get("executedQty"),
                "price": response.get("price"),
                "avgPrice": response.get("avgPrice"),
                "commission": response.get("commission"),
                "updateTime": response.get("updateTime")
            }
            
            message = f"Market order placed successfully! Order ID: {order_info['orderId']}, Status: {order_info['status']}"
            logger.info(message)
            
            return OrderResult(
                success=True,
                message=message,
                order_data=order_info
            )
            
        except ValidationException as e:
            error_msg = f"Validation error: {e.message}"
            logger.error(error_msg)
            return OrderResult(
                success=False,
                message="Order validation failed",
                error=error_msg
            )
        except BinanceAPIException as e:
            error_msg = f"API error: {e.message}"
            logger.error(error_msg)
            return OrderResult(
                success=False,
                message="API error occurred",
                error=error_msg
            )
        except NetworkException as e:
            error_msg = f"Network error: {e.message}"
            logger.error(error_msg)
            return OrderResult(
                success=False,
                message="Network error occurred",
                error=error_msg
            )
        except Exception as e:
            error_msg = f"Unexpected error: {str(e)}"
            logger.error(error_msg)
            return OrderResult(
                success=False,
                message="Unexpected error occurred",
                error=error_msg
            )
    
    def place_limit_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
        price: float,
        time_in_force: str = "GTC"
    ) -> OrderResult:
        """
        Place a limit order.
        
        Args:
            symbol: Trading symbol
            side: Order side (BUY/SELL)
            quantity: Order quantity
            price: Limit price
            time_in_force: Time in force (GTC, IOC, FOK)
        
        Returns:
            OrderResult with order details
        """
        logger.info(f"Placing LIMIT order: {side} {quantity} {symbol} @ {price}")
        
        # Validate inputs
        is_valid, error = validate_order_inputs(
            symbol=symbol,
            side=side,
            order_type="LIMIT",
            quantity=str(quantity),
            price=str(price),
            time_in_force=time_in_force
        )
        
        if not is_valid:
            logger.error(f"Validation failed: {error}")
            return OrderResult(
                success=False,
                message="Validation failed",
                error=error
            )
        
        try:
            # Place the order
            response = self.client.create_order(
                symbol=symbol,
                side=side,
                order_type="LIMIT",
                quantity=quantity,
                price=price,
                time_in_force=time_in_force
            )
            
            # Extract relevant information
            order_info = {
                "orderId": response.get("orderId"),
                "symbol": response.get("symbol"),
                "side": response.get("side"),
                "type": response.get("type"),
                "status": response.get("status"),
                "executedQty": response.get("executedQty"),
                "price": response.get("price"),
                "avgPrice": response.get("avgPrice"),
                "timeInForce": response.get("timeInForce"),
                "commission": response.get("commission"),
                "updateTime": response.get("updateTime")
            }
            
            message = f"Limit order placed successfully! Order ID: {order_info['orderId']}, Status: {order_info['status']}, Price: {price}"
            logger.info(message)
            
            return OrderResult(
                success=True,
                message=message,
                order_data=order_info
            )
            
        except ValidationException as e:
            error_msg = f"Validation error: {e.message}"
            logger.error(error_msg)
            return OrderResult(
                success=False,
                message="Order validation failed",
                error=error_msg
            )
        except BinanceAPIException as e:
            error_msg = f"API error: {e.message}"
            logger.error(error_msg)
            return OrderResult(
                success=False,
                message="API error occurred",
                error=error_msg
            )
        except NetworkException as e:
            error_msg = f"Network error: {e.message}"
            logger.error(error_msg)
            return OrderResult(
                success=False,
                message="Network error occurred",
                error=error_msg
            )
        except Exception as e:
            error_msg = f"Unexpected error: {str(e)}"
            logger.error(error_msg)
            return OrderResult(
                success=False,
                message="Unexpected error occurred",
                error=error_msg
            )
    
    def place_stop_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
        price: float,
        stop_price: float,
        time_in_force: str = "GTC"
    ) -> OrderResult:
        """
        Place a stop order.
        
        Args:
            symbol: Trading symbol
            side: Order side (BUY/SELL)
            quantity: Order quantity
            price: Limit price
            stop_price: Stop price
            time_in_force: Time in force (GTC, IOC, FOK)
        
        Returns:
            OrderResult with order details
        """
        logger.info(f"Placing STOP order: {side} {quantity} {symbol} @ {price}, stop: {stop_price}")
        
        # Validate inputs
        is_valid, error = validate_order_inputs(
            symbol=symbol,
            side=side,
            order_type="STOP",
            quantity=str(quantity),
            price=str(price),
            stop_price=str(stop_price),
            time_in_force=time_in_force
        )
        
        if not is_valid:
            logger.error(f"Validation failed: {error}")
            return OrderResult(
                success=False,
                message="Validation failed",
                error=error
            )
        
        try:
            # Place the order
            response = self.client.create_order(
                symbol=symbol,
                side=side,
                order_type="STOP",
                quantity=quantity,
                price=price,
                stop_price=stop_price,
                time_in_force=time_in_force
            )
            
            # Extract relevant information
            order_info = {
                "orderId": response.get("orderId"),
                "symbol": response.get("symbol"),
                "side": response.get("side"),
                "type": response.get("type"),
                "status": response.get("status"),
                "executedQty": response.get("executedQty"),
                "price": response.get("price"),
                "stopPrice": response.get("stopPrice"),
                "timeInForce": response.get("timeInForce"),
                "commission": response.get("commission"),
                "updateTime": response.get("updateTime")
            }
            
            message = f"Stop order placed successfully! Order ID: {order_info['orderId']}, Status: {order_info['status']}"
            logger.info(message)
            
            return OrderResult(
                success=True,
                message=message,
                order_data=order_info
            )
            
        except ValidationException as e:
            error_msg = f"Validation error: {e.message}"
            logger.error(error_msg)
            return OrderResult(
                success=False,
                message="Order validation failed",
                error=error_msg
            )
        except BinanceAPIException as e:
            error_msg = f"API error: {e.message}"
            logger.error(error_msg)
            return OrderResult(
                success=False,
                message="API error occurred",
                error=error_msg
            )
        except NetworkException as e:
            error_msg = f"Network error: {e.message}"
            logger.error(error_msg)
            return OrderResult(
                success=False,
                message="Network error occurred",
                error=error_msg
            )
        except Exception as e:
            error_msg = f"Unexpected error: {str(e)}"
            logger.error(error_msg)
            return OrderResult(
                success=False,
                message="Unexpected error occurred",
                error=error_msg
            )
    
    def get_order_status(self, symbol: str, order_id: int) -> OrderResult:
        """
        Get order status.
        
        Args:
            symbol: Trading symbol
            order_id: Order ID
        
        Returns:
            OrderResult with order details
        """
        logger.info(f"Getting order status: {symbol} #{order_id}")
        
        try:
            response = self.client.get_order(symbol=symbol, order_id=order_id)
            
            order_info = {
                "orderId": response.get("orderId"),
                "symbol": response.get("symbol"),
                "side": response.get("side"),
                "type": response.get("type"),
                "status": response.get("status"),
                "executedQty": response.get("executedQty"),
                "price": response.get("price"),
                "avgPrice": response.get("avgPrice")
            }
            
            message = f"Order status: {order_info['status']}"
            
            return OrderResult(
                success=True,
                message=message,
                order_data=order_info
            )
            
        except BinanceAPIException as e:
            error_msg = f"API error: {e.message}"
            logger.error(error_msg)
            return OrderResult(
                success=False,
                message="Failed to get order status",
                error=error_msg
            )
        except NetworkException as e:
            error_msg = f"Network error: {e.message}"
            logger.error(error_msg)
            return OrderResult(
                success=False,
                message="Network error occurred",
                error=error_msg
            )
        except Exception as e:
            error_msg = f"Unexpected error: {str(e)}"
            logger.error(error_msg)
            return OrderResult(
                success=False,
                message="Unexpected error occurred",
                error=error_msg
            )
    
    def cancel_order(self, symbol: str, order_id: int) -> OrderResult:
        """
        Cancel an order.
        
        Args:
            symbol: Trading symbol
            order_id: Order ID
        
        Returns:
            OrderResult with cancellation details
        """
        logger.info(f"Cancelling order: {symbol} #{order_id}")
        
        try:
            response = self.client.cancel_order(symbol=symbol, order_id=order_id)
            
            message = f"Order cancelled: {response.get('orderId')}, Status: {response.get('status')}"
            
            return OrderResult(
                success=True,
                message=message,
                order_data=response
            )
            
        except BinanceAPIException as e:
            error_msg = f"API error: {e.message}"
            logger.error(error_msg)
            return OrderResult(
                success=False,
                message="Failed to cancel order",
                error=error_msg
            )
        except NetworkException as e:
            error_msg = f"Network error: {e.message}"
            logger.error(error_msg)
            return OrderResult(
                success=False,
                message="Network error occurred",
                error=error_msg
            )
        except Exception as e:
            error_msg = f"Unexpected error: {str(e)}"
            logger.error(error_msg)
            return OrderResult(
                success=False,
                message="Unexpected error occurred",
                error=error_msg
            )


def format_order_summary(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None,
    stop_price: Optional[float] = None
) -> str:
    """
    Format order request summary.
    
    Args:
        symbol: Trading symbol
        side: Order side
        order_type: Order type
        quantity: Order quantity
        price: Order price (optional)
        stop_price: Stop price (optional)
    
    Returns:
        Formatted summary string
    """
    summary = f"\n{'='*50}\n"
    summary += f"ORDER REQUEST SUMMARY\n"
    summary += f"{'='*50}\n"
    summary += f"Symbol:      {symbol}\n"
    summary += f"Side:        {side}\n"
    summary += f"Type:        {order_type}\n"
    summary += f"Quantity:    {quantity}\n"
    
    if price:
        summary += f"Price:       {price}\n"
    
    if stop_price:
        summary += f"Stop Price:  {stop_price}\n"
    
    summary += f"{'='*50}\n"
    
    return summary


def format_order_response(result: OrderResult) -> str:
    """
    Format order response for display.
    
    Args:
        result: OrderResult object
    
    Returns:
        Formatted response string
    """
    output = f"\n{'='*50}\n"
    output += f"ORDER RESPONSE\n"
    output += f"{'='*50}\n"
    
    if result.success:
        output += f"Status:      SUCCESS ✓\n"
        output += f"Message:     {result.message}\n"
        
        if result.order_data:
            output += f"\nOrder Details:\n"
            for key, value in result.order_data.items():
                if value is not None:
                    output += f"  {key}: {value}\n"
    else:
        output += f"Status:      FAILED ✗\n"
        output += f"Message:     {result.message}\n"
        
        if result.error:
            output += f"Error:       {result.error}\n"
    
    output += f"{'='*50}\n"
    
    return output
