"""
============================================================
Dashboard Sidebar
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)
============================================================
"""

from streamlit_option_menu import option_menu
import streamlit as st


def show_sidebar():
    """
    Render professional sidebar navigation.
    """

    with st.sidebar:

        # ── Branding ──────────────────────────────────────
        st.markdown(
            """
            <div style="text-align:center; padding: 12px 0 4px 0;">
                <div style="
                    font-size: 38px;
                    line-height: 1;
                    margin-bottom: 6px;
                ">🛡</div>
                <div style="
                    font-size: 20px;
                    font-weight: 800;
                    color: white;
                    letter-spacing: -0.5px;
                ">ASIP</div>
                <div style="
                    font-size: 11px;
                    color: #64748B;
                    font-weight: 500;
                    letter-spacing: 0.08em;
                    text-transform: uppercase;
                    margin-top: 2px;
                ">Security Intelligence</div>
            </div>
            <hr style="border:1px solid #1E3A5F; margin: 12px 0;">
            """,
            unsafe_allow_html=True,
        )

        # ── Navigation ────────────────────────────────────
        selected = option_menu(

            menu_title=None,

            options=[
                "Dashboard",
                "Live Detection",
                "Model Performance",
                "Threat Intelligence",
                "About",
            ],

            icons=[
                "house-fill",
                "shield-fill-check",
                "bar-chart-fill",
                "exclamation-triangle-fill",
                "info-circle-fill",
            ],

            default_index=0,

            styles={
                "container": {
                    "padding": "4px 8px",
                    "background-color": "transparent",
                },
                "icon": {
                    "color": "#00BFFF",
                    "font-size": "16px",
                },
                "nav-link": {
                    "font-size": "14px",
                    "font-weight": "500",
                    "text-align": "left",
                    "margin": "2px 0",
                    "padding": "10px 14px",
                    "border-radius": "10px",
                    "--hover-color": "rgba(0, 191, 255, 0.08)",
                    "color": "#94A3B8",
                    "transition": "all 0.2s ease",
                },
                "nav-link-selected": {
                    "background": "linear-gradient(135deg, rgba(0,191,255,0.18) 0%, rgba(129,140,248,0.12) 100%)",
                    "color": "#00E5FF",
                    "font-weight": "600",
                    "border": "1px solid rgba(0,191,255,0.2)",
                },
            },
        )

        # ── Footer ────────────────────────────────────────
        st.markdown(
            """
            <div style="
                position: fixed;
                bottom: 24px;
                left: 0;
                width: 260px;
                padding: 0 20px;
                box-sizing: border-box;
            ">
                <hr style="border:1px solid #1E3A5F; margin-bottom: 10px;">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <span style="color:#4B5563; font-size:11px;">Version 1.0</span>
                    <span style="
                        background: rgba(34,197,94,0.1);
                        color: #22C55E;
                        font-size:10px;
                        font-weight:600;
                        padding: 2px 8px;
                        border-radius:100px;
                        border:1px solid rgba(34,197,94,0.25);
                    ">● LIVE</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    return selected