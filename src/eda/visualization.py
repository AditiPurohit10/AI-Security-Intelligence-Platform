"""
Visualization Module
"""

import matplotlib.pyplot as plt
import pandas as pd

from src.utils.config import (
    FEATURE_DATASET,
    FIGURES_PATH
)

FIGURES_PATH.mkdir(parents=True, exist_ok=True)


def load_dataset():
    return pd.read_csv(FEATURE_DATASET)


def plot_class_distribution(df):

    plt.figure(figsize=(12,6))

    df["Label"].value_counts().sort_index().plot(
        kind="bar"
    )

    plt.title("Attack Class Distribution")

    plt.xlabel("Encoded Label")

    plt.ylabel("Count")

    plt.tight_layout()

    plt.savefig(FIGURES_PATH / "class_distribution.png")

    plt.close()

    print("✓ Class Distribution Saved")


def main():

    df = load_dataset()

    plot_class_distribution(df)


if __name__ == "__main__":
    main()