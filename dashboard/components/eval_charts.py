"""
============================================================
Evaluation Charts — Model Performance Analytics
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Provides interactive Plotly charts for:
  • Confusion Matrix Heatmap
  • Classification Report (grouped bar)
  • Per-Class Accuracy
  • ROC Curve (pre-computed)
  • Precision-Recall Curve (pre-computed)
  • Model Comparison Radar
  • Full Comparison Table
============================================================
"""

import json
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import streamlit as st


# ============================================================
# Paths
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]
METRICS_DIR  = PROJECT_ROOT / "reports" / "metrics"

# ============================================================
# Design tokens (match main theme)
# ============================================================

BG        = "#050C18"
CARD      = "#0F1D32"
PRIMARY   = "#00BFFF"
ACCENT    = "#00E5FF"
SECONDARY = "#38BDF8"
PURPLE    = "#818CF8"
GREEN     = "#22C55E"
AMBER     = "#F59E0B"
RED       = "#EF4444"
TEAL      = "#2DD4BF"
TEXT      = "#F1F5F9"
SUBTEXT   = "#94A3B8"
GRID      = "#1E293B"

PALETTE = [PRIMARY, ACCENT, PURPLE, GREEN, AMBER, RED, TEAL, SECONDARY,
           "#F472B6", "#A78BFA", "#34D399", "#FCD34D"]

# ============================================================
# Class names
# ============================================================

CLASS_NAMES = {
    0: "BENIGN",
    1: "Bot",
    2: "DDoS",
    3: "DoS GoldenEye",
    4: "DoS Hulk",
    5: "DoS Slowhttptest",
    6: "DoS Slowloris",
    7: "FTP-Patator",
    8: "Heartbleed",
    9: "Infiltration",
    10: "PortScan",
    11: "Web Attack",
}

SHORT_NAMES = {k: v.replace(" ", "\n") for k, v in CLASS_NAMES.items()}

# ============================================================
# Helper: common layout
# ============================================================

def _layout(fig, title: str, height: int = 480):
    fig.update_layout(
        title=dict(text=title, font=dict(color=TEXT, size=20)),
        paper_bgcolor=BG,
        plot_bgcolor=BG,
        font=dict(color=TEXT, size=13),
        height=height,
        margin=dict(l=20, r=20, t=56, b=20),
        hoverlabel=dict(bgcolor=CARD, font_size=13, font_color="white"),
        xaxis=dict(showgrid=False, zeroline=False),
        yaxis=dict(gridcolor=GRID, zeroline=False),
        legend=dict(
            bgcolor="rgba(15,29,50,0.8)",
            bordercolor=GRID,
            borderwidth=1,
        ),
    )
    return fig


# ============================================================
# 1. Confusion Matrix Heatmap
# ============================================================

def confusion_matrix_chart(model_name: str):
    """Interactive heatmap of the pre-computed confusion matrix."""

    csv_path = METRICS_DIR / f"{model_name}_confusion_matrix.csv"
    if not csv_path.exists():
        st.warning(f"Confusion matrix not found for {model_name}")
        return

    # The CSV has a header row of class indices (0..11) — skip it
    raw = pd.read_csv(csv_path, header=None)
    if raw.iloc[0].apply(lambda v: str(v).strip().isdigit()).all():
        raw = raw.iloc[1:]  # skip class-index header row
    cm = raw.values.astype(float)
    n  = cm.shape[0]

    labels = [CLASS_NAMES.get(i, str(i)) for i in range(n)]

    # Normalize each row to % so colors are readable despite class imbalance
    cm_norm = cm / (cm.sum(axis=1, keepdims=True) + 1e-9)

    # Build hover text showing both count and %
    hover = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append(
                f"<b>True:</b> {labels[i]}<br>"
                f"<b>Pred:</b> {labels[j]}<br>"
                f"<b>Count:</b> {int(cm[i,j]):,}<br>"
                f"<b>Row %:</b> {cm_norm[i,j]*100:.1f}%"
            )
        hover.append(row)

    fig = go.Figure(go.Heatmap(
        z=cm_norm,
        x=labels,
        y=labels,
        colorscale=[
            [0.0, "#0A1525"],
            [0.3, "#003B70"],
            [0.7, "#0077CC"],
            [1.0, "#00E5FF"],
        ],
        showscale=True,
        hovertemplate="%{customdata}<extra></extra>",
        customdata=hover,
        colorbar=dict(
            tickformat=".0%",
            tickfont=dict(color=SUBTEXT, size=11),
            outlinecolor=GRID,
            outlinewidth=1,
        ),
    ))

    # Annotate cells with count
    annotations = []
    for i in range(n):
        for j in range(n):
            count = int(cm[i, j])
            color = "white" if cm_norm[i, j] < 0.5 else BG
            if count > 0:
                annotations.append(dict(
                    x=labels[j], y=labels[i],
                    text=f"{count:,}" if count < 100_000 else f"{count//1000}K",
                    font=dict(color=color, size=9),
                    showarrow=False,
                ))

    fig.update_layout(annotations=annotations)

    _layout(fig, f"Confusion Matrix — {model_name}", height=560)
    fig.update_xaxes(tickangle=35, tickfont=dict(size=11))
    fig.update_yaxes(tickfont=dict(size=11))

    st.plotly_chart(fig, use_container_width=True)


