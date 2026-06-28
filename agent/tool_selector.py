from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any

from agent.memory import ConversationMemory


ORDER_ID_PATTERN = re.compile(r"\bORD-\d+\b", re.IGNORECASE)
PRODUCT_ID_PATTERN = re.compile(r"\bPRD-\d+\b", re.IGNORECASE)


@dataclass(frozen=True)
class Intent:
    name: str
    order_id: str | None = None
    product_id: str | None = None
    query: str = ""
    needs_context: bool = False
    keywords: list[str] = field(default_factory=list)


class ToolSelector:
    def detect(self, message: str, memory: ConversationMemory) -> Intent:
        text = message.strip()
        lower = text.lower()
        explicit_order_id = self._first_match(ORDER_ID_PATTERN, text)
        explicit_product_id = self._first_match(PRODUCT_ID_PATTERN, text)
        order_id = explicit_order_id or memory.last_order_id
        product_id = explicit_product_id or memory.last_product_id

        if explicit_product_id and any(word in lower for word in ["available", "stock", "detail", "show", "product"]):
            return Intent("product_details", product_id=explicit_product_id)
        if any(word in lower for word in ["where", "track", "status", "delivery", "package", "shipped", "order"]):
            return Intent("track_order", order_id=order_id, needs_context=order_id is None)
        if any(word in lower for word in ["cheaper", "alternative", "recommend", "similar", "compare"]):
            return Intent("price_comparison", order_id=order_id, product_id=product_id, needs_context=product_id is None and order_id is None)
        if any(word in lower for word in ["detail", "show", "available", "stock"]):
            return Intent("product_details", product_id=product_id, order_id=order_id, query=self._clean_query(lower))
        if any(word in lower for word in ["find", "search", "available", "stock", "product"]):
            return Intent("search_product", query=self._clean_query(lower))
        return Intent("unknown", query=text)

    @staticmethod
    def _first_match(pattern: re.Pattern[str], value: str) -> str | None:
        match = pattern.search(value)
        return match.group(0).upper() if match else None

    @staticmethod
    def _clean_query(value: str) -> str:
        noise = ["find", "search", "show", "product", "products", "details", "available", "stock", "for", "me"]
        terms = [term for term in re.sub(r"[^a-z0-9 -]", " ", value).split() if term not in noise]
        return " ".join(terms)
