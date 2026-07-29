"""
Base Model
-------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Abstract base class for all machine learning models.
"""

from abc import ABC, abstractmethod
from time import time
from typing import Any

import joblib

from src.utils.common import save_model
from src.utils.logger import logger


class BaseModel(ABC):
    """
    Abstract base class for all machine learning models.
    """

    def __init__(self, model_name: str, model_path):
        self.model_name = model_name
        self.model_path = model_path
        self.model = None
        self.is_trained = False

    # =====================================================
    # Build Model
    # =====================================================

    @abstractmethod
    def build_model(self):
        """
        Create and initialize the machine learning model.
        """
        raise NotImplementedError

    # =====================================================
    # Train
    # =====================================================

    def train(self, X_train, y_train) -> float:
        """
        Train the machine learning model.

        Parameters
        ----------
        X_train : DataFrame
            Training features.

        y_train : Series
            Training labels.

        Returns
        -------
        float
            Training time in seconds.
        """

        if self.model is None:
            raise ValueError(
                f"{self.model_name} has not been initialized. "
                "Call build_model() first."
            )

        logger.info(f"Training {self.model_name}...")

        start = time()

        try:
            self.model.fit(X_train, y_train)

            self.is_trained = True

        except Exception:
            logger.exception(
                f"Training failed for {self.model_name}"
            )
            raise

        training_time = round(time() - start, 3)

        logger.info(
            f"{self.model_name} training completed "
            f"in {training_time} seconds."
        )

        return training_time

    # =====================================================
    # Predict
    # =====================================================

    def predict(self, X):
        """
        Predict class labels.
        """

        if not self.is_trained:
            raise ValueError(
                f"{self.model_name} has not been trained."
            )

        return self.model.predict(X)

    # =====================================================
    # Predict Probability
    # =====================================================

    def predict_proba(self, X):
        """
        Predict class probabilities.
        """

        if not self.is_trained:
            raise ValueError(
                f"{self.model_name} has not been trained."
            )

        if hasattr(self.model, "predict_proba"):
            return self.model.predict_proba(X)

        raise NotImplementedError(
            f"{self.model_name} does not support predict_proba()."
        )

    # =====================================================
    # Feature Importance
    # =====================================================

    def get_feature_importance(self):
        """
        Return feature importance if available.
        """

        if hasattr(self.model, "feature_importances_"):
            return self.model.feature_importances_

        logger.warning(
            f"{self.model_name} does not provide feature importance."
        )

        return None

    # =====================================================
    # Save Model
    # =====================================================

    def save(self):
        """
        Save trained model to disk.
        """

        if not self.is_trained:
            raise ValueError(
                f"{self.model_name} has not been trained."
            )

        try:
            save_model(
                self.model,
                self.model_path
            )

            logger.info(
                f"{self.model_name} saved successfully."
            )

        except Exception:
            logger.exception(
                f"Failed to save {self.model_name}"
            )
            raise

    # =====================================================
    # Load Model
    # =====================================================

    def load(self):
        """
        Load model from disk.
        """

        try:
            self.model = joblib.load(
                self.model_path
            )

            self.is_trained = True

            logger.info(
                f"{self.model_name} loaded successfully."
            )

            return self.model

        except Exception:
            logger.exception(
                f"Failed to load {self.model_name}"
            )
            raise

    # =====================================================
    # Representation
    # =====================================================

    def __repr__(self):
        return f"{self.__class__.__name__}(model='{self.model_name}')"