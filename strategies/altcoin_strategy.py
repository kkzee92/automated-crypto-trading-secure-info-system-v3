"""Altcoin relative-strength sketch. Educational."""
def generate_signal(features: dict) -> str:
    # Require BTC supportive filter externally
    close = features.get("close", 0)
    ma50 = features.get("ma50", close)
    if close > ma50 * 1.02:
        return "LONG"
    return "HOLD"
