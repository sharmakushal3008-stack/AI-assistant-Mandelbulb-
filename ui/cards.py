from __future__ import annotations

import streamlit as st

from utils.formatter import format_currency
from utils.helpers import escape


def status_badge(status: str) -> str:
    normalized = status.lower()
    tone = "success" if normalized == "delivered" else "info"
    if normalized in {"processing", "packed"}:
        tone = "warning"
    if normalized == "cancelled":
        tone = "error"
    return f'<span class="badge {tone}">{escape(status)}</span>'


def render_product_card(product: dict) -> None:
    availability = "In Stock" if int(product["stock"]) > 0 else "Out of Stock"
    tone = "success" if int(product["stock"]) > 0 else "error"
    st.markdown(
        f"""
        <div class="rich-card product-card">
          <img class="product-image" src="{escape(product['image_url'])}" alt="{escape(product['name'])}" />
          <div>
            <p class="card-title">{escape(product['name'])}</p>
            <div class="meta">{escape(product['brand'])} · {escape(product['category'])} · {float(product['rating']):.1f}/5</div>
            <div class="price">{format_currency(float(product['price']))}</div>
            <p class="meta">{escape(product['description'])}</p>
            <span class="badge {tone}">{availability}</span>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_order_card(order: dict, product: dict | None) -> None:
    product_name = product["name"] if product else "Product"
    st.markdown(
        f"""
        <div class="rich-card">
          <p class="card-title">Order {escape(order['order_id'])}</p>
          <p class="meta">{escape(product_name)} · Qty {escape(order['quantity'])}</p>
          <p>Status: {status_badge(order['status'])}</p>
          <p><strong>Expected delivery:</strong> {escape(order['expected_delivery'])}</p>
          <p><strong>Tracking:</strong> {escape(order['tracking_number'])} · {escape(order['courier'])}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.expander("View shipping details"):
        st.write(order["shipping_address"])


def render_error_card(title: str, message: str) -> None:
    st.markdown(
        f"""
        <div class="rich-card">
          <p class="card-title">{escape(title)}</p>
          <p>{escape(message)}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

