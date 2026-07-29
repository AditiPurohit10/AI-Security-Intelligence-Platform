"""
============================================================
Professional Benchmark Table
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)
============================================================
"""

import pandas as pd
import streamlit as st


MODEL_NAMES = {

    "StackingMeta": "Stacking Ensemble",

    "RandomForest": "Random Forest",

    "DecisionTree": "Decision Tree"

}


def show_benchmark_table(df: pd.DataFrame):

    table = df.copy()

    table["model"] = table["model"].replace(MODEL_NAMES)

    table = table.sort_values(

        by="balanced_accuracy",

        ascending=False

    ).reset_index(drop=True)

    medals = [

        "🥇",

        "🥈",

        "🥉"

    ]

    ranks = []

    for i in range(len(table)):

        if i < 3:

            ranks.append(medals[i])

        else:

            ranks.append(str(i + 1))

    table.insert(

        0,

        "Rank",

        ranks

    )

    table["accuracy"] *= 100

    table["balanced_accuracy"] *= 100

    table["accuracy"] = table["accuracy"].round(2)

    table["balanced_accuracy"] = table["balanced_accuracy"].round(2)

    table["training_time"] = table["training_time"].round(2)

    table["prediction_time"] = table["prediction_time"].round(3)

    table["mcc"] = table["mcc"].round(4)

    table = table.rename(

        columns={

            "model": "Model",

            "accuracy": "Accuracy (%)",

            "balanced_accuracy": "Balanced Accuracy (%)",

            "training_time": "Training Time (s)",

            "prediction_time": "Prediction Time (s)",

            "mcc": "MCC"

        }

    )

    st.dataframe(

        table[
            [

                "Rank",

                "Model",

                "Accuracy (%)",

                "Balanced Accuracy (%)",

                "MCC",

                "Training Time (s)",

                "Prediction Time (s)"

            ]
        ],

        hide_index=True,

        use_container_width=True

    )