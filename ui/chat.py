from __future__ import annotations

import streamlit as st

from models import AgentResponse, ResponseType
from ui.cards import render_error_card, render_order_card, render_product_card
from ui.comparison import render_comparison
from ui.timeline import render_order_timeline
from utils.helpers import escape


def render_header() -> None:
    st.markdown(
        """
        <div class="app-header">
          <div>
            <h1 class="brand-title">AI Shopping Assistant</h1>
            <p class="brand-subtitle">Ask me anything about your orders or products.</p>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_landing(on_select) -> None:
    prompts = [
        "Where is ORD-1004?",
        "Find headphones",
        "Show PRD-4001 details",
        "Compare smartwatches",
        "Find cheaper alternatives",
        "Track my package",
    ]
    col1, col2, col3 = st.columns(3)
    for i, prompt in enumerate(prompts):
        col = [col1, col2, col3][i % 3]
        col.button(
            prompt,
            key=f"landing_chip_{i}",
            on_click=on_select,
            args=(prompt,),
            use_container_width=True,
        )


def render_message(role: str, content: str) -> None:
    css_role = "user" if role == "user" else "assistant"
    st.markdown(
        f"""
        <div class="message-row {css_role}">
          <div class="message-bubble {css_role}">{escape(content)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_response(
    response: AgentResponse,
    msg_idx: int,
    on_suggestion_click,
    show_reasoning: bool = False,
) -> None:
    render_message("assistant", response.message)
    if response.type == ResponseType.ORDER:
        order = response.data["order"]
        product = response.data.get("product")
        render_order_card(order, product)
        render_order_timeline(order["status"])
    elif response.type == ResponseType.PRODUCT:
        if response.data.get("product"):
            render_product_card(response.data["product"])
        for product in response.data.get("products", []):
            render_product_card(product)
    elif response.type == ResponseType.COMPARISON:
        render_comparison(response.data["original"], response.data.get("alternatives", []))
    elif response.type == ResponseType.ERROR:
        render_error_card(response.title, response.message)

    if response.suggestions:
        # Wrap buttons in a styled div container
        st.markdown('<div class="suggestions">', unsafe_allow_html=True)
        cols = st.columns(len(response.suggestions))
        for idx, suggestion in enumerate(response.suggestions):
            with cols[idx]:
                st.button(
                    suggestion,
                    key=f"sugg_{msg_idx}_{idx}",
                    on_click=on_suggestion_click,
                    args=(suggestion,),
                    use_container_width=True,
                )
        st.markdown('</div>', unsafe_allow_html=True)

    if show_reasoning and response.reasoning:
        with st.expander("Agent reasoning"):
            st.json(response.reasoning)

