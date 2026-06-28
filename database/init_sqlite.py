from __future__ import annotations

import json
import sqlite3
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "ecommerce.db"


def main() -> None:
    products = json.loads((BASE_DIR / "products.json").read_text(encoding="utf-8"))
    orders = json.loads((BASE_DIR / "orders.json").read_text(encoding="utf-8"))
    with sqlite3.connect(DB_PATH) as connection:
        connection.execute("DROP TABLE IF EXISTS products")
        connection.execute("DROP TABLE IF EXISTS orders")
        connection.execute(
            """
            CREATE TABLE products (
              id TEXT PRIMARY KEY,
              name TEXT NOT NULL,
              category TEXT NOT NULL,
              brand TEXT NOT NULL,
              price REAL NOT NULL,
              rating REAL NOT NULL,
              stock INTEGER NOT NULL,
              description TEXT NOT NULL,
              image_url TEXT NOT NULL
            )
            """
        )
        connection.execute(
            """
            CREATE TABLE orders (
              order_id TEXT PRIMARY KEY,
              product_id TEXT NOT NULL,
              quantity INTEGER NOT NULL,
              status TEXT NOT NULL,
              tracking_number TEXT NOT NULL,
              expected_delivery TEXT NOT NULL,
              customer_name TEXT NOT NULL,
              shipping_address TEXT NOT NULL,
              courier TEXT NOT NULL
            )
            """
        )
        connection.executemany(
            """
            INSERT INTO products (id, name, category, brand, price, rating, stock, description, image_url)
            VALUES (:id, :name, :category, :brand, :price, :rating, :stock, :description, :image_url)
            """,
            products,
        )
        connection.executemany(
            """
            INSERT INTO orders (order_id, product_id, quantity, status, tracking_number, expected_delivery, customer_name, shipping_address, courier)
            VALUES (:order_id, :product_id, :quantity, :status, :tracking_number, :expected_delivery, :customer_name, :shipping_address, :courier)
            """,
            orders,
        )


if __name__ == "__main__":
    main()

