"""
============================================================
Empty State
============================================================
"""

import streamlit as st


def show_empty_state(message="No data available."):

    st.markdown(
        f"""
        <div style="
        padding:40px;
        text-align:center;
        border:1px dashed #334155;
        border-radius:15px;
        color:#94A3B8;">
        📭<br><br>
        {message}
        </div>
        """,
        unsafe_allow_html=True
    )