# Financial Data Fetcher

A Python application that fetches real-time financial data including cryptocurrency prices, gold prices, and currency exchange rates using multiple APIs.

## Features

- **Cryptocurrency Prices**: Fetch BTC and ETH prices in EUR from CoinGecko API
- **Satoshi Converter**: Calculate Satoshi values (1/100,000,000 of BTC)
- **Gold Prices**: Get current gold prices in EUR from GoldAPI
- **Currency Exchange Rates**: Fetch EUR/USD, EUR/GBP, EUR/JPY, and EUR/CHF rates
- **Error Handling**: Robust error handling and rate limiting for API requests
- **Multiple Interfaces**: Command-line scripts and Jupyter notebook support

## Prerequisites

- Python 3.8 or higher
- [Astral's uv](https://github.com/astral-sh/uv) package manager

### Installing uv

```bash
# On macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# On Windows
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.sh | iex"

# Or using pip
pip install uv
```

## Quick Start with uv

1. **Clone or navigate to the project directory**

2. **Create a virtual environment and install dependencies**

   ```bash
   # Create virtual environment
   uv venv

   # Install dependencies from requirements.txt
   uv pip install -r requirements.txt
   ```

3. **Run the main financial data fetcher**

   ```bash
   # Activate the virtual environment
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate

   # Run the main script
   python main.py
   ```

## Project Structure

```
financial-dashboard/
├── main.py                          # Main financial data fetcher script
├── eur_to_satoshi_converter.py      # EUR to Satoshi converter
├── main.ipynb                       # Jupyter notebook with both tools
├── financial_data_tutorial.md       # Complete tutorial and documentation
└── README.md                        # This file
```

## Usage

### Main Financial Data Fetcher (`main.py`)

Fetches and displays comprehensive financial data:

```bash
# Activate virtual environment first
source .venv/bin/activate

# Run the fetcher
python main.py
```

**Sample Output:**
```
Fetching financial data...
Timestamp: 2025-10-12 16:50:49 UTC
======================================================================

📈 CRYPTOCURRENCY PRICES (EUR):
  BTC: € 105,393.00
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

### EUR to Satoshi Converter (`eur_to_satoshi_converter.py`)

Convert EUR amounts to Satoshi using live BTC/EUR pricing:

```bash
# Command-line mode with specific amount
python eur_to_satoshi_converter.py 100

# Interactive mode
python eur_to_satoshi_converter.py
```

**Sample Output:**
```
======================================================================
💰 EUR to SATOSHI CONVERTER
======================================================================
Input Amount: €100.00

📊 Current Market Rates:
  BTC/EUR: €105,393.00
  BTC/USD: $115,000.00
  1 Satoshi: €0.00105393

🔄 Conversion Steps:
  €100.00 EUR ÷ €105,393.00 = ₿0.00094905 BTC
  ₿0.00094905 BTC × 100,000,000 = 94,905 Satoshi

🎯 Final Result:
  94,905 Satoshi
  ₿0.00094905 BTC
  $103.00 USD equivalent
======================================================================
```

### Jupyter Notebook (`main.ipynb`)

For interactive exploration and development:

```bash
# Install Jupyter if not already available
uv pip install jupyter

# Launch Jupyter
jupyter notebook main.ipynb
```

The notebook contains both the financial data fetcher and the Satoshi converter with interactive examples.

## Dependencies

- **requests**: HTTP library for API calls
- **jupyter** (optional): For running the notebook

All dependencies are installed via uv as shown in the setup instructions.

## APIs Used

- **CoinGecko API**: Free cryptocurrency price data
- **ExchangeRate-API**: Free currency exchange rates
- **GoldAPI**: Precious metals pricing (requires free API key, already included)

## Configuration

The scripts include built-in API keys for free tiers. For production use, consider:

- Obtaining your own API keys
- Implementing proper key management
- Adding request caching to reduce API calls

## Troubleshooting

### Common Issues

1. **API Rate Limits**: The scripts include rate limiting (1 second between requests)
2. **Network Errors**: Check internet connection and API status
3. **Python Version**: Ensure Python 3.8+ is used

### uv Commands Reference

```bash
# Create virtual environment
uv venv

# Install single package
uv pip install <package>

# Install from requirements file
uv pip install -r requirements.txt

# Activate environment
source .venv/bin/activate  # Linux/macOS
# or
.venv\Scripts\activate     # Windows

# Deactivate environment
deactivate

# List installed packages
uv pip list

# Freeze current environment to requirements.txt
uv pip freeze > requirements.txt
```

## Development

To contribute or modify the project:

1. Set up the development environment with uv
2. Install additional dependencies as needed
3. Refer to `financial_data_tutorial.md` for detailed code explanations
4. Test changes with the provided scripts

## License

This project is for educational purposes. Check individual API terms of service for commercial use.

## Resources

- [CoinGecko API Documentation](https://www.coingecko.com/en/api)
- [ExchangeRate-API Docs](https://exchangerate-api.com/docs)
- [GoldAPI Documentation](https://www.goldapi.io/)
- [Astral uv Documentation](https://docs.astral.sh/uv/)