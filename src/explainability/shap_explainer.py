"""
============================================================
SHAP Explainer
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Provides explainability for model predictions.
============================================================
"""

import pandas as pd
import shap

from src.inference.preprocessor import InferencePreprocessor
from src.models.traditional.random_forest import RandomForestModel
from src.utils.logger import logger


class SHAPExplainer:
    """
    Explain model predictions using SHAP.
    """

    def __init__(self):

        logger.info("=" * 80)
        logger.info("Initializing SHAP Explainer")
        logger.info("=" * 80)

        # Load trained Random Forest
        self.model = RandomForestModel()
        self.model.load()

        # Load inference preprocessor
        self.preprocessor = InferencePreprocessor()

        # Create SHAP Explainer
        self.explainer = shap.TreeExplainer(
            self.model.model
        )

        logger.info("SHAP Explainer Ready.")

    # =====================================================
    # Explain Prediction
    # =====================================================

    def explain(self, X: pd.DataFrame):
        """
        Generate SHAP values.
        """

        logger.info("Generating SHAP values...")

        # Preprocess exactly like inference
        X = self.preprocessor.transform(X)

        shap_values = self.explainer(X)

        logger.info("SHAP explanation completed.")

        return shap_values

    # =====================================================
    # Feature Importance
    # =====================================================

    def feature_importance(self, X: pd.DataFrame):
        """
        Calculate global SHAP feature importance
        for multiclass classification.
        """

        logger.info(
            "Calculating SHAP feature importance..."
        )

        print("=" * 80)
        print("SHAP INPUT")
        print("=" * 80)

        print(X.dtypes)

        print("=" * 80)

        object_columns = X.select_dtypes(
            include=["object"]
        ).columns.tolist()

        print("OBJECT COLUMNS:")
        print(object_columns)

        if object_columns:
            for col in object_columns:
                print(f"\nColumn: {col}")
                print(X[col].unique()[:10])

        print("=" * 80)

        # Preprocess input
        X = self.preprocessor.transform(X)

        # Generate SHAP values
        shap_values = self.explainer(X)

        # SHAP shape:
        # (samples, features, classes)

        importance = (
            abs(shap_values.values)
            .mean(axis=2)      # Average over classes
            .mean(axis=0)      # Average over samples
        )

        result = pd.DataFrame(
            {
                "Feature": X.columns,
                "Importance": importance,
            }
        )

        result = result.sort_values(
            by="Importance",
            ascending=False
        )

        result.reset_index(
            drop=True,
            inplace=True
        )

        return result

    # =====================================================
    # Top Features
    # =====================================================

    def top_features(
        self,
        X: pd.DataFrame,
        top_n: int = 10
    ):
        """
        Return Top N important features.
        """

        importance = self.feature_importance(X)

        return importance.head(top_n)