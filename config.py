from __future__ import annotations

import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DATABASE_DIR = BASE_DIR / "database"
LOG_DIR = BASE_DIR / "logs"

DATABASE = os.getenv("ECOM_AGENT_DATABASE", "json").lower()
LLM_PROVIDER = os.getenv("ECOM_AGENT_LLM_PROVIDER", "rules").lower()
LOGGING_ENABLED = os.getenv("ECOM_AGENT_LOGGING", "true").lower() == "true"
SHOW_REASONING_DEFAULT = os.getenv("ECOM_AGENT_SHOW_REASONING", "false").lower() == "true"

PRODUCTS_JSON = DATABASE_DIR / "products.json"
ORDERS_JSON = DATABASE_DIR / "orders.json"
SQLITE_DB = DATABASE_DIR / "ecommerce.db"
APP_NAME = "AI Shopping Assistant"

