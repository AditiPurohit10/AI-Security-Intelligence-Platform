"""
============================================================
Live Detection
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Real-Time Intrusion Detection Dashboard
============================================================
"""

import streamlit as st

from components.upload import upload_csv
from components.prediction_card import show_prediction_summary
from components.attack_card import show_attack_card
from components.shap_card import show_shap_card
from components.confidence_meter import show_confidence_meter

from services.upload_service import UploadService
from services.predictor_service import PredictorService
from services.intelligence_service import IntelligenceService
from services.shap_service import SHAPService


# ==========================================================
# Cached Services
# ==========================================================

@st.cache_resource
def get_predictor():
    return PredictorService()


@st.cache_resource
def get_intelligence():
    return IntelligenceService()


@st.cache_resource
def get_shap():
    return SHAPService()


# ==========================================================
# LIVE DETECTION
# ==========================================================

def show_live_detection():

    st.title("🛡 Live Detection")

    st.markdown(
        """
Upload processed network traffic data and detect cyber attacks
using the trained **Stacking Ensemble Model**.
"""
    )

    st.divider()

    # ======================================================
    # Session State Initialization
    # ======================================================

    defaults = {
        "prediction_done": False,
        "uploaded_df": None,
        "prediction_result": None,
        "display_result": None,
        "attack_info": None,
        "average_confidence": None,
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

    # ======================================================
    # Upload Dataset
    # ======================================================

    df = upload_csv()

    if df is None:
        return

    upload_service = UploadService()

    if not upload_service.validate(df):
        return

    upload_service.dataset_info(df)

    st.divider()

    upload_service.preview(df)

    st.divider()

    predictor = get_predictor()
    intelligence = get_intelligence()
    shap_service = get_shap()

    # ======================================================
    # Detection
    # ======================================================

    st.subheader("🤖 Intrusion Detection")

    if st.button(
        "🚀 Run Detection",
        type="primary",
        use_container_width=True
    ):

        with st.spinner("Running AI Detection Engine..."):

            predictor = PredictorService()
            intelligence = IntelligenceService()

            try:

                # ============================================
                # Prediction
                # ============================================

                predictions, confidence = (
                    predictor.predict_dataframe(df)
                )

                st.success(
                    "✅ Detection completed successfully."
                )

                result = df.copy()

                result["Prediction"] = predictions
                result["Confidence (%)"] = confidence

                # ============================================
                # Convert Prediction IDs
                # ============================================

                result["Attack"] = result["Prediction"].apply(
                    lambda x: intelligence.get(
                        str(x)
                    )["attack_name"]
                )

                # ============================================
                # Rearrange Columns
                # ============================================

                display_result = result.copy()

                display_result.drop(
                    columns=["Prediction"],
                    inplace=True
                )

                columns = display_result.columns.tolist()

                columns.remove("Attack")
                columns.remove("Confidence (%)")

                display_result = display_result[
                    ["Attack", "Confidence (%)"] + columns
                ]

                # ============================================
                # Prediction Summary
                # ============================================

                show_prediction_summary(result)

                # ==========================================================
                # Prediction Confidence
                # ==========================================================

                average_confidence = result[
                    "Confidence (%)"
                ].mean()

                show_confidence_meter(
                    average_confidence
                )

                st.divider()
                                # ==========================================================
                # AI Explainability
                # ==========================================================

                st.subheader("🧠 AI Explainability")

                st.info(
                    """
                    Generate SHAP Explainability to understand
                    why the AI made its prediction.

                    This is optional because it requires
                    additional computation.
                    """
                )

                if st.button(
                    "🧠 Generate SHAP Explanation",
                    use_container_width=True
                ):

                    st.divider()

                    st.subheader("🧠 AI Explainability")

                    st.info(
                        "Generating SHAP explanation for the top 10 features..."
                    )

                    st.divider()

                    with st.spinner("Generating Explainability..."):

                        try:

                            shap_service = SHAPService()

                            sample_size = min(25, len(df))

                            sample = df.sample(
                                n=sample_size,
                                random_state=42
                            )

                            feature_importance = (
                                shap_service.explain(
                                    sample,
                                    top_n=10
                                )
                            )

                            show_shap_card(
                                feature_importance
                            )

                        except Exception as e:

                            st.error(
                                f"SHAP failed:\n\n{e}"
                            )

                    st.divider()

                # ============================================
                # Threat Intelligence
                # ============================================

                malicious = result[
                    result["Attack"] != "BENIGN"
                ]

                if not malicious.empty:

                    prediction_id = malicious.iloc[0][
                        "Prediction"
                    ]

                    info = intelligence.get(
                        str(prediction_id)
                    )

                    show_attack_card(info)

                else:

                    st.success(
                        "✅ No malicious traffic detected.\n\n"
                        "All uploaded records are BENIGN."
                    )

                st.divider()
                                # ============================================
                # Prediction Results
                # ============================================

                st.subheader("📋 Prediction Results")

                st.dataframe(
                    display_result.head(20),
                    use_container_width=True,
                    hide_index=True
                )

                st.divider()

                # ============================================
                # Attack Distribution
                # ============================================

                st.subheader("📈 Attack Distribution")

                attack_counts = (
                    result["Attack"]
                    .value_counts()
                    .reset_index()
                )

                attack_counts.columns = [
                    "Attack",
                    "Count"
                ]

                col1, col2 = st.columns(2)

                with col1:

                    st.markdown("#### 📊 Attack Frequency")

                    st.bar_chart(
                        attack_counts.set_index("Attack")
                    )

                with col2:

                    st.markdown("#### 📋 Attack Statistics")

                    st.dataframe(
                        attack_counts,
                        use_container_width=True,
                        hide_index=True
                    )

                st.divider()

                # ============================================
                # Detection Summary
                # ============================================

                benign_count = (
                    result["Attack"] == "BENIGN"
                ).sum()

                attack_count = len(result) - benign_count

                attack_rate = round(
                    attack_count / len(result) * 100,
                    2
                )

                st.subheader("📌 Detection Summary")

                c1, c2, c3 = st.columns(3)

                with c1:

                    st.metric(
                        "🟢 Benign",
                        benign_count
                    )

                with c2:

                    st.metric(
                        "🔴 Attacks",
                        attack_count
                    )

                with c3:

                    st.metric(
                        "⚠ Attack Rate",
                        f"{attack_rate}%"
                    )

                st.divider()
                                # ============================================
                # Network Risk Assessment
                # ============================================

                highest_risk = 0
                highest_attack = "BENIGN"

                for attack in result["Attack"].unique():

                    if attack == "BENIGN":
                        continue

                    prediction_id = result[
                        result["Attack"] == attack
                    ]["Prediction"].iloc[0]

                    info = intelligence.get(
                        str(prediction_id)
                    )

                    if info["risk_score"] > highest_risk:

                        highest_risk = info["risk_score"]
                        highest_attack = attack

                st.subheader("🛡 Overall Network Risk")

                if highest_risk >= 9:

                    st.error(
                        f"""
🚨 CRITICAL NETWORK RISK

Highest Threat : {highest_attack}

Risk Score : {highest_risk}/10
"""
                    )

                elif highest_risk >= 7:

                    st.warning(
                        f"""
⚠ HIGH NETWORK RISK

Highest Threat : {highest_attack}

Risk Score : {highest_risk}/10
"""
                    )

                elif highest_risk > 0:

                    st.info(
                        f"""
🟡 MEDIUM NETWORK RISK

Highest Threat : {highest_attack}

Risk Score : {highest_risk}/10
"""
                    )

                else:

                    st.success(
                        """
🟢 NETWORK HEALTHY

No malicious traffic detected.
"""
                    )

                st.divider()

                # ============================================
                # AI Recommendation
                # ============================================

                st.subheader("💡 AI Recommendation")

                if attack_count == 0:

                    st.success(
                        """
The uploaded traffic appears safe.

No action is currently required.
"""
                    )

                else:

                    st.warning(
                        f"""
Detected {attack_count} suspicious flows.

Recommended Actions

• Investigate affected hosts

• Review firewall logs

• Block suspicious IPs

• Run endpoint malware scan

• Continue monitoring traffic
"""
                    )

                st.divider()

                st.success(
                    "🎉 Intrusion Detection Completed Successfully."
                )

            except Exception as e:

                st.error(
                    f"❌ Prediction failed.\n\n{e}"
                )