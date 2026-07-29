"""
============================================================
About
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)
============================================================
"""

import streamlit as st


def show_about():
    """
    About Page
    """

    st.title("ℹ️ About")

    st.markdown(
        """
## AI Security Intelligence Platform (ASIP)

Version: **2.0**

Developed by **Aditi Purohit**

### Technologies

- Python
- Streamlit
- Scikit-Learn
- XGBoost
- CatBoost
- Plotly
- SHAP
        """
    )