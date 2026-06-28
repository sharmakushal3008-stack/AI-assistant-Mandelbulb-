from __future__ import annotations

import json
from pathlib import Path

from config import ORDERS_JSON, PRODUCTS_JSON
from models import Order, Product
from repositories.repository import Repository


class JSONRepository(Repository):
    def __init__(self, products_path: Path = PRODUCTS_JSON, orders_path: Path = ORDERS_JSON) -> None:
        self.products_path = products_path
        self.orders_path = orders_path
        self._products = self._load_products()
        self._orders = self._load_orders()

    def _load_products(self) -> list[Product]:
        with self.products_path.open("r", encoding="utf-8") as file:
            return [Product.model_validate(item) for item in json.load(file)]

    def _load_orders(self) -> list[Order]:
        with self.orders_path.open("r", encoding="utf-8") as file:
            return [Order.model_validate(item) for item in json.load(file)]

    def get_order(self, order_id: str) -> Order | None:
        normalized = order_id.strip().upper()
        return next((order for order in self._orders if order.order_id.upper() == normalized), None)

    def get_product(self, product_id: str) -> Product | None:
        normalized = product_id.strip().upper()
        return next((product for product in self._products if product.id.upper() == normalized), None)

    def search_products(
        self,
        query: str = "",
        category: str | None = None,
        max_price: float | None = None,
        exclude_product_id: str | None = None,
        limit: int = 5,
    ) -> list[Product]:
        terms = query.lower().split()
        category_lower = category.lower() if category else None
        excluded = exclude_product_id.upper() if exclude_product_id else None

        def matches(product: Product) -> bool:
            searchable = f"{product.name} {product.brand} {product.category} {product.description}".lower()
            if excluded and product.id.upper() == excluded:
                return False
            if category_lower and product.category.lower() != category_lower:
                return False
            if max_price is not None and product.price >= max_price:
                return False
            if terms and not all(term in searchable for term in terms):
                return False
            return True

        results = [product for product in self._products if matches(product)]
        return sorted(results, key=lambda product: (product.price, -product.rating))[:limit]

