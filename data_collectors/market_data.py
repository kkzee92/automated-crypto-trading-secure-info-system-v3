"""Public market data collector via CCXT. No authentication required for public endpoints. Educational."""
import ccxt
import pandas as pd
import structlog

log = structlog.get_logger()

def fetch_ohlcv_df(exchange_id: str, symbol: str, timeframe: str = "1h", limit: int = 200):
    try:
        exchange_class = getattr(ccxt, exchange_id)
        exchange = exchange_class({"enableRateLimit": True})
        ohlcv = exchange.fetch_ohlcv(symbol, timeframe, limit=limit)
        df = pd.DataFrame(ohlcv, columns=["timestamp", "open", "high", "low", "close", "volume"])
        df["timestamp"] = pd.to_datetime(df["timestamp"], unit="ms")
        return df
    except Exception as e:
        log.error("Failed to fetch market data", error=str(e), exchange=exchange_id, symbol=symbol)
        return None