# ============================================================
# 2. Classification Report Chart
# ============================================================

def classification_report_chart(model_name: str):
    """Grouped bar chart: Precision, Recall, F1 per class."""

    txt_path = METRICS_DIR / f"{model_name}_classification_report.txt"
    if not txt_path.exists():
        st.warning(f"Classification report not found for {model_name}")
        return

    rows = []
    with open(txt_path, "r") as f:
        for line in f:
            parts = line.strip().split()
            # Class rows: first token is numeric
            if parts and parts[0].isdigit():
                cls = int(parts[0])
                rows.append({
                    "class":     CLASS_NAMES.get(cls, str(cls)),
                    "precision": float(parts[1]),
                    "recall":    float(parts[2]),
                    "f1_score":  float(parts[3]),
                })

    if not rows:
        st.warning("Could not parse classification report.")
        return

    df = pd.DataFrame(rows)

    fig = go.Figure()
    metric_colors = {"precision": PRIMARY, "recall": GREEN, "f1_score": PURPLE}
    metric_labels = {"precision": "Precision", "recall": "Recall", "f1_score": "F1-Score"}

    for metric, color in metric_colors.items():
        fig.add_trace(go.Bar(
            name=metric_labels[metric],
            x=df["class"],
            y=df[metric],
            marker_color=color,
            marker_opacity=0.85,
            text=df[metric].round(3),
            textposition="outside",
            textfont=dict(size=9),
            hovertemplate="<b>%{x}</b><br>" + metric_labels[metric] + ": %{y:.4f}<extra></extra>",
        ))

    fig.update_layout(barmode="group")
    _layout(fig, f"Classification Report — {model_name}", height=500)
    fig.update_xaxes(tickangle=30, tickfont=dict(size=11))
    fig.update_yaxes(range=[0, 1.12])

    st.plotly_chart(fig, use_container_width=True)


# ============================================================
# 3. Per-Class Accuracy
# ============================================================

def per_class_accuracy_chart(model_name: str):
    """Bar chart of per-class accuracy from confusion matrix diagonal."""

    csv_path = METRICS_DIR / f"{model_name}_confusion_matrix.csv"
    if not csv_path.exists():
        st.warning(f"Confusion matrix not found for {model_name}")
        return

    # Skip class-index header row if present
    raw = pd.read_csv(csv_path, header=None)
    if raw.iloc[0].apply(lambda v: str(v).strip().isdigit()).all():
        raw = raw.iloc[1:]
    cm = raw.values.astype(float)
    n  = cm.shape[0]
    totals = cm.sum(axis=1)
    diag   = np.diag(cm)
    acc    = np.where(totals > 0, diag / totals, 0.0)

    labels = [CLASS_NAMES.get(i, str(i)) for i in range(n)]

    # Color bars: green if acc>=0.95, amber if 0.80-0.95, red if <0.80
    colors = []
    for a in acc:
        if a >= 0.95:
            colors.append(GREEN)
        elif a >= 0.80:
            colors.append(AMBER)
        else:
            colors.append(RED)

    fig = go.Figure(go.Bar(
        x=labels,
        y=acc,
        marker_color=colors,
        text=[f"{v:.1%}" for v in acc],
        textposition="outside",
        textfont=dict(size=11, color=TEXT),
        hovertemplate="<b>%{x}</b><br>Accuracy: %{y:.4f}<extra></extra>",
    ))

    # Add 95% reference line
    fig.add_hline(
        y=0.95,
        line_dash="dot",
        line_color=SUBTEXT,
        annotation_text="95% threshold",
        annotation_position="right",
        annotation_font=dict(color=SUBTEXT, size=11),
    )

    _layout(fig, f"Per-Class Accuracy — {model_name}", height=460)
    fig.update_xaxes(tickangle=30, tickfont=dict(size=11))
    fig.update_yaxes(range=[0, 1.12], tickformat=".0%")

    st.plotly_chart(fig, use_container_width=True)


