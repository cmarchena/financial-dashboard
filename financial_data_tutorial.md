# Financial Data Fetcher - Complete Python Tutorial

## 🎯 Learning Objectives

By the end of this tutorial, students will be able to:

- **Understand API Integration**: Learn how to fetch data from external APIs
- **Implement Error Handling**: Handle network errors and API failures gracefully
- **Apply Rate Limiting**: Respect API limits to avoid being blocked
- **Process Financial Data**: Convert, format, and display real-time market data
- **Build Object-Oriented Solutions**: Structure code using classes and methods
- **Create Real-World Applications**: Build a practical financial data tool

## 📋 Prerequisites

- Basic Python knowledge (functions, classes, imports)
- Understanding of HTTP requests
- Familiarity with JSON data format
- Basic knowledge of financial markets (helpful but not required)

## 🏗️ Project Overview

This Python script fetches real-time financial data from multiple APIs:

- **Cryptocurrency prices in EUR** (BTC, ETH) from CoinGecko API
- **Gold prices in EUR** from GoldAPI
- **Currency exchange rates** (EUR/USD, EUR/GBP, EUR/JPY, EUR/CHF) from ExchangeRate-API

## 📁 File Structure

```
financial_data_fetcher/
├── main.py                    # Main application script
├── eur_to_satoshi_converter.py # Specialized converter tool
└── financial_data_tutorial.md  # This tutorial
```

## 🔍 Code Analysis - Step by Step

### Step 1: Imports and Dependencies

```python
import requests      # For making HTTP requests to APIs
import json         # For parsing JSON responses
from datetime import datetime  # For timestamps
import time         # For rate limiting delays
from typing import Dict, Optional  # Type hints for better code
import sys          # For system operations
```

**Key Learning Points:**
- **requests**: Most popular Python HTTP library
- **Type hints**: Improve code readability and catch errors
- **JSON**: Standard format for API data exchange

### Step 2: Class Definition - PriceFetcher

```python
class PriceFetcher:
    """A class to handle fetching financial data from multiple APIs with error handling and rate limiting."""
```

**Key Learning Points:**
- **Classes**: Blueprint for creating objects
- **Docstrings**: Document what classes/methods do
- **Encapsulation**: Group related functionality together

### Step 3: Constructor (__init__)

```python
def __init__(self):
    self.session = requests.Session()
    self.session.headers.update({
        'User-Agent': 'FinancialDataFetcher/1.0'
    })

    # API endpoints
    self.coingecko_url = 'https://api.coingecko.com/api/v3'
    self.exchangerate_url = 'https://api.exchangerate-api.com/v4'
    self.gold_api_url = 'https://www.goldapi.io/api'

    # Rate limiting
    self.last_request_time = 0
    self.min_interval = 1.0  # Minimum 1 second between requests
```

**Key Learning Points:**
- **Session reuse**: More efficient than individual requests
- **User-Agent**: Identify your application to APIs
- **Rate limiting**: Prevent overwhelming APIs with requests

### Step 4: Rate Limiting Implementation

```python
def _rate_limit(self):
    """Implement simple rate limiting"""
    current_time = time.time()
    time_since_last = current_time - self.last_request_time
    if time_since_last < self.min_interval:
        time.sleep(self.min_interval - time_since_last)
    self.last_request_time = time.time()
```

**Key Learning Points:**
- **Respect API limits**: Avoid being blocked by servers
- **Time-based control**: Ensure minimum intervals between requests
- **Private methods**: Helper functions (indicated by _ prefix)

### Step 5: HTTP Request Handler

```python
def _make_request(self, url: str, params: Optional[Dict] = None, headers: Optional[Dict] = None) -> Optional[Dict]:
    """Make HTTP request with error handling"""
    try:
        self._rate_limit()
        request_headers = self.session.headers.copy()
        if headers:
            request_headers.update(headers)

        response = self.session.get(url, params=params, headers=request_headers, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data from {url}: {e}")
        return None
    except json.JSONDecodeError as e:
        print(f"Error parsing JSON response: {e}")
        return None
```

**Key Learning Points:**
- **Exception handling**: Catch and manage errors gracefully
- **Timeout**: Prevent hanging on slow/unresponsive APIs
- **Multiple error types**: Handle different failure scenarios
- **Custom headers**: Support for authentication and special request metadata
- **Session management**: Consistent headers across all requests

### Step 6: Cryptocurrency Data Fetching

```python
def get_crypto_prices(self) -> Dict[str, float]:
    """Fetch BTC and ETH prices from CoinGecko"""
    url = f"{self.coingecko_url}/simple/price"
    params = {
        'ids': 'bitcoin,ethereum',
        'vs_currencies': 'eur'
    }

    data = self._make_request(url, params)
    if not data:
        return {}

    prices = {}
    if 'bitcoin' in data:
        prices['BTC'] = data['bitcoin']['eur']
    if 'ethereum' in data:
        prices['ETH'] = data['ethereum']['eur']

    return prices
```

