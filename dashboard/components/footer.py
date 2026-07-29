"""
============================================================
Dashboard Footer
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)
============================================================
"""

import streamlit as st


def show_footer():

    st.markdown("---")

    st.markdown(
        """
<div style="text-align:center;
            color:#94A3B8;
            font-size:14px;">

AI Security Intelligence Platform (ASIP)<br>

Version 2.0.0<br>

Developed by Aditi Purohit

</div>
""",
        unsafe_allow_html=True
    )