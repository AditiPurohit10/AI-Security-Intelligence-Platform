"""
============================================================
AI Insights Engine
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Automatically generates insights from benchmark results.
============================================================
"""

import streamlit as st
import pandas as pd


def show_insights(df: pd.DataFrame):
    """
    Generate automatic benchmark insights.
    """

    if df.empty:
        st.warning("No benchmark results available.")
        return

    # ======================================================
    # Best Models
    # ======================================================

    best_accuracy = df.loc[df["accuracy"].idxmax()]

    best_balanced = df.loc[df["balanced_accuracy"].idxmax()]

    best_mcc = df.loc[df["mcc"].idxmax()]

    fastest = df.loc[df["prediction_time"].idxmin()]

    # ======================================================
    # Insights
    # ======================================================

    st.success(
        f"🏆 **Highest Accuracy:** "
        f"**{best_accuracy['model']}** "
        f"({best_accuracy['accuracy']*100:.2f}%)"
    )

    st.info(
        f"⚖ **Best Balanced Accuracy:** "
        f"**{best_balanced['model']}** "
        f"({best_balanced['balanced_accuracy']*100:.2f}%)"
    )

    st.success(
        f"🛡 **Highest MCC:** "
        f"**{best_mcc['model']}** "
        f"({best_mcc['mcc']:.4f})"
    )

    st.info(
        f"⚡ **Fastest Prediction:** "
        f"**{fastest['model']}** "
        f"({fastest['prediction_time']:.4f} sec)"
    )

    # ======================================================
    # Recommendation
    # ======================================================

    st.markdown("---")

    st.subheader("⭐ Production Recommendation")

    st.success(
        f"""
### Recommended Model

**{best_balanced['model']}**

Reasons:

- Highest balanced accuracy
- Strong generalization
- Reliable prediction performance
- Suitable for production deployment
"""
    )