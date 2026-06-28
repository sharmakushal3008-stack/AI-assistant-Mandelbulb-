from __future__ import annotations

from datetime import UTC, datetime
from enum import StrEnum
from typing import Any

from pydantic import BaseModel, Field


class ResponseType(StrEnum):
    TEXT = "text"
    ORDER = "order"
    PRODUCT = "product"
    COMPARISON = "comparison"
    ERROR = "error"


class AgentResponse(BaseModel):
    type: ResponseType
    title: str
    message: str
    data: dict[str, Any] = Field(default_factory=dict)
    suggestions: list[str] = Field(default_factory=list)
    reasoning: dict[str, Any] = Field(default_factory=dict)
    timestamp: datetime = Field(default_factory=lambda: datetime.now(UTC))
