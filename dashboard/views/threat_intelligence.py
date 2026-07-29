"""
============================================================
Threat Intelligence Dashboard
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Displays detailed intelligence about known attacks.
============================================================
"""

import streamlit as st

from services.intelligence_service import IntelligenceService


# ==========================================================
# THREAT INTELLIGENCE PAGE
# ==========================================================

def show_threat_intelligence():
    """
    Render Threat Intelligence Dashboard.
    """

    intelligence = IntelligenceService()

    database = intelligence.get_all()

    st.title("🚨 Threat Intelligence")

    st.markdown(
        """
Explore detailed intelligence for every attack supported by the
**AI Security Intelligence Platform (ASIP)**.

This module provides:

- Attack Description
- Severity Level
- Risk Score
- Symptoms
- Security Recommendations
"""
    )

    st.divider()

    # ======================================================
    # Attack Selection
    # ======================================================

    attacks = {
        value["attack_name"]: key
        for key, value in database.items()
    }

    attack_name = st.selectbox(
        "Select Attack",
        sorted(attacks.keys())
    )

    attack_id = attacks[attack_name]

    info = intelligence.get(attack_id)

    st.divider()

    # ======================================================
    # Overview
    # ======================================================

    st.subheader("🛡 Threat Overview")

    c1, c2, c3 = st.columns(3)

    with c1:

        st.metric(
            "Severity",
            info["severity"]
        )

    with c2:

        st.metric(
            "Risk Score",
            f"{info['risk_score']}/10"
        )

    with c3:

        score = float(info["risk_score"]) * 10

        st.metric(
            "Threat Level",
            f"{score:.0f}%"
        )

    st.divider()

    # ======================================================
    # Description
    # ======================================================

    st.subheader("📖 Description")

    st.info(info["description"])

    st.divider()

    # ======================================================
    # Symptoms
    # ======================================================

    st.subheader("🩺 Indicators / Symptoms")

    if info["symptoms"]:

        for symptom in info["symptoms"]:

            st.markdown(f"• {symptom}")

    else:

        st.success("No symptoms available.")

    st.divider()

    # ======================================================
    # Recommendations
    # ======================================================

    st.subheader("🛡 Recommended Actions")

    if info["recommendations"]:

        for recommendation in info["recommendations"]:

            st.success(f"✔ {recommendation}")

    else:

        st.info("No recommendations available.")

    st.divider()

    # ======================================================
    # Risk Gauge
    # ======================================================

    st.subheader("📊 Risk Score")

    progress = min(float(info["risk_score"]) / 10.0, 1.0)

    st.progress(progress)

    severity = info["severity"].lower()

    if severity == "critical":

        st.error("🔴 Critical Threat")

    elif severity == "high":

        st.warning("🟠 High Threat")

    elif severity == "medium":

        st.warning("🟡 Medium Threat")

    elif severity == "low":

        st.success("🟢 Low Threat")

    else:

        st.info("🟢 Normal Traffic")

    st.divider()

    # ======================================================
    # Attack Summary
    # ======================================================

    st.subheader("📋 Summary")

    st.markdown(
        f"""
### {info['attack_name']}

**Severity:** {info['severity']}

**Risk Score:** {info['risk_score']}/10

**Description**

{info['description']}

This threat has **{len(info['symptoms'])}**
known indicators and
**{len(info['recommendations'])}**
recommended mitigation steps.
"""
    )