"""
============================================================
Attack Intelligence Card
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)
============================================================
"""

import streamlit as st


def show_attack_card(info: dict):
    """
    Display attack intelligence.

    Parameters
    ----------
    info : dict
        Threat intelligence information.
    """

    if not info:
        return

    st.subheader("🚨 Threat Intelligence")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric(
            "Attack",
            info["attack_name"]
        )

    with c2:
        st.metric(
            "Severity",
            info["severity"]
        )

    with c3:
        st.metric(
            "Risk Score",
            f"{info['risk_score']}/10"
        )

    st.info(info["description"])

    st.markdown("### 🔍 Indicators")

    for symptom in info["symptoms"]:
        st.markdown(f"• {symptom}")

    st.markdown("### 🛡 Recommendations")

    for recommendation in info["recommendations"]:
        st.success(f"✔ {recommendation}")