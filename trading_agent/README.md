# Multi-Broker Trading Agent

Supports Zerodha, Angel One, Groww for stocks, MFs, bonds, US stocks.

## Setup
1. `cd trading_agent`
2. `python -m venv venv`
3. `venv\\Scripts\\activate` (Windows)
4. `pip install -r requirements.txt`
5. Copy `config.example.yaml` to `config.yaml`, add your API keys.
6. `python main.py --help`

## Usage
```bash
python main.py zerodha login
python main.py angel portfolio
python main.py groww buy AAPL 1 market
```

## Brokers/Assets
- Stocks: NSE/BSE/US (NASDAQ,NYSE)
- MFs: Order via symbol
- Bonds: Govt/corpo via broker symbols
- US Stocks: Direct symbols like 'NASDAQ:AAPL'

Note: Live trading risky, test paper first. Groww API may change.
