from __future__ import annotations

from models import AgentResponse, Order, Product, ResponseType
from utils.formatter import format_currency


class ResponseGenerator:
    def missing_context(self, intent_name: str) -> AgentResponse:
        return AgentResponse(
            type=ResponseType.ERROR,
            title="I need one more detail",
            message="Please share an order ID like ORD-1002 or a product ID like PRD-1001 so I can look up the right record.",
            suggestions=["Track ORD-1002", "Show PRD-1001 details", "Find running shoes"],
            reasoning={"intent": intent_name},
        )

    def not_found(self, item: str, value: str | None) -> AgentResponse:
        target = f" {value}" if value else ""
        return AgentResponse(
            type=ResponseType.ERROR,
            title=f"{item.title()} not found",
            message=f"I couldn't find that {item}{target}. Please verify the details and try again.",
            suggestions=["Track ORD-1002", "Search for shoes", "Show product details"],
        )

    def unknown(self) -> AgentResponse:
        return AgentResponse(
            type=ResponseType.TEXT,
            title="How can I help?",
            message="I can help track orders, show product details, compare similar products, or find cheaper alternatives.",
            suggestions=["Where is ORD-1002?", "Show PRD-1001 details", "Find cheaper alternatives"],
        )

    def order_status(self, order: Order, product: Product | None) -> AgentResponse:
        product_name = product.name if product else "your item"
        message = (
            f"Good news, {order.customer_name}. {product_name} is currently {order.status.lower()} "
            f"and is expected by {order.expected_delivery}."
        )
        return AgentResponse(
            type=ResponseType.ORDER,
            title=f"Order {order.order_id}",
            message=message,
            data={"order": order.model_dump(), "product": product.model_dump() if product else None},
            suggestions=["Show product details", "Find cheaper alternatives", "Track another order"],
        )

    def product_details(self, product: Product) -> AgentResponse:
        availability = "in stock" if product.is_available else "currently out of stock"
        return AgentResponse(
            type=ResponseType.PRODUCT,
            title=product.name,
            message=f"{product.name} is {availability} at {format_currency(product.price)} with a {product.rating:.1f}/5 rating.",
            data={"product": product.model_dump()},
            suggestions=["Compare similar products", "Find cheaper alternatives", "Track my order"],
        )

    def product_search(self, products: list[Product], query: str) -> AgentResponse:
        if not products:
            return AgentResponse(
                type=ResponseType.ERROR,
                title="No products matched",
                message="No products matched your search. Try a different keyword or category.",
                suggestions=["Find running shoes", "Search backpacks", "Show PRD-1001 details"],
            )
        return AgentResponse(
            type=ResponseType.PRODUCT,
            title="Products found",
            message=f"I found {len(products)} product{'s' if len(products) != 1 else ''} for {query or 'your search'}.",
            data={"products": [product.model_dump() for product in products]},
            suggestions=["Compare similar products", "Find cheaper alternatives", "Show product details"],
        )

    def comparison(self, original: Product, alternatives: list[Product]) -> AgentResponse:
        cheaper = [product for product in alternatives if product.price < original.price]
        if not cheaper:
            return AgentResponse(
                type=ResponseType.ERROR,
                title="No cheaper alternatives found",
                message=f"I checked similar {original.category.lower()} products but did not find a lower-priced option.",
                data={"original": original.model_dump(), "alternatives": [product.model_dump() for product in alternatives]},
                suggestions=["Search another category", "Show product details", "Track another order"],
            )
        best_saving = original.price - cheaper[0].price
        comparison_items = []
        for product in cheaper:
            comparison_items.append(
                {
                    **product.model_dump(),
                    "savings": original.price - product.price,
                    "rating_delta": round(product.rating - original.rating, 1),
                    "stock_delta": product.stock - original.stock,
                    "key_difference": self._key_difference(original, product),
                }
            )
        return AgentResponse(
            type=ResponseType.COMPARISON,
            title="Cheaper alternatives",
            message=f"I found {len(cheaper)} similar option{'s' if len(cheaper) != 1 else ''}. The best upfront saving is {format_currency(best_saving)}.",
            data={"original": original.model_dump(), "alternatives": comparison_items},
            suggestions=["Show product details", "Track another order", "Find more products"],
        )

    @staticmethod
    def _key_difference(original: Product, alternative: Product) -> str:
        saving = original.price - alternative.price
        rating_delta = alternative.rating - original.rating
        if rating_delta > 0:
            return f"{format_currency(saving)} cheaper with a {rating_delta:.1f}-point higher rating."
        if rating_delta < 0:
            return f"{format_currency(saving)} cheaper with a {abs(rating_delta):.1f}-point lower rating."
        return f"{format_currency(saving)} cheaper with the same customer rating."
