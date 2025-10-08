#!/usr/bin/env python3
"""
EUR to Satoshi Converter

Converts EUR amounts to Satoshi using direct BTC/EUR pricing:
- Fetches live BTC/EUR price directly from CoinGecko API (no USD conversion needed)
- Simplified two-step conversion: EUR → BTC → Satoshi
- More accurate and efficient than multi-step currency conversion

Usage:
    python eur_to_satoshi_converter.py [amount]

Examples:
    python eur_to_satoshi_converter.py 100    # Convert €100 to Satoshi
    python eur_to_satoshi_converter.py       # Interactive mode
"""

import requests
import json
from datetime import datetime
import time
import sys
from typing import Dict, Optional


class SatoshiConverter:
    """Converter class for EUR to Satoshi calculations"""

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'SatoshiConverter/1.0'
        })

        # API endpoints
        self.coingecko_url = 'https://api.coingecko.com/api/v3'
        self.exchangerate_url = 'https://api.exchangerate-api.com/v4'

        # Rate limiting
        self.last_request_time = 0
        self.min_interval = 1.0

    def _rate_limit(self):
        """Implement simple rate limiting"""
        current_time = time.time()
        time_since_last = current_time - self.last_request_time
        if time_since_last < self.min_interval:
            time.sleep(self.min_interval - time_since_last)
        self.last_request_time = time.time()

    def _make_request(self, url: str, params: Optional[Dict] = None) -> Optional[Dict]:
        """Make HTTP request with error handling"""
        try:
            self._rate_limit()
            response = self.session.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching data from {url}: {e}")
            return None
        except json.JSONDecodeError as e:
            print(f"Error parsing JSON response: {e}")
            return None

    def get_btc_price_eur(self) -> Optional[float]:
        """Fetch current BTC price in EUR (direct from CoinGecko)"""
        url = f"{self.coingecko_url}/simple/price"
        params = {
            'ids': 'bitcoin',
            'vs_currencies': 'eur'
        }

        data = self._make_request(url, params)
        if data and 'bitcoin' in data:
            return data['bitcoin']['eur']
        return None

    def get_btc_price_usd(self) -> Optional[float]:
        """Fetch current BTC price in USD (for reference)"""
        url = f"{self.coingecko_url}/simple/price"
        params = {
            'ids': 'bitcoin',
            'vs_currencies': 'usd'
        }

        data = self._make_request(url, params)
        if data and 'bitcoin' in data:
            return data['bitcoin']['usd']
        return None

    def convert_eur_to_satoshi(self, eur_amount: float) -> Dict:
        """
        Convert EUR amount to Satoshi using direct BTC/EUR pricing

        Args:
            eur_amount (float): Amount in Euros to convert

        Returns:
            Dict: Conversion breakdown with simplified steps
        """
        # Get current BTC/EUR price directly
        btc_eur_price = self.get_btc_price_eur()
        btc_usd_price = self.get_btc_price_usd()  # For reference/comparison

        if not btc_eur_price:
            return {"error": "Could not fetch BTC/EUR price"}

        # Calculate Satoshi value in EUR (1/100,000,000 of BTC)
        satoshi_eur_value = btc_eur_price / 100_000_000

        # Simplified conversion:
        # EUR → BTC → Satoshi (no USD intermediate step needed!)

        # Step 1: EUR to BTC
        btc_amount = eur_amount / btc_eur_price

        # Step 2: BTC to Satoshi
        satoshi_amount = btc_amount * 100_000_000

        # Calculate USD equivalent for reference
        usd_equivalent = 0
        if btc_usd_price:
            usd_equivalent = eur_amount * (btc_usd_price / btc_eur_price)

        return {
            "input_eur": eur_amount,
            "current_rates": {
                "BTC/EUR": btc_eur_price,
                "BTC/USD": btc_usd_price or 0,
                "Satoshi/EUR": satoshi_eur_value
            },
            "conversion_steps": {
                "eur_to_btc": {
                    "eur_amount": eur_amount,
                    "btc_eur_price": btc_eur_price,
                    "btc_amount": btc_amount
                },
                "btc_to_satoshi": {
                    "btc_amount": btc_amount,
                    "satoshi_per_btc": 100_000_000,
                    "satoshi_amount": satoshi_amount
                }
            },
            "final_result": {
                "satoshi_amount": satoshi_amount,
                "btc_equivalent": btc_amount,
                "usd_equivalent": usd_equivalent
            }
        }


def display_conversion_result(conversion_data: Dict):
    """Display the EUR to Satoshi conversion in a formatted way"""
    if "error" in conversion_data:
        print(f"❌ Error: {conversion_data['error']}")
        return

    print("\n" + "="*70)
    print("💰 EUR to SATOSHI CONVERTER")
    print("="*70)

    # Input
    eur_amount = conversion_data["input_eur"]
    print(f"Input Amount: €{eur_amount:,.2f}")

    # Current rates
    rates = conversion_data["current_rates"]
    print("\n📊 Current Market Rates:")
    print(f"  BTC/EUR: €{rates['BTC/EUR']:,.2f}")
    if rates['BTC/USD']:
        print(f"  BTC/USD: ${rates['BTC/USD']:,.2f}")
    print(f"  1 Satoshi: €{rates['Satoshi/EUR']:.8f}")

    # Conversion steps
    steps = conversion_data["conversion_steps"]
    print("\n🔄 Conversion Steps:")
    print(f"  €{eur_amount:,.2f} EUR ÷ €{steps['eur_to_btc']['btc_eur_price']:,.2f} = ₿{steps['eur_to_btc']['btc_amount']:.8f} BTC")
    print(f"  ₿{steps['btc_to_satoshi']['btc_amount']:.8f} BTC × 100,000,000 = {steps['btc_to_satoshi']['satoshi_amount']:,.0f} Satoshi")

    # Final result
    result = conversion_data["final_result"]
    print("\n🎯 Final Result:")
    print(f"  {result['satoshi_amount']:,.0f} Satoshi")
    print(f"  ₿{result['btc_equivalent']:.8f} BTC")
    if result['usd_equivalent']:
        print(f"  ${result['usd_equivalent']:,.2f} USD equivalent")

    print("="*70)


def run_interactive_mode():
    """Run the interactive converter mode"""
    print("🚀 EUR to Satoshi Converter")
    print("Enter EUR amounts to convert to Satoshi using live market rates")
    print("="*70)

    try:
        while True:
            try:
                user_input = input("\nEnter EUR amount (or 'quit' to exit): €")

                if user_input.lower() in ['quit', 'exit', 'q']:
                    print("👋 Goodbye!")
                    break

                eur_amount = float(user_input)
                if eur_amount <= 0:
                    print("❌ Please enter a positive amount")
                    continue

                # Perform conversion
                converter = SatoshiConverter()
                conversion_data = converter.convert_eur_to_satoshi(eur_amount)

                # Display results
                display_conversion_result(conversion_data)

            except ValueError:
                print("❌ Please enter a valid number")
            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break

    except Exception as e:
        print(f"Unexpected error: {e}")


def main():
    """Main function"""
    if len(sys.argv) > 1:
        # Command line argument mode
        try:
            eur_amount = float(sys.argv[1])
            if eur_amount <= 0:
                print("❌ Please enter a positive amount")
                return 1

            converter = SatoshiConverter()
            conversion_data = converter.convert_eur_to_satoshi(eur_amount)
            display_conversion_result(conversion_data)

        except ValueError:
            print("❌ Please enter a valid number")
            return 1
    else:
        # Interactive mode
        run_interactive_mode()

    return 0


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)