# ============================================================
# 4. ROC Curve
# ============================================================

def roc_curve_chart(model_name: str, selected_classes: list = None):
    """
    Multi-class ROC curves from pre-computed CSV.
    selected_classes: list of int class indices to show (default: all)
    """

    csv_path = METRICS_DIR / f"{model_name}_roc_curves.csv"
    if not csv_path.exists():
        st.warning(
            f"ROC curve data not found. Run `scripts/precompute_roc_pr.py` first."
        )
        return

    df = pd.read_csv(csv_path)

    fig = go.Figure()

    # Random baseline
    fig.add_trace(go.Scatter(
        x=[0, 1], y=[0, 1],
        mode="lines",
        line=dict(color=SUBTEXT, dash="dash", width=1),
        name="Random (AUC=0.50)",
        showlegend=True,
    ))

    for _, row in df.iterrows():
        cls = int(row["class"])
        if selected_classes and cls not in selected_classes:
            continue
        fpr = json.loads(row["fpr"])
        tpr = json.loads(row["tpr"])
        roc_auc = float(row["auc"])
        name = CLASS_NAMES.get(cls, str(cls))

        fig.add_trace(go.Scatter(
            x=fpr, y=tpr,
            mode="lines",
            name=f"{name} (AUC={roc_auc:.4f})",
            line=dict(color=PALETTE[cls % len(PALETTE)], width=2),
            hovertemplate=f"<b>{name}</b><br>FPR: %{{x:.3f}}<br>TPR: %{{y:.3f}}<extra></extra>",
        ))

    _layout(fig, f"ROC Curves — {model_name}", height=520)
    fig.update_xaxes(title="False Positive Rate", range=[-0.02, 1.02])
    fig.update_yaxes(title="True Positive Rate",  range=[-0.02, 1.05])

    st.plotly_chart(fig, use_container_width=True)


# ============================================================
# 5. Precision-Recall Curve
# ============================================================

def pr_curve_chart(model_name: str, selected_classes: list = None):
    """
    Multi-class PR curves from pre-computed CSV.
    """

    csv_path = METRICS_DIR / f"{model_name}_pr_curves.csv"
    if not csv_path.exists():
        st.warning(
            f"PR curve data not found. Run `scripts/precompute_roc_pr.py` first."
        )
        return

    df = pd.read_csv(csv_path)

    fig = go.Figure()

    for _, row in df.iterrows():
        cls = int(row["class"])
        if selected_classes and cls not in selected_classes:
            continue
        prec = json.loads(row["precision"])
        rec  = json.loads(row["recall"])
        ap   = float(row["ap"])
        name = CLASS_NAMES.get(cls, str(cls))

        fig.add_trace(go.Scatter(
            x=rec, y=prec,
            mode="lines",
            name=f"{name} (AP={ap:.4f})",
            line=dict(color=PALETTE[cls % len(PALETTE)], width=2),
            fill="tozeroy",
            fillcolor=f"rgba({int(PALETTE[cls % len(PALETTE)][1:3], 16)},"
                       f"{int(PALETTE[cls % len(PALETTE)][3:5], 16)},"
                       f"{int(PALETTE[cls % len(PALETTE)][5:7], 16)},0.04)",
            hovertemplate=f"<b>{name}</b><br>Recall: %{{x:.3f}}<br>Precision: %{{y:.3f}}<extra></extra>",
        ))

    _layout(fig, f"Precision-Recall Curves — {model_name}", height=520)
    fig.update_xaxes(title="Recall",    range=[-0.02, 1.02])
    fig.update_yaxes(title="Precision", range=[-0.02, 1.05])

    st.plotly_chart(fig, use_container_width=True)


