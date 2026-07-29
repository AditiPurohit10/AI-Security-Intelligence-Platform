"""
============================================================
Professional KPI Cards
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Redesigned with gradient border, animated value reveal,
and color-coded accent per metric type.
============================================================
"""

import streamlit as st


# Color variant map
_VARIANT_CLASSES = {
    "primary": "primary",
    "green":   "green",
    "amber":   "amber",
    "purple":  "purple",
    "default": "primary",
}


def kpi_card(
    title: str,
    value: str,
    subtitle: str,
    icon: str,
    variant: str = "primary",
):
    """
    Professional KPI Card with gradient top-border.

    Parameters
    ----------
    title    : Metric label (e.g. "Best Accuracy")
    value    : Display value (e.g. "99.87%")
    subtitle : Supporting text (e.g. model name)
    icon     : Emoji or symbol
    variant  : Color accent — "primary" | "green" | "amber" | "purple"
    """

    css_class = _VARIANT_CLASSES.get(variant, "primary")

    with st.container(border=True):
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-icon">{icon}</div>
                <div class="kpi-title">{title}</div>
                <div class="kpi-value {css_class}">{value}</div>
                <div class="kpi-subtitle">{subtitle}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )