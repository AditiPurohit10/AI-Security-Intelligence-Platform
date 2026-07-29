"""
============================================================
CSV Upload Component
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)
============================================================
"""

import streamlit as st
import pandas as pd


def upload_csv():
    """
    Render CSV upload component.

    Returns
    -------
    pd.DataFrame | None
        Uploaded dataframe or None.
    """

    st.subheader("📂 Upload Network Traffic")

    uploaded_file = st.file_uploader(
        "Upload a processed CSV file",
        type=["csv"],
        help="Upload a CSV generated after feature engineering."
    )

    if uploaded_file is None:
        st.info("Please upload a CSV file to begin intrusion detection.")
        return None

    try:

        df = pd.read_csv(uploaded_file)

        st.success("✅ Dataset uploaded successfully.")

        st.write("### Dataset Preview")

        st.dataframe(
            df.head(),
            use_container_width=True
        )

        c1, c2, c3 = st.columns(3)

        c1.metric("Rows", f"{len(df):,}")
        c2.metric("Columns", len(df.columns))
        c3.metric("Memory", f"{df.memory_usage().sum()/1024:.1f} KB")

        return df

    except Exception as e:

        st.error(f"Failed to read CSV: {e}")

        return None