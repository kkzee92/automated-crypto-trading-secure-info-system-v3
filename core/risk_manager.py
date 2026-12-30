"""Independent risk manager — strategy-agnostic gates and kill switch. Educational."""
import structlog
from security.audit_logger import log_event

log = structlog.get_logger()

class RiskManager:
    def __init__(self, max_position_pct=0.05, max_daily_loss_pct=0.02, kill_switch=False):
        self.max_position_pct = max_position_pct
        self.max_daily_loss_pct = max_daily_loss_pct
        self.kill_switch = kill_switch

    def check_order(self, symbol: str, size: float, capital: float, current_pnl: float) -> bool:
        if self.kill_switch:
            log.warning("Kill switch active — order blocked", symbol=symbol)
            log_event("risk_block", {"reason": "kill_switch", "symbol": symbol})
            return False
        if size > capital * self.max_position_pct:
            log.warning("Position size exceeds limit", size=size, limit=capital * self.max_position_pct)
            log_event("risk_block", {"reason": "size_limit", "symbol": symbol})
            return False
        if current_pnl < -capital * self.max_daily_loss_pct:
            log.warning("Daily loss limit breached")
            log_event("risk_block", {"reason": "daily_loss", "symbol": symbol})
            return False
        return True

    def activate_kill_switch(self):
        self.kill_switch = True
        log.critical("Kill switch activated")
        log_event("kill_switch", {"activated": True})
