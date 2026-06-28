from __future__ import annotations

import json
import logging
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from config import LOG_DIR, LOGGING_ENABLED


def get_agent_logger() -> logging.Logger:
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger("ecommerce_ai_agent")
    logger.setLevel(logging.INFO)
    if not logger.handlers:
        handler = logging.FileHandler(LOG_DIR / "agent.log", encoding="utf-8")
        handler.setFormatter(logging.Formatter("%(message)s"))
        logger.addHandler(handler)
    return logger


def log_agent_event(event: dict[str, Any]) -> None:
    if not LOGGING_ENABLED:
        return
    payload = {"timestamp": datetime.now(UTC).isoformat(), **event}
    get_agent_logger().info(json.dumps(payload, default=str))
