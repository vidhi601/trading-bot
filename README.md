# Trading Bot (Binance Futures Testnet)

## Project Overview
This is a simple Python CLI-based trading bot that connects to Binance Futures Testnet and allows placing MARKET and LIMIT orders.

## Features
- Place MARKET orders
- Place LIMIT orders
- BUY and SELL support
- CLI-based input system

## Tech Stack
- Python 3
- python-binance
- Binance Futures Testnet API

## How to Run

Install dependencies:
pip install python-binance

Run help:
python cli.py --help

Place MARKET order:
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

Place LIMIT order:
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 20000

## Note
This project uses Binance Testnet for safe trading practice.