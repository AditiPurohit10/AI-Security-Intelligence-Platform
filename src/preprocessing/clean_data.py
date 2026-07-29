"""
Inference Preprocessor
-------------------------------------------------------
Preprocess uploaded raw CICIDS2017 files before inference.
"""

from pathlib import Path

import numpy as np
import pandas as pd


class InferencePreprocessor:

    def __init__(self):

        selected_path = (
            Path(__file__).resolve().parents[2]
            / "data"
            / "processed"
            / "selected_features.csv"
        )

        selected = pd.read_csv(selected_path)

        selected.columns = selected.columns.str.strip()

        self.features = [
            c for c in selected.columns
            if c != "Label"
        ]

    def transform(self, df: pd.DataFrame):

        # -----------------------------
        # Copy
        # -----------------------------

        df = df.copy()

        # -----------------------------
        # Clean column names
        # -----------------------------

        df.columns = df.columns.str.strip()

        # -----------------------------
        # Replace infinity
        # -----------------------------

        df.replace([np.inf, -np.inf], np.nan, inplace=True)

        # -----------------------------
        # Drop missing rows
        # -----------------------------

        df.dropna(inplace=True)

        # -----------------------------
        # Remove duplicate rows
        # -----------------------------

        df.drop_duplicates(inplace=True)

        # -----------------------------
        # Remove Label column if uploaded
        # -----------------------------

        if "Label" in df.columns:

            df = df.drop(columns=["Label"])

        # -----------------------------
        # Check missing features
        # -----------------------------

        missing = [
            f for f in self.features
            if f not in df.columns
        ]

        if missing:

            raise ValueError(
                f"Missing required features:\n{missing}"
            )

        # -----------------------------
        # Keep only training features
        # -----------------------------

        df = df[self.features]

        return df