**Key Learning Points:**
- **API parameters**: Customize requests with query parameters
- **Data extraction**: Navigate JSON response structures
- **Defensive programming**: Check if data exists before accessing

### Step 7: Satoshi Value Calculation

```python
def get_satoshi_value(self, btc_price: float) -> float:
    """Calculate Satoshi value (1/100,000,000 of BTC)"""
    return btc_price / 100000000
```

**Key Learning Points:**
- **Bitcoin units**: Understanding of BTC subdivisions
- **Mathematical precision**: Handle very small numbers
- **Currency conversion**: BTC to Satoshi conversion

### Step 8: Gold Price Fetching

```python
def get_gold_price(self) -> Optional[float]:
    """Fetch gold price from GoldAPI"""
    api_key = "goldapi-122dwqsmghpt0w4-io"
    symbol = "XAU"
    curr = "EUR"
    date = ""

    url = f"https://www.goldapi.io/api/{symbol}/{curr}{date}"

    headers = {
        "x-access-token": api_key,
        "Content-Type": "application/json"
    }

    result = self._make_request(url, headers=headers)
    if result:
        return result.get('price', 0)
    return None
```

**Key Learning Points:**
- **API authentication**: Using API keys for access
- **Headers**: Additional request metadata
- **Response parsing**: Extract specific values from JSON
- **Consistent patterns**: All API functions use the same _make_request method
- **Code reusability**: Shared error handling and rate limiting across all APIs

### Step 9: Currency Exchange Rates

```python
def get_currency_rates(self) -> Dict[str, float]:
    """Fetch EUR/USD, EUR/GBP, EUR/JPY, and EUR/CHF rates from ExchangeRate-API"""
    url = f"{self.exchangerate_url}/latest/EUR"

    data = self._make_request(url)
    if not data or 'rates' not in data:
        return {}

    rates = {}
    if 'USD' in data['rates']:
        rates['EUR/USD'] = data['rates']['USD']
    if 'GBP' in data['rates']:
        rates['EUR/GBP'] = data['rates']['GBP']
    if 'JPY' in data['rates']:
        rates['EUR/JPY'] = data['rates']['JPY']
    if 'CHF' in data['rates']:
        rates['EUR/CHF'] = data['rates']['CHF']

    return rates
```

**Key Learning Points:**
- **Multiple data points**: Extract several related values
- **Base currency**: Understanding of exchange rate calculations
- **Data validation**: Ensure required fields exist

### Step 10: Data Display and Formatting

```python
def display_prices(self):
    """Fetch and display all financial data"""
    print("Fetching financial data...")
    print(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')}")
    print("=" * 70)

    # Fetch cryptocurrency prices
    crypto_prices = self.get_crypto_prices()
    if crypto_prices:
        print("\n📈 CRYPTOCURRENCY PRICES (EUR):")
        for symbol, price in crypto_prices.items():
            print(f"  {symbol:>3}: €{price:>12,.2f}")

        # Show Satoshi value if BTC price is available
        if 'BTC' in crypto_prices:
            btc_price = crypto_prices['BTC']
            satoshi_value = self.get_satoshi_value(btc_price)
            print(f"  ₿ 1 Satoshi: €{satoshi_value:>10,.8f}")

    # Fetch gold price
    gold_price = self.get_gold_price()
    if gold_price:
        print("\n🏆 GOLD PRICE (EUR):")
        print(f"  Gold: €{gold_price:>,.2f} per ounce")

    # Fetch currency rates
    currency_rates = self.get_currency_rates()
    if currency_rates:
        print("\n💱 CURRENCY EXCHANGE RATES (EUR BASE):")
        for pair, rate in currency_rates.items():
            print(f"  {pair:>8}: {rate:>12,.4f}")

    print("\n" + "=" * 70)
    print("Data fetched successfully!")
```

**Key Learning Points:**
- **String formatting**: Control output appearance with format specifiers
- **Unicode characters**: Use emojis for visual appeal
- **Data presentation**: Make information readable and organized
- **Timestamp**: Track when data was fetched

## 🚀 Running the Application

### Basic Usage

```bash
# Run the financial data fetcher
python main.py
```

### Expected Output

```
Fetching financial data...
Timestamp: 2025-10-08 10:55:42 UTC
======================================================================

📈 CRYPTOCURRENCY PRICES (EUR):
  BTC: €  105,393.00
  ETH: €    3,855.30
  ₿ 1 Satoshi: €0.00105393

🏆 GOLD PRICE (EUR):
  Gold: €3,475.99 per ounce

💱 CURRENCY EXCHANGE RATES (EUR BASE):
   EUR/USD:       1.1700
   EUR/GBP:       0.8690
   EUR/JPY:     176.5700
   EUR/CHF:       0.9310

======================================================================
Data fetched successfully!
```

