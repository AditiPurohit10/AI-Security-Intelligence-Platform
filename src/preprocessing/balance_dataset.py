"""
Dataset Balancing Module
-------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Balances only the training dataset using a custom
SMOTE sampling strategy.

Author:
Aditi Purohit
"""

from collections import Counter

from imblearn.over_sampling import SMOTE

from src.utils.common import load_csv, save_csv
from src.utils.logger import logger
from src.utils.config import (
    TRAIN_DATA,
    BALANCED_TRAIN_DATA,
    TARGET_COLUMN,
    RANDOM_STATE
)

TARGET_MINORITY_SIZE = 50000


class DatasetBalancer:

    @staticmethod
    def build_sampling_strategy(y):
        """
        Create custom SMOTE sampling strategy.
        """

        counts = Counter(y)

        logger.info("=" * 80)
        logger.info("Original Class Distribution")
        logger.info("=" * 80)

        sampling_strategy = {}

        for label in sorted(counts):

            count = counts[label]

            logger.info(f"Class {label:<3}: {count}")

            if count < TARGET_MINORITY_SIZE:

                sampling_strategy[label] = TARGET_MINORITY_SIZE

        logger.info("-" * 80)
        logger.info("SMOTE Sampling Strategy")

        for label, target in sampling_strategy.items():

            logger.info(f"Class {label:<3} -> {target}")

        return sampling_strategy

    @staticmethod
    def balance():

        logger.info("=" * 80)
        logger.info("Loading Training Dataset")
        logger.info("=" * 80)

        train = load_csv(TRAIN_DATA)

        X = train.drop(columns=[TARGET_COLUMN])

        y = train[TARGET_COLUMN]

        strategy = DatasetBalancer.build_sampling_strategy(y)

        logger.info("=" * 80)
        logger.info("Applying SMOTE")
        logger.info("=" * 80)

        smote = SMOTE(

            sampling_strategy=strategy,

            random_state=RANDOM_STATE,

            k_neighbors=5

        )

        X_resampled, y_resampled = smote.fit_resample(X, y)

        balanced = X_resampled.copy()

        balanced[TARGET_COLUMN] = y_resampled

        logger.info("=" * 80)
        logger.info("Balanced Class Distribution")
        logger.info("=" * 80)

        balanced_counts = Counter(y_resampled)

        for label in sorted(balanced_counts):

            logger.info(
                f"Class {label:<3}: {balanced_counts[label]}"
            )

        save_csv(
            balanced,
            BALANCED_TRAIN_DATA
        )

        logger.info("=" * 80)
        logger.info("Balanced Dataset Saved Successfully")
        logger.info("=" * 80)

        logger.info(
            f"Balanced Shape : {balanced.shape}"
        )


def main():

    DatasetBalancer.balance()


if __name__ == "__main__":

    main()