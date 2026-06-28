from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class ConversationMemory:
    messages: list[dict[str, str]] = field(default_factory=list)
    last_order_id: str | None = None
    last_product_id: str | None = None
    last_category: str | None = None

    def add_message(self, role: str, content: str) -> None:
        self.messages.append({"role": role, "content": content})
        self.messages = self.messages[-12:]

    def remember(self, **kwargs: Any) -> None:
        for key, value in kwargs.items():
            if value is not None and hasattr(self, key):
                setattr(self, key, value)

