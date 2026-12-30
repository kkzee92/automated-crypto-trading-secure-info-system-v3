"""Load secrets exclusively from environment. Never hardcode. Educational."""
import os

def get_api_key(exchange: str) -> str:
    key = os.getenv(f"{exchange.upper()}_API_KEY")
    if not key:
        raise ValueError(f"Missing {exchange.upper()}_API_KEY in environment. Never hardcode secrets.")
    return key

def get_api_secret(exchange: str) -> str:
    secret = os.getenv(f"{exchange.upper()}_API_SECRET")
    if not secret:
        raise ValueError(f"Missing {exchange.upper()}_API_SECRET in environment.")
    return secret
