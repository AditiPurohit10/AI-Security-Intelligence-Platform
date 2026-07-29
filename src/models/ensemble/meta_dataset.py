"""
Meta Dataset Generator
-------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Generates probability-based meta-features for the
stacking ensemble using pre-trained base models.
"""

import numpy as np

from src.core.data_loader import DataLoader
from src.utils.logger import logger


class MetaDatasetGenerator:
    """
    Generate meta-features from trained base models.
    """

    def __init__(self, rf_model, xgb_model, cat_model):
        """
        Parameters
        ----------
        rf_model : RandomForestModel
            Loaded Random Forest model.

        xgb_model : XGBoostModel
            Loaded XGBoost model.

        cat_model : CatBoostModel
            Loaded CatBoost model.
        """

        self.rf = rf_model
        self.xgb = xgb_model
        self.cat = cat_model

        logger.info("=" * 80)
        logger.info("Meta Dataset Generator Initialized")
        logger.info("=" * 80)

    # =====================================================
    # Generate Meta Features
    # =====================================================

    def generate(self, X):
        """
        Generate probability-based meta features.

        Parameters
        ----------
        X : DataFrame

        Returns
        -------
        numpy.ndarray
        """

        logger.info("=" * 80)
        logger.info("Generating Meta Features")
        logger.info("=" * 80)

        # -------------------------------------------------
        # Random Forest
        # -------------------------------------------------

        logger.info("Generating Random Forest probabilities...")

        rf_prob = self.rf.predict_proba(X)

        logger.info(f"Random Forest Shape : {rf_prob.shape}")

        # -------------------------------------------------
        # XGBoost
        # -------------------------------------------------

        logger.info("Generating XGBoost probabilities...")

        xgb_prob = self.xgb.predict_proba(X)

        logger.info(f"XGBoost Shape : {xgb_prob.shape}")

        # -------------------------------------------------
        # CatBoost
        # -------------------------------------------------

        logger.info("Generating CatBoost probabilities...")

        cat_prob = self.cat.predict_proba(X)

        logger.info(f"CatBoost Shape : {cat_prob.shape}")

        # -------------------------------------------------
        # Concatenate
        # -------------------------------------------------

        meta_features = np.concatenate(

            (

                rf_prob,

                xgb_prob,

                cat_prob

            ),

            axis=1

        )

        logger.info("-" * 80)
        logger.info(f"Meta Feature Shape : {meta_features.shape}")
        logger.info("-" * 80)

        return meta_features

    # =====================================================
    # Validation Dataset
    # =====================================================

    def validation_dataset(self):
        """
        Generate validation meta dataset.
        """

        logger.info("=" * 80)
        logger.info("Generating Validation Meta Dataset")
        logger.info("=" * 80)

        X_validation, y_validation = DataLoader.get_validation_data()

        meta_X = self.generate(X_validation)

        logger.info(
            f"Validation Meta Dataset Shape : {meta_X.shape}"
        )

        return meta_X, y_validation

    # =====================================================
    # Test Dataset
    # =====================================================

    def testing_dataset(self):
        """
        Generate test meta dataset.
        """

        logger.info("=" * 80)
        logger.info("Generating Test Meta Dataset")
        logger.info("=" * 80)

        X_test, y_test = DataLoader.get_test_data()

        meta_X = self.generate(X_test)

        logger.info(
            f"Test Meta Dataset Shape : {meta_X.shape}"
        )

        return meta_X, y_test

    # =====================================================
    # Summary
    # =====================================================

    def summary(self):
        """
        Display base models used by the generator.
        """

        logger.info("=" * 80)
        logger.info("Base Models")
        logger.info("=" * 80)

        logger.info(f"Random Forest : {self.rf.model_name}")
        logger.info(f"XGBoost       : {self.xgb.model_name}")
        logger.info(f"CatBoost      : {self.cat.model_name}")

        logger.info("=" * 80)