# ============================================================
# 6. Model Comparison Radar
# ============================================================

def model_radar_chart(metrics_df: pd.DataFrame):
    """Spider/radar chart comparing all models on 5 key metrics."""

    MODEL_NAMES = {
        "DecisionTree": "Decision Tree",
        "RandomForest": "Random Forest",
        "StackingMeta": "Stacking",
        "XGBoost":      "XGBoost",
        "CatBoost":     "CatBoost",
    }

    metrics_map = {
        "accuracy":          "Accuracy",
        "balanced_accuracy": "Balanced Acc.",
        "mcc":               "MCC",
        "macro_f1":          "Macro F1",
        "macro_precision":   "Macro Precision",
    }

    # Filter to available columns
    available = [c for c in metrics_map if c in metrics_df.columns]
    labels    = [metrics_map[c] for c in available]

    fig = go.Figure()

    for idx, (_, row) in enumerate(metrics_df.iterrows()):
        name = MODEL_NAMES.get(row["model"], row["model"])
        vals = [float(row[c]) for c in available]
        # Close the polygon
        fig.add_trace(go.Scatterpolar(
            r=vals + [vals[0]],
            theta=labels + [labels[0]],
            fill="toself",
            name=name,
            line=dict(color=PALETTE[idx % len(PALETTE)], width=2),
            fillcolor=f"rgba({int(PALETTE[idx % len(PALETTE)][1:3], 16)},"
                       f"{int(PALETTE[idx % len(PALETTE)][3:5], 16)},"
                       f"{int(PALETTE[idx % len(PALETTE)][5:7], 16)},0.08)",
            hovertemplate="<b>" + name + "</b><br>%{theta}: %{r:.4f}<extra></extra>",
        ))

    fig.update_layout(
        polar=dict(
            bgcolor=CARD,
            radialaxis=dict(
                visible=True,
                range=[0, 1],
                tickformat=".2f",
                tickfont=dict(color=SUBTEXT, size=10),
                gridcolor=GRID,
                linecolor=GRID,
            ),
            angularaxis=dict(
                tickfont=dict(color=TEXT, size=12),
                linecolor=GRID,
            ),
        ),
        title=dict(text="Model Comparison — Radar Chart", font=dict(color=TEXT, size=20)),
        paper_bgcolor=BG,
        font=dict(color=TEXT),
        height=520,
        legend=dict(bgcolor="rgba(15,29,50,0.8)", bordercolor=GRID, borderwidth=1),
    )

    st.plotly_chart(fig, use_container_width=True)


# ============================================================
# 7. AUC Summary Table from pre-computed ROC files
# ============================================================

def auc_summary_table():
    """Display a styled per-class AUC table for all models."""

    model_names = ["XGBoost", "CatBoost", "RandomForest", "DecisionTree", "StackingMeta"]
    display_names = {
        "XGBoost": "XGBoost", "CatBoost": "CatBoost",
        "RandomForest": "Random Forest", "DecisionTree": "Decision Tree",
        "StackingMeta": "Stacking",
    }

    N_CLASSES = 12
    data = {"Class": [CLASS_NAMES[i] for i in range(N_CLASSES)]}

    for mname in model_names:
        csv_path = METRICS_DIR / f"{mname}_roc_curves.csv"
        if csv_path.exists():
            df = pd.read_csv(csv_path)
            auc_map = dict(zip(df["class"].astype(int), df["auc"]))
            data[display_names[mname]] = [
                round(auc_map.get(i, float("nan")), 4) for i in range(N_CLASSES)
            ]
        else:
            data[display_names[mname]] = [None] * N_CLASSES

    summary_df = pd.DataFrame(data)

    st.dataframe(
        summary_df,
        use_container_width=True,
        hide_index=True,
    )


