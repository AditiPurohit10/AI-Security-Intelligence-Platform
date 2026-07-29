"""
============================================================
Confidence Meter
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Displays prediction confidence.
============================================================
"""

import streamlit as st


def show_confidence_meter(confidence: float):
    """
    Display confidence score.
    """

    st.subheader("🎯 Prediction Confidence")

    value = float(confidence)

    st.progress(value / 100)

    st.metric(

        label="Model Confidence",

        value=f"{value:.2f}%"

    )

    if value >= 90:

        st.success(
            "🟢 Very High Confidence\n\n"
            "The ensemble model is highly confident."
        )

    elif value >= 75:

        st.info(
            "🔵 High Confidence\n\n"
            "Prediction is reliable."
        )

    elif value >= 60:

        st.warning(
            "🟡 Moderate Confidence\n\n"
            "Review before taking action."
        )

    else:

        st.error(
            "🔴 Low Confidence\n\n"
            "Prediction should be verified."
        )