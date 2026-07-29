"""
============================================================
Dashboard Helper Functions
============================================================
"""

import pandas as pd

from .formatting import format_model_name


def preprocess_metrics(df: pd.DataFrame) -> pd.DataFrame:
    """
    Prepare benchmark dataframe for dashboard.
    """

    data = df.copy()

    data["model"] = data["model"].apply(
        format_model_name
    )

    return data


def get_top_model(df: pd.DataFrame, metric: str, maximize=True):
    """
    Return best model for any metric.
    """

    if maximize:

        row = df.loc[df[metric].idxmax()]

    else:

        row = df.loc[df[metric].idxmin()]

    return row


def get_model_count(df):

    return len(df)