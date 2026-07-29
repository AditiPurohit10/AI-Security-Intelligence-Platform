"""
============================================================
SHAP Service
------------------------------------------------------------
Provides SHAP Explainability to the Dashboard.
============================================================
"""

import pandas as pd

from src.explainability.shap_explainer import SHAPExplainer


class SHAPService:

    def __init__(self):
        self.explainer = SHAPExplainer()

    def explain(
        self,
        df: pd.DataFrame,
        top_n: int = 10
    ):
        """
        Generate SHAP explanation using only
        numeric model features.
        """

        df = df.copy()

        # Remove columns that are not model inputs
        for col in ["Label", "Attack", "Prediction", "Confidence (%)"]:
            if col in df.columns:
                df.drop(columns=col, inplace=True)

        # Debug: Check remaining data types
        print(df.dtypes)

        return self.explainer.top_features(
            df,
            top_n
        )