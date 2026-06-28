from __future__ import annotations

import streamlit as st

from utils.formatter import format_currency
from utils.helpers import escape


def render_comparison(original: dict, alternatives: list[dict]) -> None:
    st.markdown(
        (
            '<div class="rich-card product-card">'
            f'<img class="product-image" src="{escape(original["image_url"])}" alt="{escape(original["name"])}" />'
            '<div>'
            '<p class="card-title">Ordered product</p>'
            f"<div>{escape(original['name'])}</div>"
            f'<div class="price">{format_currency(float(original["price"]))}</div>'
            f'<div class="meta">{float(original["rating"]):.1f}/5 &middot; {escape(original["category"])}</div>'
            '</div>'
            "</div>"
        ),
        unsafe_allow_html=True,
    )
    cards = ['<div class="comparison-grid">']
    for product in alternatives:
        saving = float(original["price"]) - float(product["price"])
        cards.append(
            (
                '<div class="rich-card">'
                f'<img class="comparison-image" src="{escape(product["image_url"])}" alt="{escape(product["name"])}" />'
                f'<p class="card-title">{escape(product["name"])}</p>'
                f'<div class="meta">{escape(product["brand"])} &middot; {float(product["rating"]):.1f}/5</div>'
                f'<div class="price">{format_currency(float(product["price"]))}</div>'
                f'<p class="meta">{escape(product.get("key_difference", "Lower-priced similar product."))}</p>'
                f'<span class="badge success">Save {format_currency(saving)}</span>'
                "</div>"
            )
        )
    cards.append("</div>")
    st.markdown("".join(cards), unsafe_allow_html=True)
