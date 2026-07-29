"""
============================================================
Validation Utilities
============================================================
"""

import pandas as pd


REQUIRED_FEATURES = [
    "Destination Port",
    "Flow Duration"
]


def validate_dataframe(df: pd.DataFrame):
    """
    Validate uploaded dataframe.
    """

    missing = []

    for feature in REQUIRED_FEATURES:

        if feature not in df.columns:

            missing.append(feature)

    return missing


def is_empty(df):

    return df.empty