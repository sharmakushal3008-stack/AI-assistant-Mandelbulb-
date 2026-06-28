from __future__ import annotations

from models import Product
from repositories.repository import Repository
from tools.base_tool import BaseTool


class SearchProductsTool(BaseTool[list[Product]]):
    name = "search_products"

    def __init__(self, repository: Repository) -> None:
        self.repository = repository

    def execute(
        self,
        query: str = "",
        category: str | None = None,
        max_price: float | None = None,
        exclude_product_id: str | None = None,
        limit: int = 5,
    ) -> list[Product]:
        return self.repository.search_products(
            query=query,
            category=category,
            max_price=max_price,
            exclude_product_id=exclude_product_id,
            limit=limit,
        )

