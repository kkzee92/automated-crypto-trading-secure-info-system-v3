"""BTC trend-following strategy sketch. Educational."""
def generate_signal(features: dict) -> str:
    close = features.get("close", 0)
    ma50 = features.get("ma50", close)
    ma200 = features.get("ma200", close)
    vol = features.get("volatility", 1)
    if close > ma50 > ma200 and vol < 5:
        return "LONG"
    if close < ma50 < ma200:
        return "SHORT"
    return "HOLD"
