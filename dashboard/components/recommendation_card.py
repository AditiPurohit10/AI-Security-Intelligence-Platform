"""
============================================================
Recommendation Card
============================================================
"""

import streamlit as st


def recommendation_card(recommendations):

    st.markdown("### 🛠 Recommended Actions")

    for rec in recommendations:

        st.success(rec)