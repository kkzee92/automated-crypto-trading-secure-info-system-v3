# Cyber & Data Security Architecture (v3)

## Threat Model
- Compromised API keys (most common vector)
- Host compromise (VPS, local machine, container)
- Supply-chain / dependency attacks
- Misconfiguration or insider risk
- Data leakage of positions, strategies, or PII
- Exchange or protocol risk (for any live path)
- Funding rate / liquidation risks on perps

## Layered Defense
1. **Least Privilege Permissions**
   - Read + Trade only
   - **Never** enable Withdraw, Futures (unless explicitly required and isolated), or Margin on bot keys
   - Separate keys per function / bot / asset class where practical

2. **Network Controls**
   - IP allow-list on exchange API key
   - Host firewall (only necessary outbound)
   - Prefer private networking / VPC where possible

3. **Secrets Management**
   - Environment variables or dedicated secrets manager (AWS Secrets Manager, HashiCorp Vault, GCP Secret Manager, etc.)
   - Never hardcode, never commit, never log secrets
   - Encrypt at rest if any local persistence is used

4. **Sub-Accounts & Capital Isolation**
   - Dedicated sub-account with only allocated paper or live capital
   - Main holdings stay completely separate

5. **Audit & Monitoring**
   - Structured logging of signals, risk decisions, and any API interactions
   - Anomaly detection on trade sizes, frequency, or unexpected withdrawals
   - Independent kill switch / circuit breaker (see `core/risk_manager.py`)

6. **Host Hardening**
   - Minimal OS image, regular updates
   - Non-root process
   - 2FA on all accounts (exchange, GitHub, cloud, email)

7. **Data Security**
   - Encrypt sensitive local data (positions, history) if stored
   - Least data retention
   - Access controls on any dashboard or database

## Implementation Notes
- `key_manager.py`: Loads exclusively from environment; raises if missing
- `audit_logger.py`: Structured event logging
- Risk manager is strategy-agnostic and can veto any signal
- Future: integrate real permission introspection via exchange APIs where supported, secrets backends, and encrypted local stores

**Never enable withdrawal on bot keys. Prefer paper trading indefinitely.**
