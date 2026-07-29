"""
Feature Selection Module
"""

import pandas as pd

from sklearn.feature_selection import VarianceThreshold

from src.utils.config import (
    FEATURE_DATASET
)

THRESHOLD = 0.95


def load_dataset():

    print("Loading Dataset...")

    df = pd.read_csv(FEATURE_DATASET)

    print(df.shape)

    return df


def remove_constant_features(df):

    print("\nRemoving Constant Features...")

    X = df.drop("Label", axis=1)

    selector = VarianceThreshold()

    selector.fit(X)

    selected_columns = X.columns[selector.get_support()]

    X = X[selected_columns]

    print(f"Remaining Features : {X.shape[1]}")

    X["Label"] = df["Label"]

    return X


def remove_correlated_features(df):

    print("\nRemoving Highly Correlated Features...")

    corr_matrix = df.drop("Label", axis=1).corr().abs()

    upper = corr_matrix.where(
        ~corr_matrix.isna()
    )

    upper = upper.where(
        ~(
            upper.index.to_numpy()[:, None]
            <= upper.columns.to_numpy()
        )
    )

    to_drop = [
        column
        for column in upper.columns
        if any(upper[column] > THRESHOLD)
    ]

    print(f"Highly Correlated Features : {len(to_drop)}")

    df = df.drop(columns=to_drop)

    print(f"Remaining Features : {df.shape[1]-1}")

    return df


def save_dataset(df):

    output_path = FEATURE_DATASET.parent / "selected_features.csv"

    df.to_csv(output_path, index=False)

    print("\nSelected Dataset Saved")

    print(output_path)


def main():

    df = load_dataset()

    df = remove_constant_features(df)

    df = remove_correlated_features(df)

    save_dataset(df)


if __name__ == "__main__":
    main()