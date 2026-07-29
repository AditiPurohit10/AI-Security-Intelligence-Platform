"""
Data Loader Module
-------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Centralized dataset loading for all machine learning models.
"""

from typing import Tuple

import pandas as pd

from src.utils.common import load_csv

from src.utils.config import (
    TRAIN_DATA,
    BALANCED_TRAIN_DATA,
    VALIDATION_DATA,
    TEST_DATA,
    USE_BALANCED_DATA,
    TARGET_COLUMN
)

from src.utils.logger import logger


class DataLoader:
    """
    Centralized dataset loader.
    """

    # =====================================================
    # Dataset Loaders
    # =====================================================

    @staticmethod
    def load_train() -> pd.DataFrame:
        """
        Load training dataset.
        """

        logger.info("Loading Training Dataset")

        dataset_path = (
            BALANCED_TRAIN_DATA
            if USE_BALANCED_DATA
            else TRAIN_DATA
        )

        logger.info(f"Training Dataset : {dataset_path.name}")

        return load_csv(dataset_path)

    @staticmethod
    def load_validation() -> pd.DataFrame:
        """
        Load validation dataset.
        """

        logger.info("Loading Validation Dataset")

        return load_csv(VALIDATION_DATA)

    @staticmethod
    def load_test() -> pd.DataFrame:
        """
        Load test dataset.
        """

        logger.info("Loading Test Dataset")

        return load_csv(TEST_DATA)

    @staticmethod
    def load_all():
        """
        Load train, validation and test datasets.
        """

        logger.info("=" * 80)
        logger.info("Loading All Datasets")
        logger.info("=" * 80)

        return (

            DataLoader.load_train(),

            DataLoader.load_validation(),

            DataLoader.load_test()

        )

    # =====================================================
    # Split Features and Target
    # =====================================================

    @staticmethod
    def _split_features_target(
        dataset: pd.DataFrame
    ) -> Tuple[pd.DataFrame, pd.Series]:
        """
        Split dataset into features and target.
        """

        X = dataset.drop(columns=[TARGET_COLUMN])

        y = dataset[TARGET_COLUMN]

        return X, y

    # =====================================================
    # Training Data
    # =====================================================

    @staticmethod
    def get_train_data():
        """
        Return training features and labels.
        """

        try:

            train = DataLoader.load_train()

            return DataLoader._split_features_target(train)

        except Exception:

            logger.exception(
                "Failed to load training dataset."
            )

            raise

    # =====================================================
    # Validation Data
    # =====================================================

    @staticmethod
    def get_validation_data():
        """
        Return validation features and labels.
        """

        try:

            validation = DataLoader.load_validation()

            return DataLoader._split_features_target(
                validation
            )

        except Exception:

            logger.exception(
                "Failed to load validation dataset."
            )

            raise

    # =====================================================
    # Test Data
    # =====================================================

    @staticmethod
    def get_test_data():
        """
        Return test features and labels.
        """

        try:

            test = DataLoader.load_test()

            return DataLoader._split_features_target(
                test
            )

        except Exception:

            logger.exception(
                "Failed to load test dataset."
            )

            raise

    # =====================================================
    # Generic Loader
    # =====================================================

    @staticmethod
    def get_data(split: str):
        """
        Generic dataset loader.

        Parameters
        ----------
        split : str

            train | validation | test

        Returns
        -------
        (X, y)
        """

        split = split.lower()

        if split == "train":
            return DataLoader.get_train_data()

        elif split == "validation":
            return DataLoader.get_validation_data()

        elif split == "test":
            return DataLoader.get_test_data()

        raise ValueError(
            "split must be one of "
            "['train', 'validation', 'test']"
        )