"""
============================================================
Professional Leaderboard
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)
============================================================
"""

import streamlit as st
import pandas as pd


def show_leaderboard(df: pd.DataFrame):
    """
    Display ranked models in leaderboard format.
    """

    table = df.copy()

    table = table.sort_values(
        by="balanced_accuracy",
        ascending=False
    ).reset_index(drop=True)

    medals = ["🥇", "🥈", "🥉"]

    for index, row in table.iterrows():

        if index < 3:
            rank = medals[index]
        else:
            rank = f"#{index + 1}"

        with st.container(border=True):

            col1, col2 = st.columns([1, 6])

            with col1:

                st.markdown(
                    f"# {rank}"
                )

            with col2:

                st.subheader(row["model"])

                c1, c2, c3 = st.columns(3)

                c1.metric(
                    "Accuracy",
                    f"{row['accuracy'] * 100:.2f}%"
                )

                c2.metric(
                    "Balanced Accuracy",
                    f"{row['balanced_accuracy'] * 100:.2f}%"
                )

                c3.metric(
                    "MCC",
                    f"{row['mcc']:.4f}"
                )

                st.caption(
                    f"Training Time : {row['training_time']:.2f} sec | "
                    f"Prediction Time : {row['prediction_time']:.4f} sec"
                )