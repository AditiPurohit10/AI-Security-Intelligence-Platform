"""
============================================================
Prediction Summary Component
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Displays prediction statistics after intrusion detection.
============================================================
"""

import streamlit as st
import pandas as pd


def show_prediction_summary(result: pd.DataFrame):
    """
    Display prediction summary cards.

    Parameters
    ----------
    result : pd.DataFrame
        DataFrame containing a 'Prediction' column.
    """

    if result.empty or "Prediction" not in result.columns:
        st.warning("No prediction results available.")
        return

    total = len(result)

    benign = (result["Prediction"] == 0).sum()

    attacks = total - benign

    attack_rate = (attacks / total) * 100 if total else 0

    st.subheader("📊 Prediction Summary")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric(
            "Total Records",
            f"{total:,}"
        )

    with c2:
        st.metric(
            "Benign",
            f"{benign:,}"
        )

    with c3:
        st.metric(
            "Attacks",
            f"{attacks:,}"
        )

    with c4:
        st.metric(
            "Attack Rate",
            f"{attack_rate:.2f}%"
        )