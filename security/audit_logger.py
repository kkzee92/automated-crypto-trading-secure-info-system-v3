"""Structured audit logger. Educational."""
import structlog
from datetime import datetime

log = structlog.get_logger()

def log_event(event_type: str, details: dict):
    log.info("audit", event=event_type, timestamp=datetime.utcnow().isoformat(), **details)
