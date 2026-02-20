# Binance Futures Trading Bot (Testnet)

A Python application for placing orders on Binance Futures Testnet (USDT-M).

## Features

- **Market Orders** - Place instant market orders (BUY/SELL)
- **Limit Orders** - Place limit orders with specified prices
- **Stop Orders** - Place stop-limit orders
- **Order Management** - View order status, cancel orders, view open orders
- **Account Info** - Check balance, server time, prices
- **Interactive Mode** - User-friendly interactive CLI

## Prerequisites

- Python 3.8+
- Binance Futures Testnet Account

## Setup

### 1. Clone/Create the Project

```
bash
mkdir trading_bot
cd trading_bot
# (copy the files here)
```

### 2. Create Virtual Environment (recommended)

```
bash
# On Linux/Mac
python3 -m venv venv
source venv/bin/activate

# On Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```
bash
pip install -r requirements.txt
```

### 4. Get Binance Testnet Credentials

1. Go to [Binance Futures Testnet](https://testnet.binancefuture.com)
2. Create an account
3. Generate API Key and Secret Key
4. Note down your credentials

## Configuration

### Option 1: Command Line Arguments

Pass API credentials via command line:

```
bash
python cli.py order --api-key YOUR_API_KEY --api-secret YOUR_API_SECRET ...
```

### Option 2: Environment Variables

Create a `.env` file in the project root:

```
env
BINANCE_API_KEY=your_api_key_here
BINANCE_API_SECRET=your_api_secret_here
```

The bot will automatically read from environment variables if available.

## Usage Examples

### Check Server Time

```
bash
python cli.py time
```

### Check Account Balance

```bash
python cli.py balance --asset USDT
```

### Get Current Price

```
bash
python cli.py price --symbol BTCUSDT
```

### Place a Market Order (BUY)

```
bash
python cli.py order --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### Place a Market Order (SELL)

```
bash
python cli.py order --symbol ETHUSDT --side SELL --type MARKET --quantity 0.1
```

### Place a Limit Order (BUY)

```
bash
python cli.py order --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.01 --price 25000
```

### Place a Limit Order (SELL)

```bash
python cli.py order --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.5 --price 3000
```

### Place a Stop Order

```
bash
python cli.py order --symbol BTCUSDT --side SELL --type STOP --quantity 0.01 --price 20000 --stop-price 19500
```

### View Open Orders

```
bash
python cli.py open-orders
```

### View Open Orders for Specific Symbol

```
bash
python cli.py open-orders --symbol BTCUSDT
```

### Get Order Status

```
bash
python cli.py status --symbol BTCUSDT --order-id 123456789
```

### Cancel an Order

```
bash
python cli.py cancel --symbol BTCUSDT --order-id 123456789
```

### Interactive Mode

```
bash
python cli.py interactive
```

## Output Examples

### Market Order Output

```
==================================================
ORDER REQUEST SUMMARY
==================================================
Symbol:      BTCUSDT
Side:        BUY
Type:        MARKET
Quantity:    0.01
==================================================

==================================================
ORDER RESPONSE
==================================================
Status:      SUCCESS ✓
Message:     Market order placed successfully! Order ID: 123456789, Status: FILLED

Order Details:
  orderId: 123456789
  symbol: BTCUSDT
  side: BUY
  type: MARKET
  status: FILLED
  executedQty: 0.01
  price: 0.0
  avgPrice: 26500.0
  commission: 0.00001
  updateTime: 1699999999999
==================================================
```

### Limit Order Output

```
==================================================
ORDER REQUEST SUMMARY
==================================================
Symbol:      ETHUSDT
Side:        SELL
Type:        LIMIT
Quantity:    0.5
Price:       3000.0
==================================================

==================================================
ORDER RESPONSE
==================================================
Status:      SUCCESS ✓
Message:     Limit order placed successfully! Order ID: 987654321, Status: NEW

Order Details:
  orderId: 987654321
  symbol: ETHUSDT
  side: SELL
  type: LIMIT
  status: NEW
  executedQty: 0.0
  price: 3000.0
  avgPrice: 0.0
  timeInForce: GTC
  commission: 0
  updateTime: 1699999999999
==================================================
```

## Logging

Logs are stored in the `logs/` directory with rotation:

- `logs/trading_bot_YYYYMMDD.log` - Daily log files
- Maximum 5 backup files
- Maximum 10MB per file

Log format includes:
- Timestamp
- Log level
- Module name
- Line number
- Message

## Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py           # Binance API client
│   ├── orders.py           # Order management
│   ├── validators.py      # Input validation
│   └── logging_config.py  # Logging setup
├── cli.py                  # CLI entry point
├── requirements.txt        # Dependencies
└── README.md              # This file
```

## Assumptions

1. **Testnet Only**: This bot is designed for Binance Futures Testnet. For production, change the base URL in `client.py`.
2. **USDT-M Contracts**: The bot works with USDT-Margined futures contracts.
3. **Default Time in Force**: GTC (Good Till Cancel) is used for limit orders by default.
4. **API Rate Limits**: The bot doesn't implement rate limiting - add if needed for production.
5. **Network Errors**: The bot will retry on network failures (configure in client.py).

## Error Handling

The bot handles:
- Invalid input validation
- API errors (invalid orders, insufficient balance, etc.)
- Network failures (timeout, connection errors)
- Rate limiting

## Troubleshooting

### Error: APIError(code=-2015): Invalid API-key, IP, or permissions for action

This is the most common error. It means your API key doesn't have Futures permissions.

**Solution - Enable Futures Permission:**

1. Go to [Binance Futures Testnet](https://testnet.binancefuture.com)
2. Log in to your account
3. Go to **API Management** (top right corner, click your profile)
4. Find your API key and click **Edit**
5. **Enable "Futures" permission** - this is critical!
   - Look for "Enable Futures" or "Permissão de Futures" checkbox
   - Make sure it's checked/enabled
6. Save the changes
7. Regenerate your API secret if needed

**Important:** Some testnet accounts may require you to:
- Complete account verification on testnet
- Deposit testnet funds first
- Try a different browser or clear cache

### Other "API Error" Messages

- Check your API key and secret
- Ensure testnet account is activated
- Verify you have sufficient testnet balance

### "Network Error" Messages

- Check internet connection
- Try again (testnet can be slow)
- Verify firewall/proxy settings

### Invalid Symbol

- Use correct symbol format (e.g., BTCUSDT, not BTC/USDT)
- Ensure the symbol is available on testnet

## License

MIT License

## Support

For issues, refer to:
- [Binance Futures Testnet](https://testnet.binancefuture.com)
- [Binance API Documentation](https://developers.binance.com/)
