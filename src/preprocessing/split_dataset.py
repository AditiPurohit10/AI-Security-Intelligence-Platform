"""
Dataset Splitting Module
-------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Removes rare classes, encodes class labels,
and performs stratified train, validation and test split.

Author:
Aditi Purohit
"""

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

from src.utils.common import (
    load_csv,
    save_csv
)

from src.utils.logger import logger

from src.utils.config import (
    SELECTED_FEATURES,
    TRAIN_DATA,
    VALIDATION_DATA,
    TEST_DATA,
    TARGET_COLUMN,
    RANDOM_STATE,
    TEST_SIZE,
    VALIDATION_SIZE,
    MIN_CLASS_SIZE
)


class DatasetSplitter:

    # =====================================================
    # Remove Rare Classes
    # =====================================================

    @staticmethod
    def remove_rare_classes(df):
        """
        Remove classes having fewer than MIN_CLASS_SIZE samples.
        """

        logger.info("=" * 80)
        logger.info("Removing Rare Classes")
        logger.info("=" * 80)

        counts = df[TARGET_COLUMN].value_counts()

        logger.info("Original Class Distribution")

        for label, count in counts.sort_index().items():
            logger.info(f"Class {label:<3}: {count}")

        valid_classes = counts[
            counts >= MIN_CLASS_SIZE
        ].index

        filtered_df = df[
            df[TARGET_COLUMN].isin(valid_classes)
        ].copy()

        logger.info("-" * 80)

        logger.info(
            f"Removed {len(counts) - len(valid_classes)} rare classes"
        )

        logger.info(
            f"Remaining Classes : {len(valid_classes)}"
        )

        logger.info(
            f"Dataset Shape : {filtered_df.shape}"
        )

        return filtered_df

    # =====================================================
    # Encode Labels
    # =====================================================

    @staticmethod
    def encode_labels(df):
        """
        Encode labels into consecutive integers.
        """

        logger.info("=" * 80)
        logger.info("Encoding Labels")
        logger.info("=" * 80)

        encoder = LabelEncoder()

        df = df.copy()

        original_classes = sorted(
            df[TARGET_COLUMN].unique()
        )

        df[TARGET_COLUMN] = encoder.fit_transform(
            df[TARGET_COLUMN]
        )

        logger.info("Label Mapping")

        for original, encoded in zip(
                original_classes,
                encoder.transform(original_classes)
        ):
            logger.info(
                f"{original} ---> {encoded}"
            )

        logger.info(
            f"Total Classes : {len(original_classes)}"
        )

        logger.info(
            f"Encoded Labels : {sorted(df[TARGET_COLUMN].unique())}"
        )

        return df

    # =====================================================
    # Train / Validation / Test Split
    # =====================================================

    @staticmethod
    def split(df):
        """
        Perform Train / Validation / Test Split.
        """

        logger.info("=" * 80)
        logger.info("Creating Train / Validation / Test Split")
        logger.info("=" * 80)

        X = df.drop(columns=[TARGET_COLUMN])

        y = df[TARGET_COLUMN]

        # -------------------------
        # Train + Temp
        # -------------------------

        X_train, X_temp, y_train, y_temp = train_test_split(

            X,

            y,

            test_size=TEST_SIZE + VALIDATION_SIZE,

            stratify=y,

            random_state=RANDOM_STATE

        )

        # -------------------------
        # Validation + Test
        # -------------------------

        validation_ratio = VALIDATION_SIZE / (
            TEST_SIZE + VALIDATION_SIZE
        )

        X_validation, X_test, y_validation, y_test = train_test_split(

            X_temp,

            y_temp,

            test_size=1 - validation_ratio,

            stratify=y_temp,

            random_state=RANDOM_STATE

        )

        train = X_train.copy()
        train[TARGET_COLUMN] = y_train.values

        validation = X_validation.copy()
        validation[TARGET_COLUMN] = y_validation.values

        test = X_test.copy()
        test[TARGET_COLUMN] = y_test.values

        save_csv(train, TRAIN_DATA)
        save_csv(validation, VALIDATION_DATA)
        save_csv(test, TEST_DATA)

        logger.info("=" * 80)
        logger.info("Dataset Split Completed")
        logger.info("=" * 80)

        logger.info(f"Train Shape      : {train.shape}")
        logger.info(f"Validation Shape : {validation.shape}")
        logger.info(f"Test Shape       : {test.shape}")

        return train, validation, test


def main():

    logger.info("=" * 80)
    logger.info("DATASET SPLITTING STARTED")
    logger.info("=" * 80)

    dataset = load_csv(SELECTED_FEATURES)

    dataset = DatasetSplitter.remove_rare_classes(
        dataset
    )

    dataset = DatasetSplitter.encode_labels(
        dataset
    )

    DatasetSplitter.split(dataset)

    logger.info("=" * 80)
    logger.info("DATASET SPLITTING COMPLETED")
    logger.info("=" * 80)


if __name__ == "__main__":

    main()