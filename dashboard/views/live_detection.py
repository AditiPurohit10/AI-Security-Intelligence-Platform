"""
============================================================
Live Detection
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Offline Intrusion Detection Dashboard
============================================================
"""

import streamlit as st

from components.upload import upload_csv
from components.prediction_card import show_prediction_summary
from components.attack_card import show_attack_card
from components.shap_card import show_shap_card
from components.confidence_meter import show_confidence_meter
from components.report_card import show_report_download

from services.upload_service import UploadService
from services.predictor_service import PredictorService
from services.intelligence_service import IntelligenceService
from services.shap_service import SHAPService
from services.report_service import ReportService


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


@st.cache_resource
def get_report():
    return ReportService()


# ==========================================================
# Live Detection Page
# ==========================================================

def show_live_detection():

    st.markdown("## 🛡 Live Intrusion Detection")

    st.caption(
    "Upload a processed network traffic dataset and detect cyber attacks using the trained Stacking Ensemble model."
)

    st.divider()
    # ======================================================
    # Session State
    # ======================================================

    defaults = {
        "prediction_done": False,
        "uploaded_df": None,
        "prediction_result": None,
        "display_result": None,
        "attack_info": None,
        "average_confidence": None,
        "feature_importance": None,
        "report_path": None,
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
    report_service = get_report()

    # ======================================================
    # Detection
    # ======================================================

    st.subheader("🤖 Intrusion Detection")

    if st.button(
        "🚀 Run Detection",
        type="primary",
        use_container_width=True,
    ):

        with st.spinner("Running AI Detection Engine..."):

            try:

                predictions, confidence = (
                    predictor.predict_dataframe(df)
                )

                result = df.copy()

                result["Prediction"] = predictions
                result["Confidence (%)"] = confidence

                result["Attack"] = result["Prediction"].apply(
                    lambda x: intelligence.get(str(x))["attack_name"]
                )

                display_result = result.copy()

                display_result.drop(
                    columns=["Prediction"],
                    inplace=True
                )

                cols = display_result.columns.tolist()

                cols.remove("Attack")
                cols.remove("Confidence (%)")

                display_result = display_result[
                    ["Attack", "Confidence (%)"] + cols
                ]

                st.session_state.prediction_done = True
                st.session_state.uploaded_df = df
                st.session_state.prediction_result = result
                st.session_state.display_result = display_result
                st.session_state.average_confidence = (
                    result["Confidence (%)"].mean()
                )

                malicious = result[
                    result["Attack"] != "BENIGN"
                ]

                if len(malicious):

                    first_prediction = malicious.iloc[0]["Prediction"]

                    st.session_state.attack_info = (
                        intelligence.get(str(first_prediction))
                    )

                else:

                    st.session_state.attack_info = None

                st.success(
                    "✅ Detection completed successfully."
                )

            except Exception as e:

                st.error(
                    f"Prediction failed.\n\n{e}"
                )
                    # ======================================================
    # Display Results
    # ======================================================

    if not st.session_state.prediction_done:
        return

    result = st.session_state.prediction_result
    display_result = st.session_state.display_result
    attack_info = st.session_state.attack_info
    average_confidence = (
        st.session_state.average_confidence
    )

    # ======================================================
    # Prediction Summary
    # ======================================================

    show_prediction_summary(result)

    st.divider()

    # ======================================================
    # Confidence Meter
    # ======================================================

    show_confidence_meter(
        average_confidence
    )

    st.divider()

    # ======================================================
    # Threat Intelligence
    # ======================================================

    if attack_info is not None:

        show_attack_card(
            attack_info
        )

    else:

        st.success(
            """
✅ No malicious traffic detected.

All uploaded records were classified as BENIGN.
"""
        )

    st.divider()

    # ======================================================
    # AI Explainability
    # ======================================================

    st.subheader("🧠 AI Explainability")

    st.info(
        """
Generate SHAP Explainability to understand
why the AI classified the uploaded traffic.
"""
    )

    if st.button(
        "🧠 Generate SHAP Explanation",
        use_container_width=True
    ):

        with st.spinner(
            "Generating SHAP Explanation..."
        ):

            try:

                sample_size = min(
                    25,
                    len(result)
                )

                sample = result.drop(
                    columns=[
                        "Prediction",
                        "Attack",
                        "Confidence (%)"
                    ]
                ).sample(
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

                st.session_state.feature_importance = (
                    feature_importance
                )

            except Exception as e:

                st.error(
                    f"SHAP failed:\n\n{e}"
                )

    st.divider()

    # ======================================================
    # Prediction Results
    # ======================================================

    st.subheader("📋 Prediction Results (First 100 Rows)")

    st.dataframe(
    display_result.head(100),
    use_container_width=True,
    hide_index=True,
)
    csv = display_result.to_csv(index=False).encode("utf-8")

    st.download_button(
    "📥 Download Complete Prediction Results",
    csv,
    "prediction_results.csv",
    "text/csv",
)
    st.divider()
        # ======================================================
    # Attack Distribution
    # ======================================================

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

    # ======================================================
    # Detection Summary
    # ======================================================

    benign_count = (
        result["Attack"] == "BENIGN"
    ).sum()

    attack_count = len(result) - benign_count

    attack_rate = round(
        (attack_count / len(result)) * 100,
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

    # ======================================================
    # Overall Network Risk
    # ======================================================

    st.subheader("🛡 Overall Network Risk")

    if attack_rate == 0:

        st.success(
            "🟢 Network appears healthy. No malicious traffic detected."
        )

    elif attack_rate < 1:

        st.info(
            f"🟡 Low Risk\n\n"
            f"{attack_count} suspicious connections were detected "
            f"({attack_rate}% of the uploaded traffic)."
        )

    elif attack_rate < 5:

        st.warning(
            f"🟠 Moderate Risk\n\n"
            f"The uploaded dataset contains "
            f"{attack_rate}% malicious traffic."
        )

    else:

        st.error(
            f"🔴 High Risk\n\n"
            f"A significant amount of malicious traffic "
            f"({attack_rate}%) has been detected."
        )

    st.divider()

    # ======================================================
    # AI Recommendation
    # ======================================================

    st.subheader("🤖 AI Recommendation")

    if attack_info is None:

        st.success(
            """
The uploaded network traffic appears clean.

Recommendations:

• Continue monitoring network traffic.

• Keep IDS/IPS signatures updated.

• Perform periodic vulnerability scans.

• Maintain firewall and endpoint security.
"""
        )

    else:

        severity = attack_info.get(
            "severity",
            ""
        ).lower()

        if severity == "critical":

            st.error(
                """
Immediate action is recommended.

• Isolate affected systems.

• Block malicious IP addresses.

• Review firewall and IDS logs.

• Perform malware analysis.

• Escalate to the SOC team.
"""
            )

        elif severity == "high":

            st.warning(
                """
High-risk attack detected.

• Investigate affected hosts.

• Block suspicious IP addresses.

• Verify firewall policies.

• Scan endpoints for compromise.
"""
            )

        else:

            st.info(
                """
Review the suspicious traffic and
continue monitoring the environment.
"""
            )

    st.divider()
        # ======================================================
    # Generate PDF Report
    # ======================================================

    st.subheader("📄 Enterprise Security Report")

    report_path = None

    try:

        feature_importance = st.session_state.get(
            "feature_importance",
            None
        )

        summary_data = {
            "total_records": len(result),
            "benign": benign_count,
            "attacks": attack_count,
            "attack_rate": attack_rate,
        }

        report_path = report_service.generate(
            summary=summary_data,
            threats=attack_info,
            confidence=average_confidence,
            shap_features=feature_importance
        )

        st.session_state.report_path = report_path

        st.success(
            "✅ Security assessment report generated successfully."
        )

    except Exception as e:

        st.warning(
            f"Unable to generate report.\n\n{e}"
        )

    # ======================================================
    # Download Report
    # ======================================================

    if report_path is not None:

        try:

            show_report_download(
                report_path
            )

        except Exception:

            try:

                with open(
                    report_path,
                    "rb"
                ) as pdf:

                    st.download_button(

                        label="📥 Download Enterprise Report",

                        data=pdf,

                        file_name="ASIP_Report.pdf",

                        mime="application/pdf",

                        use_container_width=True

                    )

            except Exception as e:

                st.error(
                    f"Download failed:\n\n{e}"
                )

    st.divider()

    # ======================================================
    # Detection Completed
    # ======================================================

    st.success(
        """
### ✅ Analysis Completed Successfully

The uploaded dataset has been analyzed using the
**Stacking Ensemble Intrusion Detection Model**.

The dashboard now provides:

- Prediction Summary
- Confidence Analysis
- Threat Intelligence
- SHAP Explainability
- Attack Distribution
- Detection Statistics
- Network Risk Assessment
- AI Recommendations
- Enterprise PDF Report
"""
    )

    st.balloons()