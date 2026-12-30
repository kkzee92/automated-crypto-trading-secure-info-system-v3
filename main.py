#!/usr/bin/env python3
"""
Automated Crypto Trading Information System v3
Educational framework — Paper trading recommended by default.
"""
import os
import argparse
from dotenv import load_dotenv
import structlog
import pandas as pd

from data_collectors.market_data import fetch_ohlcv_df
from strategies.btc_strategy import generate_signal as btc_signal
from strategies.eth_strategy import generate_signal as eth_signal
from strategies.altcoin_strategy import generate_signal as alt_signal
from strategies.stablecoin_strategy import generate_signal as stable_signal
from strategies.defi_strategy import generate_signal as defi_signal
from strategies.perp_strategy import generate_signal as perp_signal
from core.risk_manager import RiskManager
from security.audit_logger import log_event

load_dotenv()
log = structlog.get_logger()

def main():
    parser = argparse.ArgumentParser(description="Crypto Trading Info System v3 (Paper Mode)")
    parser.add_argument("--paper", action="store_true", default=True, help="Run in paper trading mode")
    parser.add_argument("--asset", type=str, default="BTC", help="Asset class: BTC, ETH, ALT, STABLE, DEFI, PERP")
    parser.add_argument("--symbol", type=str, default="BTC/USDT", help="CCXT symbol")
    parser.add_argument("--exchange", type=str, default="binance", help="CCXT exchange id")
    args = parser.parse_args()

    log.info("Starting system", mode="paper", asset=args.asset, symbol=args.symbol)
    log_event("system_start", {"asset": args.asset, "paper": True})

    print("WARNING: Educational software only. Not financial advice. Trade at your own risk.")
    print(f"Paper mode | Asset class: {args.asset} | Symbol: {args.symbol}\n")

    try:
        df = fetch_ohlcv_df(args.exchange, args.symbol, timeframe="1h", limit=200)
        if df is None or df.empty:
            print("No market data retrieved.")
            return

        latest = {
            "close": float(df["close"].iloc[-1]),
            "ma50": float(df["close"].rolling(50).mean().iloc[-1]) if len(df) >= 50 else float(df["close"].iloc[-1]),
            "ma200": float(df["close"].rolling(200).mean().iloc[-1]) if len(df) >= 200 else float(df["close"].mean()),
            "volatility": float(df["close"].pct_change().std() * 100) if len(df) > 1 else 1.0,
            "rsi": 50.0,  # placeholder; implement properly in strategies
        }

        risk_mgr = RiskManager()
        capital = 10000.0  # Paper capital example

        asset = args.asset.upper()
        if asset in ("BTC", "BITCOIN"):
            signal = btc_signal(latest)
        elif asset in ("ETH", "ETHEREUM"):
            signal = eth_signal(latest)
        elif asset in ("ALT", "ALTCOIN"):
            signal = alt_signal(latest)
        elif asset in ("STABLE", "STABLECOIN"):
            signal = stable_signal(latest)
        elif asset in ("DEFI",):
            signal = defi_signal(latest)
        elif asset in ("PERP", "PERPETUAL"):
            signal = perp_signal(latest)
        else:
            signal = "HOLD"

        size = 0.0
        if signal in ("LONG", "SHORT") and risk_mgr.check_order(args.symbol, capital * 0.03, capital, 0.0):
            size = capital * 0.03 / max(latest["volatility"], 0.5)

        log_event("signal_generated", {"signal": signal, "size": size, "asset": args.asset})
        print(f"Signal: {signal}")
        print(f"Suggested paper size (risk-adjusted): {size:.2f} (of {capital} paper capital)")
        print("Risk gates active. Kill switch ready.")
        print("\nSee strategies/ and security/ for full modular components.")

    except Exception as e:
        log.error("Runtime error", error=str(e))
        print(f"Error (safe fallback): {e}")

if __name__ == "__main__":
    main()
