from __future__ import annotations

from abc import ABC, abstractmethod

from models import Order, Product


class Repository(ABC):
    @abstractmethod
    def get_order(self, order_id: str) -> Order | None:
        raise NotImplementedError

    @abstractmethod
    def get_product(self, product_id: str) -> Product | None:
        raise NotImplementedError

    @abstractmethod
    def search_products(
        self,
        query: str = "",
        category: str | None = None,
        max_price: float | None = None,
        exclude_product_id: str | None = None,
        limit: int = 5,
    ) -> list[Product]:
        raise NotImplementedError

