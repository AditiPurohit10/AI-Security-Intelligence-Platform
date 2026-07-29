"""
============================================================
Model Performance Dashboard
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Enterprise Model Benchmark Dashboard — 5 analysis tabs:
  1. Overview       — KPI cards + accuracy/MCC bar charts
  2. Confusion Matrix
  3. Classification Report + Per-Class Accuracy
  4. ROC & PR Curves
  5. Model Comparison — radar + full table
============================================================
"""

import streamlit as st

from services.benchmark_service import BenchmarkService

from components.kpi import kpi_card

from components.charts import (
    accuracy_chart,
    balanced_accuracy_chart,
    training_time_chart,
    prediction_time_chart,
    mcc_chart,
)

from components.eval_charts import (
    confusion_matrix_chart,
    classification_report_chart,
    per_class_accuracy_chart,
    roc_curve_chart,
    pr_curve_chart,
    model_radar_chart,
    auc_summary_table,
)

from components.insights import show_insights
from components.leaderboard import show_leaderboard


# ============================================================
# Constants
# ============================================================

MODELS = ["XGBoost", "CatBoost", "RandomForest", "DecisionTree", "StackingMeta"]

MODEL_DISPLAY = {
    "XGBoost":      "XGBoost",
    "CatBoost":     "CatBoost",
    "RandomForest": "Random Forest",
    "DecisionTree": "Decision Tree",
    "StackingMeta": "Stacking Ensemble",
}

CLASS_NAMES = {
    0: "BENIGN",          1: "Bot",
    2: "DDoS",            3: "DoS GoldenEye",
    4: "DoS Hulk",        5: "DoS Slowhttptest",
    6: "DoS Slowloris",   7: "FTP-Patator",
    8: "Heartbleed",      9: "Infiltration",
    10: "PortScan",       11: "Web Attack",
}


# ============================================================
# Model Performance View
# ============================================================

