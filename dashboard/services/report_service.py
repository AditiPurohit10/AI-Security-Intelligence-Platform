"""
============================================================
Report Service
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Generates enterprise security reports.
============================================================
"""

from pathlib import Path
from src.reporting.pdf_generator import PDFReportGenerator


class ReportService:
    """
    Dashboard Report Service.
    """

    def __init__(self):

        self.generator = PDFReportGenerator()

    def generate(

        self,

        summary,

        threats,

        confidence,

        shap_features

    ):

        output = (

            Path("dashboard")

            / "reports"

            / "exports"

            / "security_report.pdf"

        )

        self.generator.generate(

            output_path=output,

            summary=summary,

            threats=threats,

            confidence=confidence,

            shap_features=shap_features

        )

        return output