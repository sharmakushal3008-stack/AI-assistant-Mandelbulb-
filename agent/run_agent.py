from __future__ import annotations

from typing import Any

from agent.memory import ConversationMemory
from agent.planner import ToolPlanner, ToolStep
from agent.response_generator import ResponseGenerator
from agent.tool_selector import ToolSelector
from models import AgentResponse, Order, Product, ResponseType
from repositories.repository import Repository
from services.logger import log_agent_event
from tools.order_tool import OrderTool
from tools.product_tool import ProductTool
from tools.search_tool import SearchProductsTool


class SupportAgent:
    def __init__(self, repository: Repository, memory: ConversationMemory | None = None, llm_service: Any = None) -> None:
        self.repository = repository
        self.memory = memory or ConversationMemory()
        if llm_service is None:
            from services.llm_service import LLMService
            self.llm_service = LLMService()
        else:
            self.llm_service = llm_service
        self.selector = ToolSelector()
        self.planner = ToolPlanner()
        self.responses = ResponseGenerator()
        self.tools = {
            "get_order": OrderTool(repository),
            "get_product": ProductTool(repository),
            "search_products": SearchProductsTool(repository),
        }

    def handle(self, message: str) -> AgentResponse:
        self.memory.add_message("user", message)
        intent = self.selector.detect(message, self.memory)
        if intent.needs_context:
            response = self.responses.missing_context(intent.name)
            self._finish(message, intent.name, [], response)
            return response

        steps = self.planner.plan(intent)
        context: dict[str, Any] = {}
        tool_trace: list[dict[str, Any]] = []

        for step in steps:
            result = self._execute_step(step, context)
            tool_trace.append(
                {
                    "tool": result.tool_name,
                    "ok": result.ok,
                    "execution_ms": round(result.execution_ms, 2),
                    "error": result.error,
                    "result": self._summarize_tool_result(result.data),
                }
            )
            if not result.ok or result.data is None:
                response = self.responses.not_found(self._missing_item(step), self._missing_value(step, context))
                self._finish(message, intent.name, tool_trace, response)
                return response
            self._store_result(result.tool_name, result.data, context)

        # Build rules-based response first to populate standard serialized data payloads
        response = self._build_response(intent.name, context, message)

        # Rephrase conversational text with LLM if enabled
        if self.llm_service and self.llm_service.enabled:
            # Build memory context
            memory_context = ""
            for msg in self.memory.messages[:-1]:
                memory_context += f"{msg['role'].upper()}: {msg['content']}\n"
            
            # Format tool results
            tool_results = {}
            for k, v in context.items():
                tool_results[k] = self._summarize_tool_result(v)
                
            llm_resp = self.llm_service.generate_response(intent.name, message, tool_results, memory_context)
            if llm_resp and "message" in llm_resp:
                response.message = llm_resp["message"]
                if "suggestions" in llm_resp:
                    response.suggestions = llm_resp["suggestions"]

        response.reasoning = {"intent": intent.name, "tool_chain": tool_trace}
        self._remember_context(context)
        self.memory.add_message("assistant", response.message)
        self._finish(message, intent.name, tool_trace, response)
        return response

    def _execute_step(self, step: ToolStep, context: dict[str, Any]):
        args = dict(step.args)
        if args.pop("from_order", False):
            order: Order | None = context.get("order")
            args["product_id"] = order.product_id if order else ""
        if args.pop("similar_to_current", False):
            product: Product | None = context.get("product")
            args["query"] = ""
            args["category"] = product.category if product else None
            args["max_price"] = product.price if product else None
            args["exclude_product_id"] = product.id if product else None
        return self.tools[step.tool_name].run(**args)

    @staticmethod
    def _store_result(tool_name: str, data: Any, context: dict[str, Any]) -> None:
        if tool_name == "get_order":
            context["order"] = data
        elif tool_name == "get_product":
            context["product"] = data
        elif tool_name == "search_products":
            context["products"] = data

    def _build_response(self, intent_name: str, context: dict[str, Any], message: str) -> AgentResponse:
        if intent_name == "track_order":
            return self.responses.order_status(context["order"], context.get("product"))
        if intent_name == "product_details":
            if "product" in context:
                return self.responses.product_details(context["product"])
            return self.responses.product_search(context.get("products", []), message)
        if intent_name == "price_comparison":
            return self.responses.comparison(context["product"], context.get("products", []))
        if intent_name == "search_product":
            return self.responses.product_search(context.get("products", []), message)
        return self.responses.unknown()

    def _remember_context(self, context: dict[str, Any]) -> None:
        order: Order | None = context.get("order")
        product: Product | None = context.get("product")
        self.memory.remember(
            last_order_id=order.order_id if order else None,
            last_product_id=product.id if product else None,
            last_category=product.category if product else None,
        )

    @staticmethod
    def _missing_item(step: ToolStep) -> str:
        return "order" if step.tool_name == "get_order" else "product"

    @staticmethod
    def _missing_value(step: ToolStep, context: dict[str, Any]) -> str | None:
        if step.tool_name == "get_order":
            return str(step.args.get("order_id", ""))
        if step.args.get("from_order") and context.get("order"):
            return context["order"].product_id
        return str(step.args.get("product_id", ""))

    @staticmethod
    def _finish(question: str, intent: str, tool_trace: list[dict[str, Any]], response: AgentResponse) -> None:
        log_agent_event(
            {
                "question": question,
                "detected_intent": intent,
                "selected_tools": [item["tool"] for item in tool_trace],
                "tool_trace": tool_trace,
                "response_type": response.type,
                "response_generated": response.message,
            }
        )

    @staticmethod
    def _summarize_tool_result(data: Any) -> dict[str, Any] | None:
        if data is None:
            return None
        if isinstance(data, Order):
            return {"order_id": data.order_id, "product_id": data.product_id, "status": data.status}
        if isinstance(data, Product):
            return {"product_id": data.id, "name": data.name, "price": data.price, "stock": data.stock}
        if isinstance(data, list):
            return {"count": len(data), "ids": [getattr(item, "id", None) for item in data[:5]]}
        return {"type": type(data).__name__}

    @staticmethod
    def _determine_response_type(intent_name: str) -> ResponseType:
        if intent_name == "track_order":
            return ResponseType.ORDER
        if intent_name in {"product_details", "search_product"}:
            return ResponseType.PRODUCT
        if intent_name == "price_comparison":
            return ResponseType.COMPARISON
        return ResponseType.TEXT


def run_agent(question: str) -> str:
    """Entry point function required by the assignment guidelines."""
    from repositories.factory import get_repository
    repository = get_repository()
    agent = SupportAgent(repository=repository)
    response = agent.handle(question)
    return response.message
