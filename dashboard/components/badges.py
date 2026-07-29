"""
============================================================
Badge Components
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)
============================================================
"""

import streamlit as st


def badge(text: str, color: str = "#00E5FF"):

    st.markdown(
        f"""
        <span style="
            background:{color};
            color:white;
            padding:6px 12px;
            border-radius:20px;
            font-size:13px;
            font-weight:600;
        ">
        {text}
        </span>
        """,
        unsafe_allow_html=True
    )


def severity_badge(level: str):

    level = level.lower()

    colors = {
        "low": "#22C55E",
        "medium": "#F59E0B",
        "high": "#F97316",
        "critical": "#EF4444"
    }

    badge(level.upper(), colors.get(level, "#00E5FF"))