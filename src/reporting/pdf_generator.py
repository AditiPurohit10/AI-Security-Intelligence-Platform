"""
============================================================
Enterprise PDF Report Generator
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Generates professional cyber security assessment reports.
============================================================
"""

from datetime import datetime
from pathlib import Path
import uuid

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


class PDFReportGenerator:

    def __init__(self):

        self.styles = getSampleStyleSheet()

        self.title = self.styles["Title"]
        self.title.alignment = TA_CENTER

        self.heading = self.styles["Heading1"]

        self.subheading = self.styles["Heading2"]

        self.body = self.styles["BodyText"]

    # ======================================================
    # Generate Report
    # ======================================================

    def generate(
        self,
        output_path,
        summary,
        threats,
        confidence,
        shap_features
    ):

        output_path = Path(output_path)

        output_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        doc = SimpleDocTemplate(
            str(output_path),
            rightMargin=0.55 * inch,
            leftMargin=0.55 * inch,
            topMargin=0.60 * inch,
            bottomMargin=0.60 * inch,
        )

        elements = []

        # ==================================================
        # Cover Page
        # ==================================================

        elements.append(
            Paragraph(
                "AI SECURITY INTELLIGENCE PLATFORM",
                self.title
            )
        )

        elements.append(
            Paragraph(
                "Enterprise Cyber Security Assessment Report",
                self.heading
            )
        )

        elements.append(
            Spacer(
                1,
                0.35 * inch
            )
        )

        report_id = (
            "ASIP-" +
            datetime.now().strftime("%Y%m%d") +
            "-" +
            str(uuid.uuid4())[:8].upper()
        )

        info = [

            ["Report ID", report_id],

            ["Generated On",
             datetime.now().strftime("%d %B %Y %H:%M")],

            ["Platform",
             "AI Security Intelligence Platform"],

            ["AI Model",
             "Stacking Ensemble Classifier"],

            ["Status",
             "Completed Successfully"]

        ]

        table = Table(
            info,
            colWidths=[2.2 * inch, 3.8 * inch]
        )

        table.setStyle(

            TableStyle(

                [

                    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),

                    ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#E8F1FB")),

                    ("BACKGROUND", (1, 0), (1, -1), colors.white),

                    ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),

                    ("BOTTOMPADDING", (0, 0), (-1, -1), 8),

                    ("TOPPADDING", (0, 0), (-1, -1), 8),

                ]

            )

        )

        elements.append(table)

        elements.append(
            Spacer(
                1,
                0.35 * inch
            )
        )

        # ==================================================
        # Overall Risk Banner
        # ==================================================

        if summary["attack_rate"] == 0:

            banner = "🟢 LOW RISK"

            color = colors.green

            message = (
                "No malicious traffic was detected during this analysis."
            )

        elif summary["attack_rate"] < 5:

            banner = "🟡 MODERATE RISK"

            color = colors.orange

            message = (
                "A small amount of suspicious traffic was detected."
            )

        else:

            banner = "🔴 HIGH RISK"

            color = colors.red

            message = (
                "Significant malicious activity requires investigation."
            )

        risk_table = Table(
            [[banner]],
            colWidths=[6.0 * inch]
        )

        risk_table.setStyle(

            TableStyle(

                [

                    ("BACKGROUND", (0, 0), (-1, -1), color),

                    ("TEXTCOLOR", (0, 0), (-1, -1), colors.white),

                    ("ALIGN", (0, 0), (-1, -1), "CENTER"),

                    ("FONTNAME", (0, 0), (-1, -1), "Helvetica-Bold"),

                    ("FONTSIZE", (0, 0), (-1, -1), 18),

                    ("BOTTOMPADDING", (0, 0), (-1, -1), 12),

                    ("TOPPADDING", (0, 0), (-1, -1), 12),

                ]

            )

        )

        elements.append(risk_table)

        elements.append(
            Spacer(
                1,
                0.20 * inch
            )
        )

        elements.append(
            Paragraph(
                message,
                self.body
            )
        )

        elements.append(
            Spacer(
                1,
                0.40 * inch
            )
        )

        # ==================================================
        # Executive Summary
        # ==================================================

        elements.append(
            Paragraph(
                "Executive Summary",
                self.heading
            )
        )

        summary_text = f"""
        During this assessment, the AI Security Intelligence Platform analysed
        <b>{summary['total_records']:,}</b> network connections.

        The system identified
        <b>{summary['attacks']:,}</b> suspicious connections,
        corresponding to an attack rate of
        <b>{summary['attack_rate']}%</b>.

        The ensemble model completed the analysis with an average prediction
        confidence of <b>{confidence:.2f}%</b>.
        """

        elements.append(
            Paragraph(
                summary_text,
                self.body
            )
        )

        elements.append(
            Spacer(
                1,
                0.30 * inch
            )
        )
                # ==================================================
        # Detection Statistics
        # ==================================================

        elements.append(
            Paragraph(
                "Detection Statistics",
                self.heading
            )
        )

        elements.append(
            Spacer(
                1,
                0.15 * inch
            )
        )

        stats_table = [

            ["Metric", "Value"],

            ["Total Network Records",
             f"{summary['total_records']:,}"],

            ["Benign Connections",
             f"{summary['benign']:,}"],

            ["Malicious Connections",
             f"{summary['attacks']:,}"],

            ["Attack Percentage",
             f"{summary['attack_rate']}%"],

            ["Average AI Confidence",
             f"{confidence:.2f}%"]

        ]

        table = Table(
            stats_table,
            colWidths=[3.8 * inch, 2.2 * inch]
        )

        table.setStyle(

            TableStyle(

                [

                    ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#003366")),

                    ("TEXTCOLOR",(0,0),(-1,0),colors.white),

                    ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),

                    ("GRID",(0,0),(-1,-1),0.5,colors.grey),

                    ("BACKGROUND",(0,1),(-1,-1),colors.whitesmoke),

                    ("BOTTOMPADDING",(0,0),(-1,-1),8),

                    ("TOPPADDING",(0,0),(-1,-1),8)

                ]

            )

        )

        elements.append(table)

        elements.append(
            Spacer(
                1,
                0.30 * inch
            )
        )

        # ==================================================
        # Threat Assessment
        # ==================================================

        elements.append(
            Paragraph(
                "Threat Assessment",
                self.heading
            )
        )

        elements.append(
            Spacer(
                1,
                0.10 * inch
            )
        )

        threat = None
        if threats:
            if isinstance(threats, list):
                threat = threats[0] if len(threats) > 0 else None
            elif isinstance(threats, dict):
                threat = threats

        if threat:

            elements.append(
                Paragraph(
                    f"<b>Primary Detected Threat:</b> {threat['attack_name']}",
                    self.body
                )
            )

            elements.append(
                Paragraph(
                    f"<b>Severity:</b> {threat['severity']}",
                    self.body
                )
            )

            elements.append(
                Paragraph(
                    f"<b>Risk Score:</b> {threat['risk_score']}/10",
                    self.body
                )
            )

            elements.append(
                Spacer(
                    1,
                    0.10 * inch
                )
            )

            elements.append(
                Paragraph(
                    "<b>Description</b>",
                    self.subheading
                )
            )

            elements.append(
                Paragraph(
                    threat["description"],
                    self.body
                )
            )

            elements.append(
                Spacer(
                    1,
                    0.15 * inch
                )
            )

            # ---------------------------------------------
            # Human Explanation
            # ---------------------------------------------

            if threat["risk_score"] >= 9:

                explanation = """
                The detected activity represents a critical cyber threat.
                Immediate investigation and containment are strongly
                recommended to prevent service disruption or further compromise.
                """

            elif threat["risk_score"] >= 7:

                explanation = """
                The AI detected a high-risk attack that should be investigated
                as soon as possible. Although the impact may currently be
                limited, prompt action is recommended.
                """

            else:

                explanation = """
                The detected activity is considered low to moderate risk.
                Continued monitoring and routine investigation are recommended.
                """

            elements.append(
                Paragraph(
                    "<b>AI Assessment</b>",
                    self.subheading
                )
            )

            elements.append(
                Paragraph(
                    explanation,
                    self.body
                )
            )

        else:

            elements.append(
                Paragraph(
                    "<b>No malicious traffic was detected during this assessment.</b>",
                    self.body
                )
            )

            elements.append(
                Paragraph(
                    """
The analysed traffic appears normal based on the trained
Stacking Ensemble model. No immediate security action is
required, although continuous monitoring is always recommended.
                    """,
                    self.body
                )
            )

        elements.append(
            Spacer(
                1,
                0.30 * inch
            )
        )
                # ==================================================
        # Explainable AI Analysis
        # ==================================================

        elements.append(
            Paragraph(
                "Explainable AI Analysis",
                self.heading
            )
        )

        elements.append(
            Spacer(
                1,
                0.10 * inch
            )
        )

        elements.append(
            Paragraph(
                """
The following network characteristics had the greatest influence
on the AI model while classifying the uploaded traffic. These
features provide transparency into the model's decision-making
process and help analysts understand why an attack was detected.
                """,
                self.body
            )
        )

        elements.append(
            Spacer(
                1,
                0.15 * inch
            )
        )

        if shap_features is not None and not shap_features.empty:

            shap_table = [["Feature", "Importance", "Explanation"]]

            explanations = {

                "Destination Port":
                    "Identifies the targeted network service.",

                "Packet Length Std":
                    "Unusual packet sizes may indicate abnormal traffic.",

                "Bwd Packet Length Mean":
                    "Average backward packet size during communication.",

                "Fwd Packet Length Mean":
                    "Average packet size sent from the source.",

                "Init_Win_bytes_forward":
                    "TCP window size used during connection setup.",

                "Init_Win_bytes_backward":
                    "TCP receive window advertised by destination.",

                "Fwd IAT Min":
                    "Minimum delay between forwarded packets.",

                "PSH Flag Count":
                    "Number of packets with the TCP PUSH flag set.",

                "Bwd Packet Length Std":
                    "Variation in backward packet lengths.",

                "min_seg_size_forward":
                    "Minimum TCP segment size sent forward."

            }

            for _, row in shap_features.iterrows():

                feature = row["Feature"]

                meaning = explanations.get(
                    feature,
                    "Important network characteristic used by the AI."
                )

                shap_table.append(

                    [

                        feature,

                        f"{row['Importance']:.6f}",

                        meaning

                    ]

                )

            table = Table(
                shap_table,
                colWidths=[
                    2.0 * inch,
                    1.0 * inch,
                    3.0 * inch
                ]
            )

            table.setStyle(

                TableStyle(

                    [

                        ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#00695C")),

                        ("TEXTCOLOR",(0,0),(-1,0),colors.white),

                        ("GRID",(0,0),(-1,-1),0.4,colors.grey),

                        ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),

                        ("BACKGROUND",(0,1),(-1,-1),colors.whitesmoke),

                        ("BOTTOMPADDING",(0,0),(-1,-1),6),

                        ("TOPPADDING",(0,0),(-1,-1),6),

                    ]

                )

            )

            elements.append(table)

        else:

            elements.append(

                Paragraph(

                    "Explainability analysis was not generated for this report.",

                    self.body

                )

            )

        elements.append(
            Spacer(
                1,
                0.30 * inch
            )
        )

        # ==================================================
        # Recommended Actions
        # ==================================================

        elements.append(
            Paragraph(
                "Recommended Actions",
                self.heading
            )
        )

        elements.append(
            Spacer(
                1,
                0.10 * inch
            )
        )

        immediate = [

            "✔ Review firewall and IDS logs for suspicious activity.",

            "✔ Verify the affected hosts and identify the attack source.",

            "✔ Block malicious IP addresses if confirmed.",

            "✔ Perform malware and endpoint security scans."

        ]

        preventive = [

            "✔ Continue monitoring the network for repeated attacks.",

            "✔ Update IDS/IPS signatures regularly.",

            "✔ Review firewall policies and access rules.",

            "✔ Ensure operating systems and applications are fully patched."

        ]

        elements.append(
            Paragraph(
                "<b>Immediate Actions</b>",
                self.subheading
            )
        )

        for item in immediate:

            elements.append(
                Paragraph(
                    item,
                    self.body
                )
            )

        elements.append(
            Spacer(
                1,
                0.15 * inch
            )
        )

        elements.append(
            Paragraph(
                "<b>Preventive Actions</b>",
                self.subheading
            )
        )

        for item in preventive:

            elements.append(
                Paragraph(
                    item,
                    self.body
                )
            )

        elements.append(
            Spacer(
                1,
                0.30 * inch
            )
        )

        # ==================================================
        # Overall Network Health
        # ==================================================

        elements.append(
            Paragraph(
                "Overall Network Health",
                self.heading
            )
        )

        if summary["attack_rate"] == 0:

            health = """
Overall assessment: The analysed traffic appears healthy.
No malicious activity was detected by the AI model.
Continue routine monitoring to maintain network security.
"""

        elif summary["attack_rate"] < 5:

            health = """
Overall assessment: A small amount of suspicious traffic
was detected. The network is generally stable, but the
identified events should be reviewed by the security team.
"""

        else:

            health = """
Overall assessment: Significant malicious activity was
identified. Immediate investigation and containment are
recommended to minimise operational risk.
"""

        elements.append(
            Paragraph(
                health,
                self.body
            )
        )

        elements.append(
            Spacer(
                1,
                0.35 * inch
            )
        )
                # ==================================================
        # Executive Conclusion
        # ==================================================

        elements.append(
            Paragraph(
                "Executive Conclusion",
                self.heading
            )
        )

        elements.append(
            Spacer(
                1,
                0.10 * inch
            )
        )

        if summary["attack_rate"] == 0:

            conclusion = f"""
The AI Security Intelligence Platform analysed
<b>{summary['total_records']:,}</b> network connections.

No malicious activity was detected during this assessment.

Based on the trained Stacking Ensemble model and the
observed network characteristics, the analysed traffic
appears to be healthy.

The organisation should continue routine monitoring and
maintain existing security controls.
"""

        elif summary["attack_rate"] < 5:

            conclusion = f"""
The AI Security Intelligence Platform analysed
<b>{summary['total_records']:,}</b> network connections.

<b>{summary['attacks']:,}</b> suspicious network flows
were identified.

Although the overall attack rate is relatively low
(<b>{summary['attack_rate']}%</b>), these events should
be investigated to determine whether they represent
genuine malicious activity.

The current network condition is considered stable,
with isolated security events requiring attention.
"""

        else:

            conclusion = f"""
A significant amount of malicious traffic was detected.

The observed attack rate of
<b>{summary['attack_rate']}%</b>
indicates elevated security risk.

Immediate investigation is recommended to identify
affected systems, block malicious traffic and prevent
service disruption.
"""

        elements.append(
            Paragraph(
                conclusion,
                self.body
            )
        )

        elements.append(
            Spacer(
                1,
                0.30 * inch
            )
        )

        # ==================================================
        # Report Disclaimer
        # ==================================================

        elements.append(
            Paragraph(
                "Report Disclaimer",
                self.heading
            )
        )

        disclaimer = """
This report has been automatically generated by the
AI Security Intelligence Platform (ASIP).

The assessment is based on predictions produced by the
trained Machine Learning Stacking Ensemble model using
the uploaded network traffic dataset.

Although the predictions are highly accurate, they should
be used as decision-support information and not as the
sole basis for incident response.

Security analysts are encouraged to validate all findings
using organisational security policies and additional
investigation.
"""

        elements.append(
            Paragraph(
                disclaimer,
                self.body
            )
        )

        elements.append(
            Spacer(
                1,
                0.30 * inch
            )
        )

        # ==================================================
        # Footer
        # ==================================================

        footer = Table(

            [

                ["AI Security Intelligence Platform (ASIP)"],

                ["Enterprise Cyber Security Assessment Report"],

                ["Machine Learning Powered Intrusion Detection"],

                ["Version 2.1"]

            ],

            colWidths=[6.2 * inch]

        )

        footer.setStyle(

            TableStyle(

                [

                    ("BACKGROUND",(0,0),(-1,-1),colors.HexColor("#1E3A5F")),

                    ("TEXTCOLOR",(0,0),(-1,-1),colors.white),

                    ("ALIGN",(0,0),(-1,-1),"CENTER"),

                    ("FONTNAME",(0,0),(-1,-1),"Helvetica-Bold"),

                    ("BOTTOMPADDING",(0,0),(-1,-1),8),

                    ("TOPPADDING",(0,0),(-1,-1),8)

                ]

            )

        )

        elements.append(footer)

        # ==================================================
        # Build PDF
        # ==================================================

        doc.build(elements)

        return output_path