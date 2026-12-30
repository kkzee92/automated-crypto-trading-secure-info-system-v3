# Automated Cryptocurrency Trading Information System v3

**Educational and research framework only. Not financial advice. Use at your own risk. Prefer paper trading. Automated trading can lead to total loss of capital.**

Modular architecture for an automated cryptocurrency trading information system with strong emphasis on **cyber and data security**, independent risk controls, and tailored strategies by asset class type.

## Key Principles
- Paper trading / simulation first (no live orders by default)
- Least-privilege API keys (trade + read only; **never withdrawal**)
- Secrets never in code or git (environment variables or secrets manager only)
- Layered security: permissions, IP whitelist, audit logs, encryption, kill switches
- Risk controls completely independent of strategy logic
- Asset-class specific strategies and volatility-adjusted sizing
- Continuous monitoring and anomaly detection recommended

## Architecture Overview
- `security/`: Key management (env-only), audit logging, detailed architecture docs, threat model
- `strategies/`: BTC, ETH, Altcoin, Stablecoin, DeFi, Perpetual-specific modules with enhanced indicator sketches
- `data_collectors/`: Public market data ingestion via CCXT (no auth required for public endpoints)
- `core/`: Enhanced Risk manager (independent gates + kill switch + daily loss limits), portfolio tracking
- `docs/`: Strategy notes, security details, and enhancement changelog
- `main.py`: Entry point for paper-mode signal generation and simulation across asset classes

## Asset Class Strategies (Enhanced)
| Asset Class | Typical Approach | Risk Level | Notes |
|-------------|---------------------------------------|------------|-------------------------------------|
| BTC        | Trend following (dual MA, momentum)  | Medium    | Benchmark, high liquidity          |
| ETH        | BTC-aligned + beta adjustment        | Medium-High| High correlation to BTC            |
| Altcoins   | BTC-led filters, relative strength   | High      | Higher beta, liquidity risk        |
| Stablecoins| Peg monitoring + selective yield     | Low       | Peg/depeg risk monitoring          |
| DeFi       | Protocol health + yield with gates   | High      | Smart contract, IL, governance risk|
| Perpetuals | Funding-rate aware momentum / mean-reversion | High | Funding, liquidation, leverage risk |

## Getting Started
1. Clone the repo
2. `pip install -r requirements.txt`
3. Set environment variables only if needed for authenticated endpoints (never commit them)
4. Run in paper mode: `python main.py --paper --asset BTC`

See `security/ARCHITECTURE.md`, `docs/STRATEGIES.md`, and individual strategy files for details.

**Disclaimer:** Past performance is not indicative of future results. Crypto markets are highly volatile. This is an educational project. Always paper-trade extensively and never risk capital you cannot afford to lose.
