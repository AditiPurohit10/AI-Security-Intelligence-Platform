"""
============================================================
Stacking Prediction Engine
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Performs inference using the trained stacking ensemble.

Author:
Aditi Purohit
============================================================
"""

import numpy as np

from src.models.traditional.random_forest import RandomForestModel
from src.models.traditional.xgboost_model import XGBoostModel
from src.models.traditional.catboost_model import CatBoostModel
from src.models.ensemble.stacking_meta import StackingMetaModel

from src.inference.preprocessor import InferencePreprocessor
from src.intelligence.attack_intelligence import ThreatIntelligence

from src.utils.logger import logger


class StackingPredictor:
    """
    Prediction engine for the production stacking ensemble.
    """

    def __init__(self):

        logger.info("=" * 80)
        logger.info("Initializing Stacking Predictor")
        logger.info("=" * 80)

        # =====================================================
        # Load Base Models
        # =====================================================

        self.random_forest = RandomForestModel()
        self.random_forest.load()

        self.xgboost = XGBoostModel()
        self.xgboost.load()

        self.catboost = CatBoostModel()
        self.catboost.load()

        # =====================================================
        # Load Meta Learner
        # =====================================================

        self.meta_model = StackingMetaModel()
        self.meta_model.load()

        # =====================================================
        # Utilities
        # =====================================================

        self.preprocessor = InferencePreprocessor()

        self.intelligence = ThreatIntelligence()

        logger.info("Stacking Predictor Ready.")

    # =====================================================
    # Generate Meta Features
    # =====================================================

    def generate_meta_features(self, X):
        """
        Generate probability-based meta features.
        """

        logger.info("Generating Meta Features...")

        rf_prob = self.random_forest.predict_proba(X)

        xgb_prob = self.xgboost.predict_proba(X)

        cat_prob = self.catboost.predict_proba(X)

        meta_features = np.concatenate(

            (

                rf_prob,

                xgb_prob,

                cat_prob

            ),

            axis=1

        )

        return meta_features

    # =====================================================
    # Predict Entire DataFrame
    # =====================================================

    def predict_dataframe(self, X):
        """
        Predict every record in a dataframe.
        Returns predictions and confidence.
        """

        logger.info("Predicting dataframe...")

        X = self.preprocessor.transform(X)

        meta_features = self.generate_meta_features(X)

        predictions = self.meta_model.predict(
            meta_features
        )

        probabilities = self.meta_model.predict_proba(
            meta_features
        )

        confidence = (
            probabilities.max(axis=1) * 100
        ).round(2)

        return predictions, confidence

    # =====================================================
    # Prediction Probabilities
    # =====================================================

    def predict_proba(self, X):
        """
        Return prediction probabilities.
        """

        logger.info("Generating prediction probabilities...")

        X = self.preprocessor.transform(X)

        meta_features = self.generate_meta_features(X)

        return self.meta_model.predict_proba(
            meta_features
        )
        # =====================================================
    # Predict Single Sample
    # =====================================================

    def predict(self, X):
        """
        Predict a single sample and return
        detailed threat intelligence.
        """

        predictions, confidence = self.predict_dataframe(X)

        prediction = predictions[0]
        probability = confidence[0]

        info = self.intelligence.get(str(prediction))

        return {

            "prediction": int(prediction),

            "attack_name": info["attack_name"],

            "severity": info["severity"],

            "risk_score": info["risk_score"],

            "description": info["description"],

            "symptoms": info["symptoms"],

            "recommendations": info["recommendations"],

            "confidence": float(probability)

        }

    # =====================================================
    # Predict With Intelligence
    # =====================================================

    def predict_with_intelligence(self, X):
        """
        Predict an entire dataframe and attach
        threat intelligence to every prediction.
        """

        predictions, confidence = self.predict_dataframe(X)

        results = []

        for prediction, conf in zip(
            predictions,
            confidence
        ):

            info = self.intelligence.get(str(prediction))

            results.append(

                {

                    "prediction": int(prediction),

                    "attack_name": info["attack_name"],

                    "severity": info["severity"],

                    "risk_score": info["risk_score"],

                    "description": info["description"],

                    "symptoms": info["symptoms"],

                    "recommendations": info["recommendations"],

                    "confidence": float(conf)

                }

            )

        return results

    # =====================================================
    # Health Check
    # =====================================================

    def is_ready(self):
        """
        Check whether all models and utilities
        are loaded successfully.
        """

        return all(

            [

                self.random_forest is not None,

                self.xgboost is not None,

                self.catboost is not None,

                self.meta_model is not None,

                self.preprocessor is not None,

                self.intelligence is not None

            ]

        )