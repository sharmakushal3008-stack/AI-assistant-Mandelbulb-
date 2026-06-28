from __future__ import annotations

import sqlite3
from pathlib import Path

from config import SQLITE_DB
from models import Order, Product
from repositories.repository import Repository


class SQLiteRepository(Repository):
    def __init__(self, db_path: Path = SQLITE_DB) -> None:
        self.db_path = db_path

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.db_path)
        connection.row_factory = sqlite3.Row
        return connection

    def get_order(self, order_id: str) -> Order | None:
        with self._connect() as connection:
            row = connection.execute(
                "SELECT * FROM orders WHERE UPPER(order_id) = UPPER(?)",
                (order_id.strip(),),
            ).fetchone()
        return Order.model_validate(dict(row)) if row else None

    def get_product(self, product_id: str) -> Product | None:
        with self._connect() as connection:
            row = connection.execute(
                "SELECT * FROM products WHERE UPPER(id) = UPPER(?)",
                (product_id.strip(),),
            ).fetchone()
        return Product.model_validate(dict(row)) if row else None

    def search_products(
        self,
        query: str = "",
        category: str | None = None,
        max_price: float | None = None,
        exclude_product_id: str | None = None,
        limit: int = 5,
    ) -> list[Product]:
        clauses: list[str] = []
        params: list[object] = []
        if category:
            clauses.append("LOWER(category) = LOWER(?)")
            params.append(category)
        if max_price is not None:
            clauses.append("price < ?")
            params.append(max_price)
        if exclude_product_id:
            clauses.append("UPPER(id) != UPPER(?)")
            params.append(exclude_product_id)
        if query:
            like = f"%{query.lower()}%"
            clauses.append(
                "(LOWER(name) LIKE ? OR LOWER(brand) LIKE ? OR LOWER(category) LIKE ? OR LOWER(description) LIKE ?)"
            )
            params.extend([like, like, like, like])

        where = f"WHERE {' AND '.join(clauses)}" if clauses else ""
        params.append(limit)
        with self._connect() as connection:
            rows = connection.execute(
                f"SELECT * FROM products {where} ORDER BY price ASC, rating DESC LIMIT ?",
                params,
            ).fetchall()
        return [Product.model_validate(dict(row)) for row in rows]

