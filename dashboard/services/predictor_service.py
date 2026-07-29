"""
============================================================
Prediction Service
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Provides prediction services to the dashboard.
============================================================
"""

import pandas as pd

from services.backend import get_predictor


class PredictorService:
    """
    Wrapper around the trained Stacking Predictor.
    """

    def __init__(self):
        """
        Initialize predictor.
        """
        self.predictor = get_predictor()

    # ======================================================
    # Batch Prediction
    # ======================================================

    def predict_dataframe(
        self,
        df: pd.DataFrame,
    ):
        """
        Predict dataframe and return predictions
        along with confidence scores.
        """

        predictions, confidence = (
            self.predictor.predict_dataframe(df)
        )

        return predictions, confidence

    # ======================================================
    # Single Prediction
    # ======================================================

    def predict_single(
        self,
        sample: pd.DataFrame,
    ):
        """
        Predict a single sample.
        """

        return self.predictor.predict(sample)

    # ======================================================
    # Prediction Probabilities
    # ======================================================

    def predict_proba(
        self,
        df: pd.DataFrame,
    ):
        """
        Return prediction probabilities.
        """

        return self.predictor.predict_proba(df)