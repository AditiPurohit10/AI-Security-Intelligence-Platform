"""
============================================================
Alert Components
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)
============================================================
"""

import streamlit as st


def success_alert(message: str):

    st.success(f"✅ {message}")


def info_alert(message: str):

    st.info(f"ℹ️ {message}")


def warning_alert(message: str):

    st.warning(f"⚠️ {message}")


def error_alert(message: str):

    st.error(f"❌ {message}")


def critical_alert(message: str):

    st.error(f"🚨 CRITICAL : {message}")