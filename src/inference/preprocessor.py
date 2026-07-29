"""
============================================================
Inference Preprocessor
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Preprocess uploaded raw CICIDS2017 data so that it matches
the features used during training.
============================================================
"""

from pathlib import Path

import numpy as np
import pandas as pd


class InferencePreprocessor:
    """
    Prepare uploaded dataframe for inference.
    """

    def __init__(self):

        selected_path = (
            Path(__file__).resolve().parents[2]
            / "data"
            / "processed"
            / "selected_features.csv"
        )

        selected = pd.read_csv(selected_path)

        # Clean column names
        selected.columns = selected.columns.str.strip()

        # Feature list used during training
        self.features = [
            col
            for col in selected.columns
            if col != "Label"
        ]

    # =====================================================
    # Transform
    # =====================================================

    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Transform uploaded dataframe into the format
        expected by the trained models.
        """

        df = df.copy()

        # -------------------------------------------------
        # Clean column names
        # -------------------------------------------------

        df.columns = df.columns.str.strip()

        # -------------------------------------------------
        # Remove Label column if present
        # -------------------------------------------------

        if "Label" in df.columns:
            df.drop(columns=["Label"], inplace=True)

        # -------------------------------------------------
        # Replace infinity values
        # -------------------------------------------------

        df.replace([np.inf, -np.inf], np.nan, inplace=True)

        # -------------------------------------------------
        # Fill missing values
        # -------------------------------------------------

        df.fillna(0, inplace=True)

        # -------------------------------------------------
        # Check required features
        # -------------------------------------------------

        missing = [
            feature
            for feature in self.features
            if feature not in df.columns
        ]

        if missing:
            raise ValueError(
                f"Missing required features:\n{missing}"
            )

        # -------------------------------------------------
        # Keep only features used during training
        # -------------------------------------------------

        df = df.loc[:, self.features]

        # -------------------------------------------------
        # Debug Information
        # -------------------------------------------------

        print("=" * 80)
        print("Inference Data Shape :", df.shape)
        print("Number of Features   :", len(df.columns))
        print("=" * 80)

        return df