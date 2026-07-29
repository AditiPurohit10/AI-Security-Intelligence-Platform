import streamlit as st


def show_header():

    col1, col2 = st.columns([1, 9])

    with col1:
        st.markdown(
            "<div style='font-size:52px;text-align:center;'>🛡</div>",
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            "# AI Security <span style='color:#00BFFF;'>Intelligence Platform</span>",
            unsafe_allow_html=True,
        )

        st.caption(
            "Intelligent Network Intrusion Detection • Machine Learning & Threat Intelligence"
        )

        st.success("🟢 LIVE • CICIDS 2017 • 5 MODELS ACTIVE")

    st.divider()