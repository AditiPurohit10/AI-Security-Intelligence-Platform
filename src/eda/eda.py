"""
Exploratory Data Analysis (EDA)
AI Security Intelligence Platform
"""

import logging
import pandas as pd

from src.utils.config import FEATURE_DATASET

# ======================================================
# Logging
# ======================================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)

# ======================================================
# Load Dataset
# ======================================================

def load_dataset():

    logger.info("Loading feature dataset...")

    df = pd.read_csv(FEATURE_DATASET)

    logger.info(f"Dataset Shape : {df.shape}")

    return df


# ======================================================
# Dataset Information
# ======================================================

def dataset_info(df):

    logger.info("=" * 60)
    logger.info("DATASET INFORMATION")
    logger.info("=" * 60)

    print(df.info())

    logger.info(f"Rows : {df.shape[0]}")
    logger.info(f"Columns : {df.shape[1]}")

    logger.info(f"Memory Usage : {round(df.memory_usage(deep=True).sum()/1024**2,2)} MB")


# ======================================================
# Missing Values
# ======================================================

def missing_values(df):

    logger.info("=" * 60)
    logger.info("MISSING VALUES")
    logger.info("=" * 60)

    missing = df.isnull().sum()

    missing = missing[missing > 0]

    if missing.empty:
        logger.info("No Missing Values Found")

    else:
        print(missing)


# ======================================================
# Duplicate Values
# ======================================================

def duplicate_values(df):

    logger.info("=" * 60)
    logger.info("DUPLICATE VALUES")
    logger.info("=" * 60)

    duplicates = df.duplicated().sum()

    logger.info(f"Duplicate Rows : {duplicates}")


# ======================================================
# Target Distribution
# ======================================================

def class_distribution(df):

    logger.info("=" * 60)
    logger.info("CLASS DISTRIBUTION")
    logger.info("=" * 60)

    print(df["Label"].value_counts())


# ======================================================
# Descriptive Statistics
# ======================================================

def statistics(df):

    logger.info("=" * 60)
    logger.info("DESCRIPTIVE STATISTICS")
    logger.info("=" * 60)

    print(df.describe())


# ======================================================
# Main
# ======================================================

def main():

    logger.info("=" * 70)
    logger.info("EDA STARTED")
    logger.info("=" * 70)

    df = load_dataset()

    dataset_info(df)

    missing_values(df)

    duplicate_values(df)

    class_distribution(df)

    statistics(df)

    logger.info("=" * 70)
    logger.info("EDA COMPLETED")
    logger.info("=" * 70)


if __name__ == "__main__":
    main()