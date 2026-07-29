"""
============================================================
Loading & Skeleton Components
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Provides:
  • loading()           — Context manager spinner
  • skeleton_cards(n)   — Shimmer placeholder cards
  • loading_overlay()   — Full-page loading overlay HTML
  • progress_bar(...)   — Styled progress indicator
============================================================
"""

import streamlit as st
from contextlib import contextmanager


# ============================================================
# 1. Primary Loading Spinner (Context Manager)
# ============================================================

def loading(message: str = "Loading data…"):
    """
    Styled spinner context manager.

    Usage:
        with loading("Fetching metrics…"):
            data = load_something()
    """
    return st.spinner(message)


# ============================================================
# 2. Skeleton Shimmer Cards
# ============================================================

def skeleton_cards(n: int = 4):
    """
    Render n shimmer placeholder cards while content loads.
    Use inside an st.empty() block, then replace with real content.
    """
    cols = st.columns(n)
    placeholder_html = """
    <div style="
        background: linear-gradient(90deg, #0D1B2A 25%, #162033 50%, #0D1B2A 75%);
        background-size: 400% 100%;
        animation: shimmer 1.6s infinite ease-in-out;
        border-radius: 14px;
        height: 110px;
        border: 1px solid #1E293B;
    "></div>
    <style>
    @keyframes shimmer {{
        0%   {{ background-position: 100% 50%; }}
        100% {{ background-position:   0% 50%; }}
    }}
    </style>
    """
    for col in cols:
        with col:
            st.markdown(placeholder_html, unsafe_allow_html=True)


# ============================================================
# 3. Full-Page Loading Overlay
# ============================================================

def loading_overlay(message: str = "Initializing…"):
    """
    Inject a full-page semi-transparent loading overlay.
    Call st.empty().markdown(loading_overlay()) then clear it.
    """
    html = f"""
    <div id="asip-loading-overlay" style="
        position: fixed;
        inset: 0;
        background: rgba(5, 12, 24, 0.85);
        backdrop-filter: blur(8px);
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        z-index: 9999;
        gap: 18px;
    ">
        <div style="
            width: 48px; height: 48px;
            border: 3px solid rgba(0, 191, 255, 0.15);
            border-top-color: #00BFFF;
            border-radius: 50%;
            animation: spin 0.8s linear infinite;
        "></div>
        <p style="
            color: #94A3B8;
            font-size: 14px;
            font-family: 'Inter', sans-serif;
            letter-spacing: 0.05em;
        ">{message}</p>
    </div>
    <style>
    @keyframes spin {{ to {{ transform: rotate(360deg); }} }}
    </style>
    """
    return html


# ============================================================
# 4. Progress Bar
# ============================================================

def progress_bar(label: str, value: float, color: str = "#00BFFF"):
    """
    Styled progress bar with label.

    Parameters
    ----------
    label : str   — Display label
    value : float — Progress 0.0 → 1.0
    color : str   — Hex color for fill
    """
    pct = int(value * 100)
    st.markdown(
        f"""
        <div style="margin: 6px 0;">
            <div style="
                display: flex;
                justify-content: space-between;
                margin-bottom: 4px;
            ">
                <span style="color: #94A3B8; font-size: 12px; font-weight: 500;">{label}</span>
                <span style="color: {color}; font-size: 12px; font-weight: 700;">{pct}%</span>
            </div>
            <div style="
                background: rgba(30, 58, 95, 0.4);
                border-radius: 100px;
                height: 6px;
                overflow: hidden;
            ">
                <div style="
                    width: {pct}%;
                    height: 100%;
                    background: linear-gradient(90deg, {color}, #818CF8);
                    border-radius: 100px;
                    transition: width 0.4s ease;
                "></div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )