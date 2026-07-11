# Binance Futures Testnet Trading Bot

## Overview

This project is a Python CLI-based trading bot that places BUY and SELL MARKET and LIMIT orders on the Binance USDT-M Futures Testnet.

The application uses the `python-binance` library and provides a clean structure with separate API, order management, validation, and CLI layers.

## Features

- Place MARKET orders
- Place LIMIT orders
- Supports BUY and SELL sides
- Command Line Interface using argparse
- Input validation
- Binance Futures Testnet API integration
- Structured code organization
- Logging of API requests, responses, and errors
- Exception handling for invalid input, API failures, and network issues

## Project Structure


trading_bot/
│
├── bot/
│ ├── _init_.py
│ ├── client.py # Binance API client wrapper
│ ├── orders.py # Order placement logic
│ ├── validators.py # Input validation
│ └── logging_config.py # Logging configuration
│
├── logs/
│ └── trading_bot.log
│
├── cli.py # Command Line Interface entry point
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore


## Installation

### 1. Clone the repository

```bash
git clone https://github.com/harshitharam-byte/trading_bot.git