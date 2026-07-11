# Binance Futures Testnet Trading Bot

## Overview

This project is a Python CLI application that places BUY and SELL MARKET and LIMIT orders on the Binance USDT-M Futures Testnet.

## Features

- Place MARKET orders
- Place LIMIT orders
- Supports BUY and SELL
- Input validation
- Logging to a log file
- Exception handling
- Command Line Interface (CLI)

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
│   └── trading_bot.log
│
├── cli.py
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

## Installation

1. Clone the repository.

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file:

```env
API_KEY=your_api_key
API_SECRET=your_api_secret
```

## Usage

### Place a MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Place a LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 100000
```

## Assumptions

- Binance USDT-M Futures Testnet is used.
- API credentials are stored in a `.env` file.
- Python 3.10 or later is recommended.

## Logging

All API requests, responses, and errors are stored in:

```
logs/trading_bot.log
```