"""
============================================================
Report Card
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Download generated PDF report.
============================================================
"""

from pathlib import Path

import streamlit as st


def show_report_download(pdf_path: Path):


    if not pdf_path.exists():

        st.warning(
            "Report has not been generated yet."
        )

        return

    with open(pdf_path, "rb") as file:

        st.download_button(

            label="📄 Download Security Report",

            data=file,

            file_name="ASIP_Security_Report.pdf",

            mime="application/pdf",

            use_container_width=True

        )