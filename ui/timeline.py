from __future__ import annotations

import streamlit as st

from utils.constants import STATUS_STEPS
from utils.helpers import escape


def render_order_timeline(status: str) -> None:
    normalized_steps = [step.lower() for step in STATUS_STEPS]
    current = normalized_steps.index(status.lower()) if status.lower() in normalized_steps else 0
    html = ['<div class="rich-card"><p class="card-title">Order Progress</p><div class="timeline">']
    for index, step in enumerate(STATUS_STEPS):
        state = "done" if index <= current else ""
        marker = "Done" if index <= current else "Pending"
        html.append(f'<div class="timeline-step {state}"><strong>{escape(marker)}</strong><br>{escape(step)}</div>')
    html.append("</div></div>")
    st.markdown("".join(html), unsafe_allow_html=True)

