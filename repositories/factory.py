from __future__ import annotations

from config import DATABASE
from repositories.json_repository import JSONRepository
from repositories.repository import Repository
from repositories.sqlite_repository import SQLiteRepository


def get_repository(database: str = DATABASE) -> Repository:
    if database == "json":
        return JSONRepository()
    if database == "sqlite":
        return SQLiteRepository()
    raise ValueError(f"Unsupported database backend: {database}")