def show_model_performance():
    """
    Render the full Model Performance dashboard.
    """

    # ── Load data ───────────────────────────────────────────
    benchmark = BenchmarkService()
    metrics   = benchmark.metrics()
    summary   = benchmark.summary()
    ranking   = benchmark.ranking()

    # ── Page header ─────────────────────────────────────────
    st.title("📊 Model Performance")
    st.markdown(
        "Compare and evaluate every trained model on the CICIDS 2017 dataset. "
        "Use the tabs below to explore accuracy metrics, confusion matrices, "
        "ROC/PR curves and cross-model comparisons."
    )

    # ── KPI Summary row ─────────────────────────────────────
    c1, c2, c3, c4 = st.columns(4)

    with c1:
        kpi_card(
            title="Best Accuracy",
            value=f"{summary['accuracy']}%",
            subtitle=MODEL_DISPLAY.get(summary['best_accuracy_model'], summary['best_accuracy_model']),
            icon="🏆",
            variant="primary",
        )
    with c2:
        kpi_card(
            title="Balanced Accuracy",
            value=f"{summary['balanced_accuracy']}%",
            subtitle=MODEL_DISPLAY.get(summary['best_model'], summary['best_model']),
            icon="⚖️",
            variant="green",
        )
    with c3:
        kpi_card(
            title="Fastest Prediction",
            value=f"{summary['prediction_time']} s",
            subtitle="Lowest inference time",
            icon="⚡",
            variant="amber",
        )
    with c4:
        kpi_card(
            title="Highest MCC",
            value=f"{summary['mcc']}",
            subtitle="Matthews Correlation",
            icon="🛡️",
            variant="purple",
        )

    st.divider()

    # ── Tabs ────────────────────────────────────────────────
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📈 Overview",
        "🔢 Confusion Matrix",
        "📋 Classification Report",
        "📉 ROC & PR Curves",
        "🆚 Model Comparison",
    ])

    # ============================================================
    # Tab 1 — Overview
    # ============================================================
    with tab1:

        st.subheader("📈 Accuracy Comparison")
        accuracy_chart(metrics)
        st.divider()

        st.subheader("⚖️ Balanced Accuracy")
        balanced_accuracy_chart(metrics)
        st.divider()

        st.subheader("⚡ Training & Prediction Time")
        left, right = st.columns(2)
        with left:
            training_time_chart(metrics)
        with right:
            prediction_time_chart(metrics)
        st.divider()

        st.subheader("🛡️ Matthews Correlation Coefficient")
        mcc_chart(metrics)
        st.divider()

        st.subheader("🏅 Model Leaderboard")
        show_leaderboard(ranking)
        st.divider()

        st.subheader("🧠 AI Insights")
        show_insights(ranking)

    # ============================================================
    # Tab 2 — Confusion Matrix
    # ============================================================
    with tab2:

        st.subheader("🔢 Confusion Matrix")
        st.markdown(
            "Select a model to view its confusion matrix. "
            "Colors represent row-normalized prediction rates — "
            "the diagonal shows correct classifications."
        )

        model_sel = st.selectbox(
            "Select Model",
            options=MODELS,
            format_func=lambda m: MODEL_DISPLAY.get(m, m),
            key="cm_model_select",
        )

        confusion_matrix_chart(model_sel)

        # Quick legend
        st.markdown(
            """
            <div style="display:flex; gap:20px; margin-top:8px;">
                <span style="color:#22C55E; font-size:13px;">■ High prediction rate</span>
                <span style="color:#0077CC; font-size:13px;">■ Moderate</span>
                <span style="color:#0A1525; font-size:13px; border:1px solid #1E293B; padding:0 4px;">■ Low / zero</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # ============================================================
    # Tab 3 — Classification Report + Per-Class Accuracy
    # ============================================================
    with tab3:

        model_sel3 = st.selectbox(
            "Select Model",
            options=MODELS,
            format_func=lambda m: MODEL_DISPLAY.get(m, m),
            key="cls_model_select",
        )

        st.subheader("📋 Classification Report")
        st.markdown("Precision, Recall, and F1-Score per attack class.")
        classification_report_chart(model_sel3)

        st.divider()

        st.subheader("🎯 Per-Class Accuracy")
        st.markdown(
            "Per-class accuracy from the confusion matrix diagonal. "
            "🟢 ≥ 95%  |  🟡 80–95%  |  🔴 < 80%"
        )
        per_class_accuracy_chart(model_sel3)

    # ============================================================
    # Tab 4 — ROC & PR Curves
    # ============================================================
    with tab4:

        model_sel4 = st.selectbox(
            "Select Model",
            options=MODELS,
            format_func=lambda m: MODEL_DISPLAY.get(m, m),
            key="roc_model_select",
        )

        # Class filter
        all_classes = list(range(12))
        class_options = {v: k for k, v in CLASS_NAMES.items()}

        sel_labels = st.multiselect(
            "Filter Classes (leave empty to show all)",
            options=list(CLASS_NAMES.values()),
            default=[],
            key="roc_class_filter",
        )
        sel_idx = [class_options[lbl] for lbl in sel_labels] if sel_labels else None

        col_roc, col_pr = st.columns(2)

        with col_roc:
            st.subheader("📉 ROC Curves")
            roc_curve_chart(model_sel4, selected_classes=sel_idx)

        with col_pr:
            st.subheader("📊 Precision-Recall Curves")
            pr_curve_chart(model_sel4, selected_classes=sel_idx)

        st.divider()

        st.subheader("📐 AUC Score Summary — All Models")
        st.markdown("Area Under ROC Curve per class for each model.")
        auc_summary_table()

    # ============================================================
    # Tab 5 — Model Comparison
    # ============================================================
    with tab5:

        st.subheader("🕸️ Radar Chart — Multi-Metric Comparison")
        model_radar_chart(metrics)

        st.divider()

        st.subheader("📊 Full Benchmark Table")

        display_df = metrics.copy()
        display_df["model"] = display_df["model"].map(
            lambda m: MODEL_DISPLAY.get(m, m)
        )

        cols_show = [
            "model", "accuracy", "balanced_accuracy", "mcc",
            "macro_precision", "macro_recall", "macro_f1",
            "training_time", "prediction_time",
        ]
        cols_show = [c for c in cols_show if c in display_df.columns]

        st.dataframe(
            display_df[cols_show].sort_values("accuracy", ascending=False),
            use_container_width=True,
            hide_index=True,
        )