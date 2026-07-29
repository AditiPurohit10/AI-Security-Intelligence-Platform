"""
Correlation Analysis
"""

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from src.utils.config import (
    FEATURE_DATASET,
    FIGURES_PATH,
    RANDOM_STATE
)

FIGURES_PATH.mkdir(parents=True, exist_ok=True)


def load_sample(sample_size=100000):

    print("Loading Dataset...")

    df = pd.read_csv(FEATURE_DATASET)

    if len(df) > sample_size:
        df = df.sample(
            n=sample_size,
            random_state=RANDOM_STATE
        )

    print(f"Sample Shape : {df.shape}")

    return df


def plot_correlation(df):

    print("Calculating Correlation Matrix...")

    corr = df.corr(numeric_only=True)

    plt.figure(figsize=(20,16))

    sns.heatmap(
        corr,
        cmap="coolwarm",
        center=0,
        square=False,
        cbar=True
    )

    plt.title("Feature Correlation Heatmap")

    plt.tight_layout()

    plt.savefig(
        FIGURES_PATH / "correlation_heatmap.png",
        dpi=300
    )

    plt.close()

    print("✓ Correlation Heatmap Saved")


def main():

    df = load_sample()

    plot_correlation(df)


if __name__ == "__main__":
    main()