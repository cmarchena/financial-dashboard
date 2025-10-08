#!/usr/bin/env python3
"""
Financial Data Fetcher

Fetches real-time financial data for:
- BTC (Bitcoin) price in EUR
- ETH (Ethereum) price in EUR
- Satoshi value (1/100,000,000 of BTC)
- Gold price per ounce in EUR
- EUR/USD exchange rate
- EUR/GBP exchange rate
- EUR/JPY exchange rate
- EUR/CHF (Swiss Franc) exchange rate

APIs Used:
- CoinGecko API (free) for cryptocurrency prices
- ExchangeRate-API (free tier) for currency exchange rates
- GoldAPI (free tier) for precious metals prices

Usage:
    python main.py
"""

import requests
import json
from datetime import datetime
import time
from typing import Dict, Optional
import sys


class PriceFetcher:
    """A class to handle fetching financial data from multiple APIs with error handling and rate limiting."""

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

    def _rate_limit(self):
        """Implement simple rate limiting"""
        current_time = time.time()
        time_since_last = current_time - self.last_request_time
        if time_since_last < self.min_interval:
            time.sleep(self.min_interval - time_since_last)
        self.last_request_time = time.time()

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

    def get_satoshi_value(self, btc_price: float) -> float:
        """Calculate Satoshi value (1/100,000,000 of BTC)"""
        return btc_price / 100000000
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

        # Return data for potential further processing
        return {
            'crypto': crypto_prices,
            'satoshi': self.get_satoshi_value(crypto_prices.get('BTC', 0)),
            'gold': gold_price,
            'currency': currency_rates,
            'timestamp': datetime.now().isoformat()
        }


def main():
    """Main function to run the financial data fetcher"""
    try:
        # Create fetcher instance
        fetcher = PriceFetcher()

        # Fetch and display all prices
        data = fetcher.display_prices()

        # You can add more processing here if needed
        # For example, save to file, send notifications, etc.

        return data

    except KeyboardInterrupt:
        print("\nOperation cancelled by user")
        return None
    except Exception as e:
        print(f"Unexpected error: {e}")
        return None


if __name__ == "__main__":
    result = main()
    if result:
        sys.exit(0)
    else:
        sys.exit(1)