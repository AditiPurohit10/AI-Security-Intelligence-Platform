"""
============================================================
Dashboard Chart Engine
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Reusable Plotly chart library for the SOC Dashboard.
============================================================
"""

import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


# ==========================================================
# Dashboard Colors
# ==========================================================

BACKGROUND = "#070B14"
CARD = "#101827"

PRIMARY = "#00BFFF"
ACCENT = "#00E5FF"
SECONDARY = "#38BDF8"

TEXT = "#FFFFFF"
SUBTEXT = "#94A3B8"

GRID = "#1E293B"


# ==========================================================
# Display Names
# ==========================================================

MODEL_NAMES = {

    "DecisionTree": "Decision Tree",

    "RandomForest": "Random Forest",

    "StackingMeta": "Stacking Ensemble",

    "XGBoost": "XGBoost",

    "CatBoost": "CatBoost"

}


# ==========================================================
# Format Model Names
# ==========================================================

def format_models(df):

    df = df.copy()

    df["model"] = df["model"].replace(MODEL_NAMES)

    return df


# ==========================================================
# Common Layout
# ==========================================================

def apply_layout(fig, title):

    fig.update_layout(

        title=dict(

            text=title,

            font=dict(

                color=TEXT,

                size=22

            )

        ),

        paper_bgcolor=BACKGROUND,

        plot_bgcolor=BACKGROUND,

        font=dict(

            color=TEXT,

            size=14

        ),

        height=450,

        margin=dict(

            l=20,

            r=20,

            t=60,

            b=20

        ),

        xaxis=dict(

            title="",

            showgrid=False,

            zeroline=False

        ),

        yaxis=dict(

            gridcolor=GRID,

            zeroline=False

        ),

        hoverlabel=dict(

            bgcolor="#111827",

            font_size=14,

            font_color="white"

        ),

        coloraxis_showscale=False

    )

    return fig


# ==========================================================
# Generic Bar Chart
# ==========================================================

def create_bar_chart(

    df,

    metric,

    title,

    higher_is_better=True

):

    df = format_models(df)

    chart = df.copy()

    if higher_is_better:

        best = chart[metric].idxmax()

    else:

        best = chart[metric].idxmin()

    colors = []

    for i in chart.index:

        if i == best:

            colors.append(ACCENT)

        else:

            colors.append(PRIMARY)

    fig = go.Figure()

    fig.add_trace(

        go.Bar(

            x=chart["model"],

            y=chart[metric],

            marker_color=colors,

            text=chart[metric].round(4),

            textposition="outside",

            hovertemplate=

            "<b>%{x}</b><br>" +

            metric.replace("_", " ").title() +

            ": %{y}<extra></extra>"

        )

    )

    fig = apply_layout(fig, title)

    st.plotly_chart(

        fig,

        use_container_width=True

    )


# ==========================================================
# Accuracy
# ==========================================================

def accuracy_chart(df):

    create_bar_chart(

        df,

        "accuracy",

        "Accuracy Comparison"

    )


# ==========================================================
# Balanced Accuracy
# ==========================================================

def balanced_accuracy_chart(df):

    create_bar_chart(

        df,

        "balanced_accuracy",

        "Balanced Accuracy Comparison"

    )


# ==========================================================
# MCC
# ==========================================================

def mcc_chart(df):

    create_bar_chart(

        df,

        "mcc",

        "Matthews Correlation Coefficient"

    )


# ==========================================================
# Training Time
# ==========================================================

def training_time_chart(df):

    create_bar_chart(

        df,

        "training_time",

        "Training Time",

        higher_is_better=False

    )


# ==========================================================
# Prediction Time
# ==========================================================

def prediction_time_chart(df):

    create_bar_chart(

        df,

        "prediction_time",

        "Prediction Time",

        higher_is_better=False

    )