import pandas as pd
import numpy as np

from src.utils.config import CLEAN_DATASET


def load_dataset():
    """
    Load the cleaned dataset.
    """
    print("Loading cleaned dataset...")

    df = pd.read_csv(CLEAN_DATASET)

    print(f"Dataset Shape: {df.shape}")

    return df


def validate_dataset(df):
    """
    Perform basic validation checks.
    """

    print("\n========== DATA VALIDATION ==========\n")

    print(f"Rows: {df.shape[0]:,}")
    print(f"Columns: {df.shape[1]}")

    print("\nMissing Values:")
    print(df.isnull().sum().sum())

    print("\nInfinite Values:")
    print(
        np.isinf(
            df.select_dtypes(include=[np.number])
        ).sum().sum()
    )

    print("\nUnique Attack Classes:")
    print(df["Label"].nunique())

    print("\nAttack Distribution:")
    print(df["Label"].value_counts())


if __name__ == "__main__":

    df = load_dataset()

    validate_dataset(df)