## 🎓 Learning Concepts Explained

### 1. API Integration

**What is an API?**
- Application Programming Interface
- Way for different applications to communicate
- Like ordering food at a restaurant (you request, they provide)

**Key Concepts:**
- **Endpoints**: URLs where APIs are accessed
- **Parameters**: Data sent with requests to customize responses
- **Authentication**: API keys to identify and authorize users

### 2. Error Handling

**Why handle errors?**
- Networks can fail
- APIs might be down
- Data might be malformed

**Error Types:**
- **Network errors**: Connection failures, timeouts
- **HTTP errors**: 404 (not found), 500 (server error)
- **Data errors**: Missing fields, wrong format

### 3. Rate Limiting

**Why rate limit?**
- Respect API providers' servers
- Avoid being blocked for too many requests
- Be a good internet citizen

**Implementation:**
- Track time between requests
- Wait if too frequent
- Respect API documentation limits

### 4. Data Processing

**Steps:**
1. **Fetch**: Get raw data from APIs
2. **Parse**: Convert JSON to Python objects
3. **Extract**: Get needed values
4. **Transform**: Convert units, calculate derived values
5. **Format**: Present data nicely

### 5. Code Consistency

**Best Practices:**
- **Single request method**: All APIs use the same `_make_request()` function
- **Consistent error handling**: Same error management across all API calls
- **Shared rate limiting**: All requests respect the same timing constraints
- **Reusable components**: Session management and headers handled centrally

## 🧪 Practice Exercises

### Exercise 1: Add New Cryptocurrency

**Objective:** Add Litecoin (LTC) price to the display

**Steps:**
1. Modify `get_crypto_prices()` to include 'litecoin' in the request
2. Add LTC price extraction and display
3. Test the changes

**Hint:** Update the `ids` parameter in the API call

### Exercise 2: Add Price Change Indicators

**Objective:** Show if prices are up or down compared to previous fetch

**Steps:**
1. Store previous prices in a file or variable
2. Compare current vs previous prices
3. Add ↑ or ↓ indicators to the display

### Exercise 3: Create Price Alerts

**Objective:** Send notification if BTC price drops below threshold

**Steps:**
1. Add minimum price threshold
2. Compare current BTC price with threshold
3. Print alert message if condition met

### Exercise 4: Export to CSV

**Objective:** Save price data to a CSV file for analysis

**Steps:**
1. Import `csv` module
2. Create function to write data to CSV
3. Include timestamp and all prices

## 🔧 Extension Ideas

### 1. Graphical Interface
- Add tkinter or PyQt for GUI
- Create buttons for different data views
- Add charts and graphs

### 2. Historical Data
- Store price history in database
- Create price trend analysis
- Generate charts showing price movements

### 3. Multiple Currencies
- Add more cryptocurrency support
- Include traditional stocks
- Support multiple fiat currencies

### 4. Email Notifications
- Send daily price summaries
- Alert on significant price changes
- Weekly market reports

## 🐛 Common Issues and Solutions

### Issue 1: API Rate Limits
**Problem:** "Too many requests" errors
**Solution:** Increase `min_interval` in rate limiting

### Issue 2: API Key Errors
**Problem:** Authentication failures
**Solution:** Check API key is valid and has proper permissions

### Issue 3: Network Timeouts
**Problem:** Requests taking too long
**Solution:** Decrease timeout value or check internet connection

### Issue 4: JSON Parsing Errors
**Problem:** Malformed API responses
**Solution:** Add more robust error handling and data validation

## 📚 Additional Resources

- [Python requests documentation](https://docs.python-requests.org/)
- [CoinGecko API docs](https://www.coingecko.com/en/api)
- [ExchangeRate-API docs](https://exchangerate-api.com/docs)
- [GoldAPI documentation](https://www.goldapi.io/)
- [Python JSON handling](https://docs.python.org/3/library/json.html)

## 🎯 Assessment

After completing this tutorial, students should be able to:

1. **Explain** how APIs work and how to integrate them
2. **Implement** proper error handling in network applications
3. **Create** rate limiting to respect API constraints
4. **Build** a complete financial data application
5. **Debug** common networking and data processing issues
6. **Apply** code consistency patterns across multiple API integrations
7. **Understand** the importance of reusable components in software design

## 🚀 Next Steps

1. Complete the practice exercises
2. Experiment with different APIs
3. Add your own features
4. Share your enhanced version with classmates

---

**Happy Learning!** 🎓
*This tutorial demonstrates real-world Python application development using live financial data APIs.*