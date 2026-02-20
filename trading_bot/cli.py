#!/usr/bin/env python3
"""
CLI entry point for the Binance Futures Trading Bot.
"""
import sys
import argparse
from typing import Optional

from bot.logging_config import setup_logging, get_logger
from bot.client import BinanceClient, BinanceAPIException, NetworkException
from bot.orders import OrderManager, format_order_summary, format_order_response
from bot.validators import ValidationError

# Set up logging
setup_logging()
logger = get_logger("trading_bot.cli")


def create_parser() -> argparse.ArgumentParser:
    """
    Create the argument parser.
    
    Returns:
        Configured ArgumentParser
    """
    parser = argparse.ArgumentParser(
        description="Binance Futures Trading Bot - Testnet",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Place a market buy order
  python cli.py order --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
  
  # Place a limit sell order
  python cli.py order --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.5 --price 2000
  
  # Check account balance
  python cli.py balance
  
  # Get current price
  python cli.py price --symbol BTCUSDT
  
  # Get open orders
  python cli.py open-orders
        """
    )
    
    # Add global arguments
    parser.add_argument(
        "--api-key",
        type=str,
        default="",
        help="Binance API key (optional for public endpoints)"
    )
    parser.add_argument(
        "--api-secret",
        type=str,
        default="",
        help="Binance API secret (required for trading)"
    )
    parser.add_argument(
        "--testnet",
        action="store_true",
        default=True,
        help="Use testnet (default: True)"
    )
    parser.add_argument(
        "--debug",
        action="store_true",
        help="Enable debug logging"
    )
    
    # Create subparsers
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Order command
    order_parser = subparsers.add_parser("order", help="Place an order")
    order_parser.add_argument(
        "--symbol", "-s",
        type=str,
        required=True,
        help="Trading symbol (e.g., BTCUSDT, ETHUSDT)"
    )
    order_parser.add_argument(
        "--side", "-S",
        type=str,
        required=True,
        choices=["BUY", "SELL", "buy", "sell"],
        help="Order side: BUY or SELL"
    )
    order_parser.add_argument(
        "--type", "-t",
        type=str,
        required=True,
        choices=["MARKET", "LIMIT", "STOP", "MARKET", "LIMIT", "STOP"],
        help="Order type: MARKET, LIMIT, or STOP"
    )
    order_parser.add_argument(
        "--quantity", "-q",
        type=str,
        required=True,
        help="Order quantity"
    )
    order_parser.add_argument(
        "--price", "-p",
        type=str,
        default=None,
        help="Limit price (required for LIMIT orders)"
    )
    order_parser.add_argument(
        "--stop-price",
        type=str,
        default=None,
        help="Stop price (required for STOP orders)"
    )
    order_parser.add_argument(
        "--time-in-force", "-T",
        type=str,
        default="GTC",
        choices=["GTC", "IOC", "FOK"],
        help="Time in force: GTC, IOC, or FOK (default: GTC)"
    )
    
    # Balance command
    balance_parser = subparsers.add_parser("balance", help="Check account balance")
    balance_parser.add_argument(
        "--asset", "-a",
        type=str,
        default="USDT",
        help="Asset to check (default: USDT)"
    )
    
    # Price command
    price_parser = subparsers.add_parser("price", help="Get current price")
    price_parser.add_argument(
        "--symbol", "-s",
        type=str,
        required=True,
        help="Trading symbol (e.g., BTCUSDT)"
    )
    
    # Mark price command
    markprice_parser = subparsers.add_parser("mark-price", help="Get mark price")
    markprice_parser.add_argument(
        "--symbol", "-s",
        type=str,
        required=True,
        help="Trading symbol (e.g., BTCUSDT)"
    )
    
    # Open orders command
    open_parser = subparsers.add_parser("open-orders", help="Get open orders")
    open_parser.add_argument(
        "--symbol", "-s",
        type=str,
        help="Filter by symbol (optional)"
    )
    
    # Cancel order command
    cancel_parser = subparsers.add_parser("cancel", help="Cancel an order")
    cancel_parser.add_argument(
        "--symbol", "-s",
        type=str,
        required=True,
        help="Trading symbol"
    )
    cancel_parser.add_argument(
        "--order-id", "-i",
        type=int,
        required=True,
        help="Order ID to cancel"
    )
    
    # Get order status command
    status_parser = subparsers.add_parser("status", help="Get order status")
    status_parser.add_argument(
        "--symbol", "-s",
        type=str,
        required=True,
        help="Trading symbol"
    )
    status_parser.add_argument(
        "--order-id", "-i",
        type=int,
        required=True,
        help="Order ID"
    )
    
    # Server time command
    subparsers.add_parser("time", help="Get server time")
    
    # Exchange info command
    subparsers.add_parser("exchange-info", help="Get exchange information")
    
    # Interactive mode
    subparsers.add_parser("interactive", help="Start interactive mode")
    
    return parser


def handle_order(args, client: BinanceClient) -> int:
    """
    Handle order placement.
    
    Args:
        args: Parsed arguments
        client: Binance client
    
    Returns:
        Exit code (0 for success, 1 for failure)
    """
    order_manager = OrderManager(client)
    
    # Normalize inputs
    symbol = args.symbol.upper()
    side = args.side.upper()
    order_type = args.type.upper()
    quantity = args.quantity
    
    # Parse quantity as float
    try:
        quantity = float(quantity)
    except ValueError:
        print("Error: Invalid quantity format")
        return 1
    
    # Parse price if provided
    price = None
    if args.price:
        try:
            price = float(args.price)
        except ValueError:
            print("Error: Invalid price format")
            return 1
    
    # Parse stop price if provided
    stop_price = None
    if args.stop_price:
        try:
            stop_price = float(args.stop_price)
        except ValueError:
            print("Error: Invalid stop price format")
            return 1
    
    # Print order summary
    print(format_order_summary(
        symbol=symbol,
        side=side,
        order_type=order_type,
        quantity=quantity,
        price=price,
        stop_price=stop_price
    ))
    
    # Place order based on type
    if order_type == "MARKET":
        result = order_manager.place_market_order(
            symbol=symbol,
            side=side,
            quantity=quantity
        )
    elif order_type == "LIMIT":
        if price is None:
            print("Error: Price is required for LIMIT orders")
            return 1
        result = order_manager.place_limit_order(
            symbol=symbol,
            side=side,
            quantity=quantity,
            price=price,
            time_in_force=args.time_in_force
        )
    elif order_type == "STOP":
        if price is None:
            print("Error: Price is required for STOP orders")
            return 1
        if stop_price is None:
            print("Error: Stop price is required for STOP orders")
            return 1
        result = order_manager.place_stop_order(
            symbol=symbol,
            side=side,
            quantity=quantity,
            price=price,
            stop_price=stop_price,
            time_in_force=args.time_in_force
        )
    else:
        print(f"Error: Unsupported order type: {order_type}")
        return 1
    
    # Print result
    print(format_order_response(result))
    
    return 0 if result.success else 1


def handle_balance(args, client: BinanceClient) -> int:
    """
    Handle balance check.
    
    Args:
        args: Parsed arguments
        client: Binance client
    
    Returns:
        Exit code
    """
    try:
        balance = client.get_balance(args.asset)
        if balance is not None:
            print(f"\n{'='*40}")
            print(f"Balance for {args.asset}: {balance}")
            print(f"{'='*40}\n")
            return 0
        else:
            print(f"Could not get balance for {args.asset}")
            return 1
    except Exception as e:
        print(f"Error: {e}")
        return 1


def handle_price(args, client: BinanceClient) -> int:
    """
    Handle price check.
    
    Args:
        args: Parsed arguments
        client: Binance client
    
    Returns:
        Exit code
    """
    try:
        price = client.get_ticker_price(args.symbol)
        print(f"\n{'='*40}")
        print(f"Current price for {args.symbol.upper()}: {price}")
        print(f"{'='*40}\n")
        return 0
    except Exception as e:
        print(f"Error: {e}")
        return 1


def handle_mark_price(args, client: BinanceClient) -> int:
    """
    Handle mark price check.
    
    Args:
        args: Parsed arguments
        client: Binance client
    
    Returns:
        Exit code
    """
    try:
        price = client.get_mark_price(args.symbol)
        print(f"\n{'='*40}")
        print(f"Mark price for {args.symbol.upper()}: {price}")
        print(f"{'='*40}\n")
        return 0
    except Exception as e:
        print(f"Error: {e}")
        return 1


def handle_open_orders(args, client: BinanceClient) -> int:
    """
    Handle open orders check.
    
    Args:
        args: Parsed arguments
        client: Binance client
    
    Returns:
        Exit code
    """
    try:
        orders = client.get_open_orders(args.symbol if args.symbol else None)
        
        if not orders:
            print("\nNo open orders")
            return 0
        
        print(f"\n{'='*60}")
        print(f"Open Orders ({len(orders)})")
        print(f"{'='*60}")
        
        for order in orders:
            print(f"\nOrder ID: {order.get('orderId')}")
            print(f"  Symbol:     {order.get('symbol')}")
            print(f"  Side:       {order.get('side')}")
            print(f"  Type:       {order.get('type')}")
            print(f"  Quantity:   {order.get('origQty')}")
            print(f"  Executed:   {order.get('executedQty')}")
            print(f"  Price:      {order.get('price')}")
            print(f"  Status:     {order.get('status')}")
        
        print(f"\n{'='*60}\n")
        
        return 0
    except Exception as e:
        print(f"Error: {e}")
        return 1


def handle_cancel(args, client: BinanceClient) -> int:
    """
    Handle order cancellation.
    
    Args:
        args: Parsed arguments
        client: Binance client
    
    Returns:
        Exit code
    """
    order_manager = OrderManager(client)
    
    result = order_manager.cancel_order(args.symbol.upper(), args.order_id)
    print(format_order_response(result))
    
    return 0 if result.success else 1


def handle_status(args, client: BinanceClient) -> int:
    """
    Handle order status check.
    
    Args:
        args: Parsed arguments
        client: Binance client
    
    Returns:
        Exit code
    """
    order_manager = OrderManager(client)
    
    result = order_manager.get_order_status(args.symbol.upper(), args.order_id)
    print(format_order_response(result))
    
    return 0 if result.success else 1


def handle_time(args, client: BinanceClient) -> int:
    """
    Handle server time check.
    
    Args:
        args: Parsed arguments
        client: Binance client
    
    Returns:
        Exit code
    """
    try:
        import datetime
        data = client.get_server_time()
        server_time = data.get("serverTime", 0) // 1000
        dt = datetime.datetime.fromtimestamp(server_time)
        
        print(f"\n{'='*40}")
        print(f"Server Time: {dt}")
        print(f"Timestamp:   {data.get('serverTime')}")
        print(f"{'='*40}\n")
        
        return 0
    except Exception as e:
        print(f"Error: {e}")
        return 1


def handle_exchange_info(args, client: BinanceClient) -> int:
    """
    Handle exchange info check.
    
    Args:
        args: Parsed arguments
        client: Binance client
    
    Returns:
        Exit code
    """
    try:
        data = client.get_exchange_info()
        
        print(f"\n{'='*40}")
        print(f"Exchange: {data.get('exchangeId')}")
        print(f"Symbols: {len(data.get('symbols', []))}")
        print(f"{'='*40}\n")
        
        return 0
    except Exception as e:
        print(f"Error: {e}")
        return 1


def interactive_mode(client: BinanceClient):
    """
    Run interactive mode.
    
    Args:
        client: Binance client
    """
    print("\n" + "="*50)
    print("BINANCE FUTURES TRADING BOT - INTERACTIVE MODE")
    print("="*50)
    print("Commands: order, balance, price, mark-price, open-orders, cancel, status, time, quit")
    print()
    
    while True:
        try:
            cmd = input("> ").strip().lower()
            
            if cmd in ["quit", "exit", "q"]:
                print("Goodbye!")
                break
            
            if not cmd:
                continue
            
            # Simple command parsing
            parts = cmd.split()
            command = parts[0]
            
            if command == "balance":
                asset = input("Enter asset [USDT]: ").strip() or "USDT"
                handle_balance(argparse.Namespace(asset=asset), client)
            
            elif command == "price":
                symbol = input("Enter symbol: ").strip().upper()
                if symbol:
                    handle_price(argparse.Namespace(symbol=symbol), client)
            
            elif command == "mark-price":
                symbol = input("Enter symbol: ").strip().upper()
                if symbol:
                    handle_mark_price(argparse.Namespace(symbol=symbol), client)
            
            elif command == "time":
                handle_time(argparse.Namespace(), client)
            
            elif command == "exchange-info":
                handle_exchange_info(argparse.Namespace(), client)
            
            elif command == "open-orders":
                symbol = input("Enter symbol (optional): ").strip().upper()
                handle_open_orders(argparse.Namespace(symbol=symbol if symbol else None), client)
            
            else:
                print("Unknown command. Type 'quit' to exit.")
        
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")


def main():
    """Main entry point."""
    parser = create_parser()
    args = parser.parse_args()
    
    # Handle no command
    if not args.command:
        parser.print_help()
        return 0
    
    # Handle interactive mode
    if args.command == "interactive":
        client = BinanceClient(
            api_key=args.api_key,
            api_secret=args.api_secret,
            testnet=args.testnet
        )
        interactive_mode(client)
        return 0
    
    # Create client
    client = BinanceClient(
        api_key=args.api_key,
        api_secret=args.api_secret,
        testnet=args.testnet
    )
    
    # Route to appropriate handler
    handlers = {
        "order": handle_order,
        "balance": handle_balance,
        "price": handle_price,
        "mark-price": handle_mark_price,
        "open-orders": handle_open_orders,
        "cancel": handle_cancel,
        "status": handle_status,
        "time": handle_time,
        "exchange-info": handle_exchange_info
    }
    
    handler = handlers.get(args.command)
    if handler:
        return handler(args, client)
    else:
        print(f"Unknown command: {args.command}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
