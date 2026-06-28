from __future__ import annotations

from dataclasses import dataclass

from agent.tool_selector import Intent


@dataclass(frozen=True)
class ToolStep:
    tool_name: str
    args: dict[str, object]


class ToolPlanner:
    def plan(self, intent: Intent) -> list[ToolStep]:
        if intent.name == "track_order" and intent.order_id:
            return [ToolStep("get_order", {"order_id": intent.order_id}), ToolStep("get_product", {"from_order": True})]
        if intent.name == "product_details":
            if intent.product_id:
                return [ToolStep("get_product", {"product_id": intent.product_id})]
            if intent.order_id:
                return [ToolStep("get_order", {"order_id": intent.order_id}), ToolStep("get_product", {"from_order": True})]
            return [ToolStep("search_products", {"query": intent.query, "limit": 3})]
        if intent.name == "price_comparison":
            steps: list[ToolStep] = []
            if intent.product_id:
                steps.append(ToolStep("get_product", {"product_id": intent.product_id}))
            elif intent.order_id:
                steps.extend([ToolStep("get_order", {"order_id": intent.order_id}), ToolStep("get_product", {"from_order": True})])
            steps.append(ToolStep("search_products", {"similar_to_current": True, "limit": 3}))
            return steps
        if intent.name == "search_product":
            return [ToolStep("search_products", {"query": intent.query, "limit": 5})]
        return []

