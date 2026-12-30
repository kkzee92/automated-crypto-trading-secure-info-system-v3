"""ETH BTC-aligned strategy sketch. Educational."""
def generate_signal(features: dict) -> str:
    # Placeholder: align with BTC trend + beta
    close = features.get("close", 0)
    ma50 = features.get("ma50", close)
    if close > ma50:
        return "LONG"
    return "HOLD"
