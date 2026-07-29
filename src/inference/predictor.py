"""
Prediction Engine
-------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Generic prediction engine supporting both XGBoost
and the custom Stacking Ensemble.
"""

import pandas as pd

from src.models.traditional.xgboost_model import XGBoostModel
from src.inference.stacking_predictor import StackingPredictor
from src.intelligence.attack_intelligence import ThreatIntelligence

from src.utils.logger import logger


class Predictor:
    """
    Generic prediction engine.
    """

    def __init__(self, model_type="xgboost"):

        logger.info("=" * 80)
        logger.info("Initializing Prediction Engine")
        logger.info("=" * 80)

        self.model_type = model_type.lower()

        # =====================================================
        # XGBoost
        # =====================================================

        if self.model_type == "xgboost":

            self.model = XGBoostModel()

            self.model.load()

            self.intelligence = ThreatIntelligence()

        # =====================================================
        # Stacking
        # =====================================================

        elif self.model_type == "stacking":

            self.model = StackingPredictor()

        # =====================================================
        # Invalid Model
        # =====================================================

        else:

            raise ValueError(
                "Supported models: xgboost | stacking"
            )

        logger.info(
            f"Prediction Engine Ready ({self.model_type})"
        )

    # =====================================================
    # Predict
    # =====================================================

    def predict(self, X):
        """
        Predict attack class.
        """

        # -----------------------------------------------------
        # Stacking Predictor
        # -----------------------------------------------------

        if self.model_type == "stacking":

            return self.model.predict(X)

        # -----------------------------------------------------
        # XGBoost Predictor
        # -----------------------------------------------------

        prediction = self.model.predict(X)[0]

        probability = None

        if hasattr(self.model.model, "predict_proba"):

            probability = max(

                self.model.predict_proba(X)[0]

            )

        info = self.intelligence.get(prediction)

        result = {

            "prediction": int(prediction),

            "attack_name": info["attack_name"],

            "severity": info["severity"],

            "risk_score": info["risk_score"],

            "description": info["description"],

            "symptoms": info["symptoms"],

            "recommendations": info["recommendations"],

            "confidence": float(
                round(
                    probability * 100,
                    2
                )
            ) if probability is not None else None

        }

        return result

    # =====================================================
    # Predict DataFrame
    # =====================================================

    def predict_dataframe(
        self,
        dataframe: pd.DataFrame
    ):
        """
        Predict every row of a dataframe.
        """

        results = []

        for _, row in dataframe.iterrows():

            sample = row.to_frame().T

            results.append(

                self.predict(sample)

            )

        return results

    # =====================================================
    # Model Information
    # =====================================================

    def get_model_name(self):
        """
        Return current prediction model.
        """

        return self.model_type.upper()