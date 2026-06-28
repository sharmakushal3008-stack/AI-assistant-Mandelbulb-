from __future__ import annotations


def format_currency(value: float) -> str:
    return f"Rs. {value:,.0f}"


def stock_label(stock: int) -> str:
    return "In Stock" if stock > 0 else "Out of Stock"

