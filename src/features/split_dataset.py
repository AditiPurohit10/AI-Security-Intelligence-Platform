"""
Dataset Splitting Module
--------------------------------------------
Project : AI Security Intelligence Platform

Splits the selected dataset into:
1. Train
2. Validation
3. Test
"""

from sklearn.model_selection import train_test_split

from src.utils.common import load_csv, save_csv
from src.utils.logger import logger
from src.utils.config import (
    SELECTED_FEATURES,
    TRAIN_DATA,
    VALIDATION_DATA,
    TEST_DATA
)
from src.utils.constants import (
    TARGET_COLUMN,
    RANDOM_STATE,
    TEST_SIZE,
    VALIDATION_SIZE
)


def split_dataset():

    logger.info("=" * 60)
    logger.info("Loading Selected Features Dataset")
    logger.info("=" * 60)

    df = load_csv(SELECTED_FEATURES)

    logger.info(f"Dataset Shape : {df.shape}")

    X = df.drop(columns=[TARGET_COLUMN])
    y = df[TARGET_COLUMN]

    # Train + Temp
    X_train, X_temp, y_train, y_temp = train_test_split(
        X,
        y,
        test_size=(TEST_SIZE + VALIDATION_SIZE),
        random_state=RANDOM_STATE,
        stratify=y
    )

    # Validation + Test
    validation_ratio = VALIDATION_SIZE / (VALIDATION_SIZE + TEST_SIZE)

    X_validation, X_test, y_validation, y_test = train_test_split(
        X_temp,
        y_temp,
        test_size=(1 - validation_ratio),
        random_state=RANDOM_STATE,
        stratify=y_temp
    )

    train = X_train.copy()
    train[TARGET_COLUMN] = y_train

    validation = X_validation.copy()
    validation[TARGET_COLUMN] = y_validation

    test = X_test.copy()
    test[TARGET_COLUMN] = y_test

    save_csv(train, TRAIN_DATA)
    save_csv(validation, VALIDATION_DATA)
    save_csv(test, TEST_DATA)

    logger.info("=" * 60)
    logger.info("Dataset Split Completed")
    logger.info("=" * 60)

    logger.info(f"Train Shape      : {train.shape}")
    logger.info(f"Validation Shape : {validation.shape}")
    logger.info(f"Test Shape       : {test.shape}")


if __name__ == "__main__":
    split_dataset()