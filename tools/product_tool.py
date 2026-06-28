from __future__ import annotations

from models import Product
from repositories.repository import Repository
from tools.base_tool import BaseTool


class ProductTool(BaseTool[Product]):
    name = "get_product"

    def __init__(self, repository: Repository) -> None:
        self.repository = repository

    def execute(self, product_id: str) -> Product | None:
        return self.repository.get_product(product_id)

