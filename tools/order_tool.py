from __future__ import annotations

from models import Order
from repositories.repository import Repository
from tools.base_tool import BaseTool


class OrderTool(BaseTool[Order]):
    name = "get_order"

    def __init__(self, repository: Repository) -> None:
        self.repository = repository

    def execute(self, order_id: str) -> Order | None:
        return self.repository.get_order(order_id)

