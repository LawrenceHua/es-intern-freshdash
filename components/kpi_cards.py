"""
Reusable KPI Card Components

TODO: Create helper functions that generate styled metric cards.
"""

import streamlit as st


def render_kpi(label: str, value: str, delta: str = None, color: str = "blue"):
    """
    TODO: Render a styled KPI card.
    Hint: Use st.metric() or st.markdown() with custom HTML.
    """
    st.metric(label, value, delta=delta)
