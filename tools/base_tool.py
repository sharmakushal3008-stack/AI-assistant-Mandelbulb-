from __future__ import annotations

from dataclasses import dataclass
from time import perf_counter
from typing import Generic, TypeVar


T = TypeVar("T")


@dataclass(frozen=True)
class ToolResult(Generic[T]):
    tool_name: str
    ok: bool
    data: T | None
    error: str | None
    execution_ms: float


class BaseTool(Generic[T]):
    name = "base_tool"

    def run(self, *args: object, **kwargs: object) -> ToolResult[T]:
        start = perf_counter()
        try:
            data = self.execute(*args, **kwargs)
            return ToolResult(self.name, data is not None, data, None, (perf_counter() - start) * 1000)
        except Exception as exc:
            return ToolResult(self.name, False, None, str(exc), (perf_counter() - start) * 1000)

    def execute(self, *args: object, **kwargs: object) -> T | None:
        raise NotImplementedError

