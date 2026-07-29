"""
============================================================
Upload Service
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Handles dataset validation and preprocessing before
prediction.
============================================================
"""

import pandas as pd
import streamlit as st


class UploadService:
    """
    Upload Service
    """

    def __init__(self):
        pass

    # ======================================================
    # Validate Dataset
    # ======================================================

    def validate(self, df: pd.DataFrame):
        """
        Validate uploaded dataset.

        Returns
        -------
        bool
        """

        if df is None:

            st.error("No dataset uploaded.")

            return False

        if df.empty:

            st.error("Uploaded dataset is empty.")

            return False

        st.success("Dataset validation completed.")

        return True

    # ======================================================
    # Dataset Information
    # ======================================================

    def dataset_info(self, df: pd.DataFrame):
        """
        Display dataset information.
        """

        st.subheader("📑 Dataset Information")

        c1, c2, c3 = st.columns(3)

        with c1:
            st.metric(
                "Rows",
                f"{len(df):,}"
            )

        with c2:
            st.metric(
                "Columns",
                len(df.columns)
            )

        with c3:
            missing = int(df.isnull().sum().sum())

            st.metric(
                "Missing Values",
                missing
            )

    # ======================================================
    # Preview Dataset
    # ======================================================

    def preview(self, df: pd.DataFrame):
        """
        Show uploaded dataset preview.
        """

        st.subheader("👀 Dataset Preview")

        st.dataframe(
            df.head(10),
            use_container_width=True,
            hide_index=True
        )

    # ======================================================
    # Feature Validation
    # ======================================================

    def validate_features(
        self,
        df: pd.DataFrame,
        required_features: list
    ):
        """
        Ensure uploaded dataset contains
        every required feature.
        """

        missing = [
            col
            for col in required_features
            if col not in df.columns
        ]

        if missing:

            st.error(
                f"Missing {len(missing)} required feature(s)."
            )

            st.write(missing)

            return False

        st.success("All required features found.")

        return True