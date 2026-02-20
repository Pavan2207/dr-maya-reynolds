"""
Binance Futures Testnet Client
Wrapper for interacting with Binance Futures Testnet API using direct REST calls
"""
import time
import hmac
import hashlib
import requests
from typing import Optional, Dict, Any, List
from urllib.parse import urlencode

from bot.logging_config import get_logger

logger = get_logger("trading_bot.client")


class BinanceClient:
    """
    Client for interacting with Binance Futures Testnet API.
    Uses direct REST calls for better control over authentication.
    """
    
    BASE_URL = "https://testnet.binancefuture.com"
    
    def __init__(self, api_key: str = "", api_secret: str = "", testnet: bool = True):
        """
        Initialize the Binance Futures client.
        
        Args:
            api_key: Binance API key
            api_secret: Binance API secret
            testnet: Whether to use testnet (default: True)
        """
        self.api_key = api_key
        self.api_secret = api_secret
        self.testnet = testnet
        self.base_url = self.BASE_URL if testnet else "https://fapi.binance.com"
        
        self.session = requests.Session()
        self.session.headers.update({
            "Content-Type": "application/json",
            "User-Agent": "TradingBot/1.0"
        })
        if api_key:
            self.session.headers["X-MBX-APIKEY"] = api_key
        
        logger.info(f"BinanceClient initialized with base URL: {self.base_url}")
    
    def _generate_signature(self, params: Dict[str, Any]) -> str:
        """
        Generate HMAC SHA256 signature for the request.
        
        Args:
            params: Request parameters
        
        Returns:
            Signature string
        """
        query_string = urlencode(sorted(params.items()))
        signature = hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
        return signature
    
    def _make_request(
        self, 
        method: str, 
        endpoint: str, 
        params: Optional[Dict[str, Any]] = None,
        signed: bool = False
    ) -> Dict[str, Any]:
        """
        Make an API request to Binance.
        
        Args:
            method: HTTP method (GET, POST, DELETE)
            endpoint: API endpoint
            params: Request parameters
            signed: Whether the request requires signature
        
        Returns:
            Response data as dictionary
        
        Raises:
            BinanceAPIException: If API returns an error
            NetworkException: If network request fails
        """
        url = f"{self.base_url}{endpoint}"
        
        # Build request params
        if params is None:
            params = {}
        
        # Add timestamp if signed request
        if signed:
            params["timestamp"] = int(time.time() * 1000)
            params["signature"] = self._generate_signature(params)
        
        # Log the request
        logger.info(f"API Request: {method} {url}")
        logger.debug(f"Request params: {params}")
        
        try:
            if method == "GET":
                response = self.session.get(url, params=params, timeout=30)
            elif method == "POST":
                response = self.session.post(url, params=params, timeout=30)
            elif method == "DELETE":
                response = self.session.delete(url, params=params, timeout=30)
            else:
                raise ValueError(f"Unsupported HTTP method: {method}")
            
            # Log the response
            logger.info(f"API Response Status: {response.status_code}")
            logger.debug(f"Response body: {response.text}")
            
            # Check for HTTP errors
            response.raise_for_status()
            
            # Parse JSON response
            data = response.json()
            
            # Check for API errors
            if isinstance(data, dict) and "code" in data and "msg" in data:
                error_msg = data.get("msg", "Unknown API error")
                logger.error(f"API Error: code={data.get('code')}, msg={error_msg}")
                raise BinanceAPIException(
                    code=data.get("code"),
                    message=error_msg
                )
            
            return data
            
        except requests.exceptions.Timeout:
            logger.error(f"Request timeout: {method} {endpoint}")
            raise NetworkException("Request timed out")
        except requests.exceptions.ConnectionError as e:
            logger.error(f"Connection error: {e}")
            raise NetworkException(f"Connection failed: {e}")
        except requests.exceptions.HTTPError as e:
            logger.error(f"HTTP error: {e}")
            raise NetworkException(f"HTTP error: {e}")
        except Exception as e:
            logger.error(f"Request failed: {e}")
            raise NetworkException(f"Request failed: {e}")
    
    def get_server_time(self) -> Dict[str, Any]:
        """
        Get server time.
        
        Returns:
            Server time information
        """
        logger.info("Fetching server time")
        return self._make_request("GET", "/fapi/v1/time")
    
    def get_exchange_info(self) -> Dict[str, Any]:
        """
        Get exchange information.
        
        Returns:
            Exchange information
        """
        logger.info("Fetching exchange information")
        return self._make_request("GET", "/fapi/v1/exchangeInfo")
    
    def get_symbol_info(self, symbol: str) -> Optional[Dict[str, Any]]:
        """
        Get information for a specific symbol.
        
        Args:
            symbol: Trading symbol (e.g., 'BTCUSDT')
        
        Returns:
            Symbol information or None if not found
        """
        logger.info(f"Fetching symbol info for: {symbol}")
        exchange_info = self.get_exchange_info()
        
        for sym in exchange_info.get("symbols", []):
            if sym.get("symbol") == symbol.upper():
                return sym
        
        return None
    
    def get_account(self) -> Dict[str, Any]:
        """
        Get account information.
        
        Returns:
            Account information
        """
        logger.info("Fetching account information")
        return self._make_request("GET", "/fapi/v2/account", signed=True)
    
    def get_balance(self, asset: str = "USDT") -> Optional[float]:
        """
        Get balance for a specific asset.
        
        Args:
            asset: Asset symbol (default: USDT)
        
        Returns:
            Available balance or None
        """
        logger.info(f"Fetching balance for: {asset}")
        
        try:
            account = self._make_request("GET", "/fapi/v2/account", signed=True)
            
            for balance in account.get("assets", []):
                if balance.get("asset") == asset:
                    return float(balance.get("availableBalance", 0))
        except Exception as e:
            logger.error(f"Failed to get balance: {e}")
        
        return None
    
    def get_position_info(self, symbol: str) -> List[Dict[str, Any]]:
        """
        Get position information for a symbol.
        
        Args:
            symbol: Trading symbol
        
        Returns:
            Position information
        """
        logger.info(f"Fetching position info for: {symbol}")
        params = {"symbol": symbol.upper()}
        return self._make_request("GET", "/fapi/v2/positionRisk", params=params, signed=True)
    
    def create_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: Optional[float] = None,
        stop_price: Optional[float] = None,
        time_in_force: str = "GTC"
    ) -> Dict[str, Any]:
        """
        Create a new order on Binance Futures.
        
        Args:
            symbol: Trading symbol (e.g., 'BTCUSDT')
            side: Order side ('BUY' or 'SELL')
            order_type: Order type ('MARKET', 'LIMIT', 'STOP')
            quantity: Order quantity
            price: Order price (required for LIMIT, STOP orders)
            stop_price: Stop price (required for STOP orders)
            time_in_force: Time in force ('GTC', 'IOC', 'FOK')
        
        Returns:
            Order response
        
        Raises:
            BinanceAPIException: If API returns an error
            ValidationException: If parameters are invalid
        """
        # Validate inputs
        symbol = symbol.upper()
        side = side.upper()
        order_type = order_type.upper()
        
        if side not in ["BUY", "SELL"]:
            raise ValidationException(f"Invalid side: {side}. Must be BUY or SELL")
        
        if order_type not in ["MARKET", "LIMIT", "STOP"]:
            raise ValidationException(f"Invalid order type: {order_type}")
        
        if quantity <= 0:
            raise ValidationException(f"Invalid quantity: {quantity}. Must be positive")
        
        if order_type in ["LIMIT", "STOP"] and price is None:
            raise ValidationException(f"Price is required for {order_type} orders")
        
        if order_type == "STOP" and stop_price is None:
            raise ValidationException("Stop price is required for STOP orders")
        
        # Build order parameters
        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }
        
        # Add price for limit orders
        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = time_in_force
        
        # Add stop price for stop orders
        if order_type == "STOP":
            params["price"] = price
            params["stopPrice"] = stop_price
        
        logger.info(f"Creating order: {params}")
        
        response = self._make_request("POST", "/fapi/v1/order", params=params, signed=True)
        
        logger.info(f"Order created successfully: orderId={response.get('orderId')}, status={response.get('status')}")
        
        return response
    
    def get_order(
        self,
        symbol: str,
        order_id: Optional[int] = None,
        orig_client_order_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Get order details.
        
        Args:
            symbol: Trading symbol
            order_id: Order ID
            orig_client_order_id: Client order ID
        
        Returns:
            Order information
        """
        params = {
            "symbol": symbol.upper(),
        }
        
        if order_id:
            params["orderId"] = order_id
        if orig_client_order_id:
            params["origClientOrderId"] = orig_client_order_id
        
        logger.info(f"Fetching order: {params}")
        
        return self._make_request("GET", "/fapi/v1/order", params=params, signed=True)
    
    def cancel_order(
        self,
        symbol: str,
        order_id: Optional[int] = None,
        orig_client_order_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Cancel an order.
        
        Args:
            symbol: Trading symbol
            order_id: Order ID
            orig_client_order_id: Client order ID
        
        Returns:
            Cancellation result
        """
        params = {
            "symbol": symbol.upper(),
        }
        
        if order_id:
            params["orderId"] = order_id
        if orig_client_order_id:
            params["origClientOrderId"] = orig_client_order_id
        
        logger.info(f"Cancelling order: {params}")
        
        return self._make_request("DELETE", "/fapi/v1/order", params=params, signed=True)
    
    def get_open_orders(self, symbol: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Get all open orders.
        
        Args:
            symbol: Trading symbol (optional)
        
        Returns:
            List of open orders
        """
        params = {}
        
        if symbol:
            params["symbol"] = symbol.upper()
        
        logger.info(f"Fetching open orders for: {symbol or 'all'}")
        
        return self._make_request("GET", "/fapi/v1/openOrders", params=params, signed=True)
    
    def get_order_book(self, symbol: str, limit: int = 20) -> Dict[str, Any]:
        """
        Get order book for a symbol.
        
        Args:
            symbol: Trading symbol
            limit: Depth limit (default: 20)
        
        Returns:
            Order book data
        """
        params = {
            "symbol": symbol.upper(),
            "limit": limit
        }
        
        logger.info(f"Fetching order book for: {symbol}")
        
        return self._make_request("GET", "/fapi/v1/depth", params=params)
    
    def get_ticker_price(self, symbol: str) -> float:
        """
        Get current price for a symbol.
        
        Args:
            symbol: Trading symbol
        
        Returns:
            Current price
        """
        params = {
            "symbol": symbol.upper()
        }
        
        logger.info(f"Fetching ticker for: {symbol}")
        
        data = self._make_request("GET", "/fapi/v1/ticker/price", params=params)
        
        return float(data.get("price", 0))
    
    def get_mark_price(self, symbol: str) -> float:
        """
        Get mark price for a symbol.
        
        Args:
            symbol: Trading symbol
        
        Returns:
            Mark price
        """
        params = {
            "symbol": symbol.upper()
        }
        
        logger.info(f"Fetching mark price for: {symbol}")
        
        data = self._make_request("GET", "/fapi/v1/premiumIndex", params=params)
        
        return float(data.get("markPrice", 0))


class BinanceAPIException(Exception):
    """Exception for Binance API errors."""
    
    def __init__(self, code: int, message: str):
        self.code = code
        self.message = message
        super().__init__(f"Binance API Error {code}: {message}")


class NetworkException(Exception):
    """Exception for network errors."""
    
    def __init__(self, message: str):
        self.message = message
        super().__init__(f"Network Error: {message}")


class ValidationException(Exception):
    """Exception for validation errors."""
    
    def __init__(self, message: str):
        self.message = message
        super().__init__(f"Validation Error: {message}")
