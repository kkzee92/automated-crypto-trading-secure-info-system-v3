# Trading Strategies by Asset Class (v3 Enhanced)

All logic is educational and must be rigorously backtested with realistic fees, slippage, and regime changes before any consideration of live use.

## BTC (Bitcoin)
- **Approach**: Trend-following (dual moving averages, momentum confirmation)
- **Timeframes**: Daily / 4H primary; 1H for entry refinement
- **Sizing**: Volatility-adjusted, moderate allocation (example 3-5% of risk capital base)
- **Filters**: Volume confirmation, multi-timeframe alignment, volatility ceiling
- **Risk**: Medium. High liquidity reduces slippage.

## ETH (Ethereum)
- **Approach**: Similar to BTC with beta adjustment and BTC-trend alignment filter
- **Sizing**: Equal or slightly smaller than BTC depending on regime
- **Notes**: Higher beta; can amplify moves. Prefer long only when BTC trend is supportive.

## Altcoins (Top 20-50 by liquidity)
- **Approach**: BTC-led filter + relative strength vs BTC or ETH
- **Sizing**: 20-30% of equivalent BTC size
- **Additional filters**: Minimum daily volume, avoid low-cap or thin books
- **Risk**: High. Liquidity, correlation, and idiosyncratic risks.

## Stablecoins
- **Approach**: Peg monitoring (deviation alerts), selective yield opportunities only on high-quality venues
- **Risk**: Low but not zero (depeg events)
- **Actions**: Alerts on deviation >0.5-1%, review protocols continuously

## DeFi
- **Approach**: Protocol health (TVL stability, audits, APY vs independent risk score)
- **Risk**: High (smart contract, impermanent loss, governance, oracle)
- **Gates**: Only established protocols, continuous monitoring, hard exit on risk-score rise or anomalous on-chain activity

## Perpetuals
- **Approach**: Funding-rate aware momentum or mean-reversion; avoid extreme funding
- **Risk**: High (funding, liquidation, leverage)
- **Gates**: Strict leverage limits, independent liquidation buffers, funding filters

## General Rules Across All
- Independent risk manager overrides all signals (position size, daily loss, kill switch)
- Paper trade extensively before any live consideration
- Never use withdrawal-enabled keys
- Position sizes decrease with volatility and lower liquidity
- Continuous monitoring and anomaly detection recommended

See individual `strategies/*.py` files for code sketches.
