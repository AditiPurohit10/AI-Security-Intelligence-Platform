"""
============================================================
System Status Component
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)
============================================================
"""

import streamlit as st


def system_status(title: str, status: bool):

    if status:

        st.success(f"🟢 {title}")

    else:

        st.error(f"🔴 {title}")


def loading_status(title: str):

    st.info(f"🔄 {title}")


def completed_status(title: str):

    st.success(f"✅ {title}")