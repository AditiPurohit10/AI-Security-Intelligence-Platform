"""
============================================================
SHAP Explainability Card
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Displays SHAP Feature Importance.
============================================================
"""

import streamlit as st
import pandas as pd


def show_shap_card(feature_importance: pd.DataFrame):
    """
    Display SHAP Explainability.
    """

    st.subheader("🧠 AI Explainability")

    st.caption(
        "Top features that influenced the model prediction."
    )

    if feature_importance is None or feature_importance.empty:

        st.warning(
            "No SHAP explanation available."
        )

        return

    # =====================================================
    # Horizontal Bar Chart
    # =====================================================

    chart = (
        feature_importance
        .set_index("Feature")
        .sort_values(
            by="Importance",
            ascending=True
        )
    )

    st.markdown("### 📊 Feature Importance")

    st.bar_chart(chart)

    st.divider()

    # =====================================================
    # Table
    # =====================================================

    st.markdown("### 📋 Top Features")

    st.dataframe(

        feature_importance,

        use_container_width=True,

        hide_index=True

    )