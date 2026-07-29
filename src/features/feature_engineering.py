"""
Feature Engineering Module
----------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Tasks:
1. Load cleaned dataset
2. Validate dataset
3. Encode target labels
4. Separate Features & Target
5. Display dataset statistics
6. Save feature engineered dataset
7. Save Label Encoder

Author : Aditi Purohit
"""

import logging
from pathlib import Path

import joblib
import pandas as pd
from sklearn.preprocessing import LabelEncoder

from src.utils.config import (
    CLEAN_DATASET,
    FEATURE_DATASET,
    LABEL_ENCODER
)

# ==========================================================
# Logging
# ==========================================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)


# ==========================================================
# Load Dataset
# ==========================================================

def load_dataset(filepath: Path) -> pd.DataFrame:
    """
    Load cleaned dataset.
    """

    logger.info(f"Loading dataset : {filepath}")

    df = pd.read_csv(filepath)

    logger.info(f"Dataset Shape : {df.shape}")

    return df


# ==========================================================
# Validate Dataset
# ==========================================================

def validate_dataset(df: pd.DataFrame):

    logger.info("Checking dataset...")

    if "Label" not in df.columns:
        raise ValueError("Target column 'Label' not found.")

    logger.info("Target column found.")

    logger.info(f"Missing Values : {df.isnull().sum().sum()}")

    logger.info(f"Duplicate Rows : {df.duplicated().sum()}")

    logger.info(f"Number of Features : {df.shape[1]-1}")


# ==========================================================
# Encode Labels
# ==========================================================

def encode_labels(df: pd.DataFrame):

    logger.info("Encoding Labels...")

    encoder = LabelEncoder()

    df["Label"] = encoder.fit_transform(df["Label"])

    LABEL_ENCODER.parent.mkdir(parents=True, exist_ok=True)

    joblib.dump(encoder, LABEL_ENCODER)

    logger.info("Label Encoder Saved Successfully.")

    logger.info("Attack Mapping:")

    mapping = dict(zip(
        encoder.classes_,
        encoder.transform(encoder.classes_)
    ))

    for attack, value in mapping.items():
        logger.info(f"{attack:<25} --> {value}")

    return df


# ==========================================================
# Dataset Summary
# ==========================================================

def dataset_summary(df):

    logger.info("=" * 60)

    logger.info("Dataset Summary")

    logger.info("=" * 60)

    logger.info(f"Rows : {df.shape[0]}")

    logger.info(f"Columns : {df.shape[1]}")

    logger.info(f"Memory Usage : {round(df.memory_usage(deep=True).sum()/1024**2,2)} MB")

    logger.info("=" * 60)


# ==========================================================
# Save Dataset
# ==========================================================

def save_dataset(df, filepath):

    filepath.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(filepath, index=False)

    logger.info(f"Saved Dataset : {filepath}")


# ==========================================================
# Main
# ==========================================================

def main():

    logger.info("=" * 70)
    logger.info("FEATURE ENGINEERING STARTED")
    logger.info("=" * 70)

    df = load_dataset(CLEAN_DATASET)

    validate_dataset(df)

    dataset_summary(df)

    df = encode_labels(df)

    save_dataset(df, FEATURE_DATASET)

    logger.info("=" * 70)
    logger.info("FEATURE ENGINEERING COMPLETED")
    logger.info("=" * 70)


if __name__ == "__main__":
    main()
    