from __future__ import annotations

from agent.memory import ConversationMemory
from agent.run_agent import SupportAgent
from models import ResponseType
from repositories.json_repository import JSONRepository
from repositories.sqlite_repository import SQLiteRepository


def make_agent() -> SupportAgent:
    return SupportAgent(JSONRepository(), ConversationMemory())


def test_tracks_order_and_fetches_product() -> None:
    response = make_agent().handle("Where is ORD-1002?")

    assert response.type == ResponseType.ORDER
    assert response.data["order"]["order_id"] == "ORD-1002"
    assert response.data["product"]["id"] == "PRD-1001"
    assert [step["tool"] for step in response.reasoning["tool_chain"]] == ["get_order", "get_product"]


def test_recommends_cheaper_alternatives_with_tool_chaining() -> None:
    agent = make_agent()
    agent.handle("Where is ORD-1002?")
    response = agent.handle("Can you suggest something cheaper?")

    assert response.type == ResponseType.COMPARISON
    assert response.data["original"]["id"] == "PRD-1001"
    assert response.data["alternatives"]
    assert all(item["price"] < response.data["original"]["price"] for item in response.data["alternatives"])


def test_invalid_order_returns_friendly_error() -> None:
    response = make_agent().handle("Track ORD-5000")

    assert response.type == ResponseType.ERROR
    assert "couldn't find" in response.message.lower()


def test_product_availability_by_id_uses_product_details() -> None:
    response = make_agent().handle("Is PRD-2002 available?")

    assert response.type == ResponseType.PRODUCT
    assert response.data["product"]["id"] == "PRD-2002"
    assert "out of stock" in response.message.lower()
    assert [step["tool"] for step in response.reasoning["tool_chain"]] == ["get_product"]


def test_empty_search_returns_structured_error() -> None:
    response = make_agent().handle("Find velvet moon boots")

    assert response.type == ResponseType.ERROR
    assert "No products matched" == response.title


def test_sqlite_repository_matches_json_for_order_lookup() -> None:
    response = SupportAgent(SQLiteRepository(), ConversationMemory()).handle("Where is ORD-1002?")

    assert response.type == ResponseType.ORDER
    assert response.data["order"]["order_id"] == "ORD-1002"
    assert response.data["product"]["id"] == "PRD-1001"


def test_tool_trace_includes_sanitized_result_summary() -> None:
    response = make_agent().handle("Where is ORD-1002?")

    first_step = response.reasoning["tool_chain"][0]
    assert first_step["result"] == {"order_id": "ORD-1002", "product_id": "PRD-1001", "status": "Shipped"}
    assert "shipping_address" not in first_step["result"]


def test_run_agent_wrapper() -> None:
    from agent.run_agent import run_agent
    result = run_agent("Where is ORD-1002?")
    assert isinstance(result, str)
    assert "ORD-1002" in result or "shipped" in result.lower()
