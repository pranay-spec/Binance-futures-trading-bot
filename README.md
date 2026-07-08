# Binance Futures Trading Bot

## Overview

This project is a Python CLI application that places BUY and SELL orders on the Binance Futures Testnet.

## Features

- Place MARKET Orders
- Place LIMIT Orders
- BUY and SELL support
- Input validation
- Logging using Loguru
- Exception handling
- Modular project structure

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│   └── __init__.py
│
├── logs/
├── cli.py
├── README.md
├── requirements.txt
└── .env
```

## Installation

```bash
git clone <repository-url>
cd trading_bot

python -m venv venv
```

Activate the virtual environment:

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```
API_KEY=YOUR_API_KEY
API_SECRET=YOUR_API_SECRET
```

## Run

### MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 105000
```

## Assumptions

- Uses Binance Futures Testnet
- LIMIT orders use GTC (Good Till Cancelled)
- Python 3.10+
