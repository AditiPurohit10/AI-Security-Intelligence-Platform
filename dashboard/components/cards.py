"""
============================================================
Professional Dashboard Cards
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)
============================================================
"""

import streamlit as st


def metric_card(
    icon: str,
    title: str,
    value: str,
    subtitle: str
):
    """
    Professional Dashboard Card
    """

    with st.container(border=True):

        st.markdown(
            f"### {icon}  {title}"
        )

        st.markdown(
            f"""
## {value}
"""
        )

        st.caption(subtitle)