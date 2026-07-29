"""
============================================================
Home Dashboard
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Enterprise Security Operations Center Dashboard
============================================================
"""

import streamlit as st

from components.cards import metric_card
from components.status import system_status
from components.footer import show_footer

from services.benchmark_service import BenchmarkService


# ==========================================================
# HOME PAGE
# ==========================================================

def show_home():
    """
    Render Home Dashboard
    """

    benchmark = BenchmarkService()

    metrics = benchmark.metrics()
    summary = benchmark.summary()

    # ======================================================
    # Welcome Section
    # ======================================================

    st.markdown(
        """
### 👋 Welcome

Monitor, analyze and detect cyber attacks using the
**AI Security Intelligence Platform (ASIP)**.

This dashboard combines Machine Learning, Threat Intelligence,
and Explainable AI to provide enterprise-grade intrusion detection.
"""
    )

    st.divider()

    # ======================================================
    # Dashboard Overview
    # ======================================================

    st.subheader("📊 Dashboard Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        metric_card(
            "📂",
            "Dataset",
            "CICIDS2017",
            "2.52 Million Records"
        )

    with col2:
        metric_card(
            "🤖",
            "Models",
            str(len(metrics)),
            "Traditional + Ensemble"
        )

    with col3:
        metric_card(
            "🏆",
            "Best Accuracy",
            f"{summary['accuracy']}%",
            summary["best_accuracy_model"]
        )

    with col4:
        metric_card(
            "🛡",
            "Attack Classes",
            "12",
            "Network Threats"
        )

    st.divider()

    # ======================================================
    # System Status
    # ======================================================

    st.subheader("⚙️ System Status")

    left, right = st.columns(2)

    with left:
        system_status("Backend Connected", True)
        system_status("Models Loaded", True)

    with right:
        system_status("Threat Intelligence Ready", True)
        system_status("Dashboard Online", True)

    st.divider()

    # ======================================================
    # Top Models
    # ======================================================

    st.subheader("🏆 Top Performing Models")

    top_models = (
        metrics.sort_values(
            by="accuracy",
            ascending=False
        )
        .head(5)
    )

    st.dataframe(
        top_models[
            [
                "model",
                "accuracy",
                "balanced_accuracy",
                "mcc",
            ]
        ],
        use_container_width=True,
        hide_index=True,
    )

    st.divider()

    # ======================================================
    # Platform Features
    # ======================================================

    st.subheader("🚀 Platform Features")

    c1, c2 = st.columns(2)

    with c1:

        st.success("✅ Machine Learning Detection")
        st.success("✅ Stacking Ensemble")
        st.success("✅ Interactive Dashboard")
        st.success("✅ Performance Analytics")

    with c2:

        st.info("🛡 Live Detection")
        st.info("🚨 Threat Intelligence")
        st.info("📈 Explainability")
        st.info("📄 Report Generation")

    st.divider()

    show_footer()