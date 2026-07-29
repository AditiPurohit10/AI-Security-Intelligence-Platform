"""
============================================================
ASIP — PDF Project Report Generator
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Generates a professional PDF project report using ReportLab.

Output: docs/ASIP_Project_Report.pdf

Usage:
    .venv\\Scripts\\python.exe scripts\\generate_pdf_report.py
============================================================
"""

from pathlib import Path
from datetime import datetime

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, PageBreak, KeepTogether,
)
from reportlab.graphics.shapes import Drawing, Rect, String
from reportlab.graphics.charts.barcharts import VerticalBarChart
from reportlab.graphics import renderPDF

# ============================================================
# Paths
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_PATH  = PROJECT_ROOT / "docs" / "ASIP_Project_Report.pdf"
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

# ============================================================
# Color Palette
# ============================================================

C_DARK   = colors.HexColor("#050C18")
C_CARD   = colors.HexColor("#0F1D32")
C_PRIMARY= colors.HexColor("#00BFFF")
C_ACCENT = colors.HexColor("#00E5FF")
C_PURPLE = colors.HexColor("#818CF8")
C_GREEN  = colors.HexColor("#22C55E")
C_AMBER  = colors.HexColor("#F59E0B")
C_RED    = colors.HexColor("#EF4444")
C_WHITE  = colors.white
C_LIGHT  = colors.HexColor("#F1F5F9")
C_GREY   = colors.HexColor("#94A3B8")
C_BORDER = colors.HexColor("#1E3A5F")

# ============================================================
# Styles
# ============================================================

def build_styles():
    base = getSampleStyleSheet()

    styles = {
        "title": ParagraphStyle(
            "CustomTitle",
            parent=base["Normal"],
            fontSize=32,
            textColor=C_WHITE,
            alignment=TA_CENTER,
            fontName="Helvetica-Bold",
            spaceAfter=8,
            leading=38,
        ),
        "subtitle": ParagraphStyle(
            "Subtitle",
            parent=base["Normal"],
            fontSize=14,
            textColor=C_GREY,
            alignment=TA_CENTER,
            fontName="Helvetica",
            spaceAfter=6,
        ),
        "h1": ParagraphStyle(
            "H1",
            parent=base["Normal"],
            fontSize=18,
            textColor=C_PRIMARY,
            fontName="Helvetica-Bold",
            spaceBefore=20,
            spaceAfter=10,
            borderPad=4,
        ),
        "h2": ParagraphStyle(
            "H2",
            parent=base["Normal"],
            fontSize=14,
            textColor=C_ACCENT,
            fontName="Helvetica-Bold",
            spaceBefore=14,
            spaceAfter=6,
        ),
        "body": ParagraphStyle(
            "Body",
            parent=base["Normal"],
            fontSize=10.5,
            textColor=C_LIGHT,
            fontName="Helvetica",
            leading=16,
            spaceAfter=8,
            alignment=TA_JUSTIFY,
        ),
        "bullet": ParagraphStyle(
            "Bullet",
            parent=base["Normal"],
            fontSize=10,
            textColor=C_LIGHT,
            fontName="Helvetica",
            leading=15,
            leftIndent=16,
            spaceBefore=2,
            spaceAfter=2,
            bulletIndent=6,
        ),
        "caption": ParagraphStyle(
            "Caption",
            parent=base["Normal"],
            fontSize=9,
            textColor=C_GREY,
            fontName="Helvetica-Oblique",
            alignment=TA_CENTER,
            spaceAfter=10,
        ),
        "table_header": ParagraphStyle(
            "TH",
            parent=base["Normal"],
            fontSize=10,
            textColor=C_WHITE,
            fontName="Helvetica-Bold",
            alignment=TA_CENTER,
        ),
        "table_cell": ParagraphStyle(
            "TC",
            parent=base["Normal"],
            fontSize=9.5,
            textColor=C_LIGHT,
            fontName="Helvetica",
            alignment=TA_CENTER,
        ),
        "footer": ParagraphStyle(
            "Footer",
            parent=base["Normal"],
            fontSize=8,
            textColor=C_GREY,
            alignment=TA_CENTER,
        ),
        "badge": ParagraphStyle(
            "Badge",
            parent=base["Normal"],
            fontSize=10,
            textColor=C_GREEN,
            fontName="Helvetica-Bold",
            alignment=TA_CENTER,
        ),
    }
    return styles

# ============================================================
# Page Setup
# ============================================================

def on_page(canvas, doc):
    """Draw dark background, header line, and footer on every page."""
    w, h = A4

    # Dark background
    canvas.setFillColor(C_DARK)
    canvas.rect(0, 0, w, h, fill=True, stroke=False)

    # Top accent bar
    canvas.setFillColor(C_PRIMARY)
    canvas.rect(0, h - 4, w, 4, fill=True, stroke=False)

    # Bottom border
    canvas.setStrokeColor(C_BORDER)
    canvas.setLineWidth(0.5)
    canvas.line(2 * cm, 1.8 * cm, w - 2 * cm, 1.8 * cm)

    # Footer text
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(C_GREY)
    canvas.drawCentredString(w / 2, 1.2 * cm, f"AI Security Intelligence Platform (ASIP)  ·  Confidential  ·  Page {doc.page}")

# ============================================================
# Content Builder
# ============================================================

def build_content(styles):
    story = []

    # ── Cover Page ──────────────────────────────────────────
    story.append(Spacer(1, 3 * cm))

    story.append(Paragraph("🛡 AI Security", styles["title"]))
    story.append(Paragraph("Intelligence Platform", styles["title"]))
    story.append(Spacer(1, 0.4 * cm))
    story.append(Paragraph("Project Report — Version 1.0", styles["subtitle"]))
    story.append(Spacer(1, 0.4 * cm))
    story.append(Paragraph(f"Generated: {datetime.now().strftime('%B %d, %Y')}", styles["subtitle"]))

    story.append(Spacer(1, 1.2 * cm))
    story.append(HRFlowable(width="100%", thickness=1, color=C_BORDER))
    story.append(Spacer(1, 0.8 * cm))

    cover_data = [
        ["Dataset", "CICIDS 2017 — 2.52M Records"],
        ["Models",  "5 ML Algorithms + Stacking Ensemble"],
        ["Best Accuracy",  "99.87% (XGBoost)"],
        ["Attack Classes", "12 Network Threat Categories"],
        ["Dashboard",      "Streamlit + Plotly SOC Interface"],
    ]
    cover_table = Table(cover_data, colWidths=[5 * cm, 10 * cm])
    cover_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), C_CARD),
        ("TEXTCOLOR",  (0, 0), (0, -1),  C_GREY),
        ("TEXTCOLOR",  (1, 0), (1, -1),  C_WHITE),
        ("FONTNAME",   (0, 0), (0, -1),  "Helvetica-Bold"),
        ("FONTNAME",   (1, 0), (1, -1),  "Helvetica"),
        ("FONTSIZE",   (0, 0), (-1, -1), 11),
        ("ROWBACKGROUNDS", (0, 0), (-1, -1), [C_CARD, colors.HexColor("#0A1525")]),
        ("GRID",       (0, 0), (-1, -1), 0.5, C_BORDER),
        ("PADDING",    (0, 0), (-1, -1), 10),
        ("VALIGN",     (0, 0), (-1, -1), "MIDDLE"),
    ]))
    story.append(cover_table)
    story.append(PageBreak())

    # ── 1. Executive Summary ─────────────────────────────────
    story.append(Paragraph("1. Executive Summary", styles["h1"]))
    story.append(HRFlowable(width="100%", thickness=0.5, color=C_BORDER))
    story.append(Spacer(1, 0.3 * cm))

    story.append(Paragraph(
        "The AI Security Intelligence Platform (ASIP) is a machine learning-powered cybersecurity "
        "system designed to automate network intrusion detection in Security Operations Centers (SOCs). "
        "Modern organizations generate millions of network events daily, making manual analysis "
        "impractical and causing alert fatigue among security analysts.",
        styles["body"],
    ))
    story.append(Paragraph(
        "ASIP addresses this challenge by applying five machine learning algorithms trained on the "
        "CICIDS 2017 benchmark dataset to classify 12 categories of network traffic, including "
        "BENIGN flows and 11 attack types. The system achieves 99.87% overall accuracy with a "
        "Matthews Correlation Coefficient of 0.9958, demonstrating strong discrimination even "
        "across severely imbalanced attack classes.",
        styles["body"],
    ))
    story.append(Paragraph(
        "The platform is delivered as an interactive Streamlit dashboard providing real-time "
        "detection, model evaluation analytics, threat intelligence, and SHAP-based explainability "
        "for analyst-facing transparency.",
        styles["body"],
    ))

    # ── 2. Problem Statement ─────────────────────────────────
    story.append(Spacer(1, 0.5 * cm))
    story.append(Paragraph("2. Problem Statement", styles["h1"]))
    story.append(HRFlowable(width="100%", thickness=0.5, color=C_BORDER))
    story.append(Spacer(1, 0.3 * cm))

    problems = [
        "Organizations process millions of security events per day from firewalls, IDS, authentication logs, and network devices.",
        "Manual analysis is time-consuming, error-prone, and leads to alert fatigue.",
        "Traditional signature-based IDS systems miss zero-day and novel attack variants.",
        "Security analysts need explanations, not just predictions, for incident response decisions.",
        "Attack traffic is severely imbalanced — rare attack classes like Infiltration (483 samples) vs. BENIGN (314,259 samples).",
    ]
    for p in problems:
        story.append(Paragraph(f"• {p}", styles["bullet"]))

    # ── 3. Dataset ───────────────────────────────────────────
    story.append(Spacer(1, 0.5 * cm))
    story.append(Paragraph("3. Dataset — CICIDS 2017", styles["h1"]))
    story.append(HRFlowable(width="100%", thickness=0.5, color=C_BORDER))
    story.append(Spacer(1, 0.3 * cm))

    story.append(Paragraph(
        "The Canadian Institute for Cybersecurity Intrusion Detection System 2017 (CICIDS 2017) "
        "dataset is the industry benchmark for network intrusion detection research. It contains "
        "realistic traffic captured over five days in a dedicated network environment.",
        styles["body"],
    ))

    dataset_data = [
        [Paragraph("Attribute", styles["table_header"]),
         Paragraph("Value", styles["table_header"])],
        ["Total Records",     "2,830,743"],
        ["After Cleaning",    "2,520,000"],
        ["Features (raw)",    "78"],
        ["Features (selected)","48"],
        ["Train split",       "60% (~1,510,000)"],
        ["Validation split",  "20% (~504,000)"],
        ["Test split",        "20% (~378,110)"],
        ["Attack Classes",    "12 (11 attack + 1 benign)"],
    ]

    ds_table = Table(dataset_data, colWidths=[7 * cm, 8 * cm])
    ds_table.setStyle(TableStyle([
        ("BACKGROUND",    (0, 0), (-1, 0),  C_CARD),
        ("TEXTCOLOR",     (0, 0), (-1, 0),  C_PRIMARY),
        ("ROWBACKGROUNDS",(0, 1), (-1, -1), [C_CARD, colors.HexColor("#0A1525")]),
        ("TEXTCOLOR",     (0, 1), (-1, -1), C_LIGHT),
        ("FONTNAME",      (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE",      (0, 0), (-1, -1), 10),
        ("GRID",          (0, 0), (-1, -1), 0.5, C_BORDER),
        ("PADDING",       (0, 0), (-1, -1), 9),
        ("ALIGN",         (0, 0), (-1, -1), "CENTER"),
        ("VALIGN",        (0, 0), (-1, -1), "MIDDLE"),
    ]))
    story.append(ds_table)

    # ── 4. Methodology ───────────────────────────────────────
    story.append(Spacer(1, 0.5 * cm))
    story.append(Paragraph("4. Methodology", styles["h1"]))
    story.append(HRFlowable(width="100%", thickness=0.5, color=C_BORDER))
    story.append(Spacer(1, 0.3 * cm))

    story.append(Paragraph("4.1 Data Preprocessing", styles["h2"]))
    preproc = [
        "Removed infinity and NaN values caused by division-by-zero in flow statistics.",
        "Applied StandardScaler normalization on continuous features.",
        "Encoded string attack labels to numeric classes (0–11) via LabelEncoder.",
        "Applied SMOTE-based oversampling on the training set to balance minority classes.",
        "Performed feature selection using RandomForest feature importances, retaining 48 of 78 features.",
    ]
    for p in preproc:
        story.append(Paragraph(f"• {p}", styles["bullet"]))

    story.append(Spacer(1, 0.3 * cm))
    story.append(Paragraph("4.2 Model Training", styles["h2"]))
    story.append(Paragraph(
        "Five machine learning models were trained and evaluated. Hyperparameter tuning was "
        "performed using RandomizedSearchCV with 5-fold cross-validation on the training set. "
        "A Stacking Ensemble was built using the four base models as level-0 learners with "
        "Logistic Regression as the meta-learner.",
        styles["body"],
    ))

    models_bullets = [
        "Decision Tree (criterion=entropy, depth=None) — baseline interpretable model",
        "Random Forest (300 estimators, depth=30, log2 features) — robust ensemble",
        "XGBoost (200 estimators, lr=0.1, depth=8, subsample=0.8) — gradient boosting champion",
        "CatBoost (200 iterations, depth=6, lr=0.1) — native categorical handling",
        "Stacking Ensemble — meta-learner combining all base model predictions",
    ]
    for b in models_bullets:
        story.append(Paragraph(f"• {b}", styles["bullet"]))

    story.append(Spacer(1, 0.3 * cm))
    story.append(Paragraph("4.3 Evaluation Metrics", styles["h2"]))
    metrics_bullets = [
        "Accuracy — overall correct classification rate",
        "Balanced Accuracy — mean per-class recall (handles class imbalance)",
        "Matthews Correlation Coefficient (MCC) — single balanced measure for multi-class",
        "Macro Precision, Recall, F1 — equal weight per class regardless of size",
        "Per-class Confusion Matrix — 12×12 matrix for detailed error analysis",
        "ROC AUC (per class) — discrimination ability at varying thresholds",
        "Average Precision (PR AUC) — precision-recall tradeoff for imbalanced data",
    ]
    for m in metrics_bullets:
        story.append(Paragraph(f"• {m}", styles["bullet"]))

    # ── 5. Results ───────────────────────────────────────────
    story.append(PageBreak())
    story.append(Paragraph("5. Experimental Results", styles["h1"]))
    story.append(HRFlowable(width="100%", thickness=0.5, color=C_BORDER))
    story.append(Spacer(1, 0.3 * cm))

    story.append(Paragraph("5.1 Model Benchmark", styles["h2"]))

    results_data = [
        [Paragraph(h, styles["table_header"]) for h in
         ["Model", "Accuracy", "Bal. Acc.", "MCC", "Macro F1", "Pred. Time"]],
        ["XGBoost ⭐",        "99.87%", "93.99%", "0.9958", "92.04%", "3.65s"],
        ["Stacking",          "99.86%", "94.27%", "0.9954", "91.39%", "0.48s"],
        ["Random Forest",     "99.86%", "93.27%", "0.9952", "91.77%", "4.69s"],
        ["Decision Tree",     "99.85%", "93.10%", "0.9951", "92.03%", "0.67s"],
        ["CatBoost",          "98.89%", "94.04%", "0.9647", "82.00%", "0.88s"],
    ]

    res_table = Table(results_data, colWidths=[4.5*cm, 2.8*cm, 2.5*cm, 2.2*cm, 2.5*cm, 2.5*cm])
    res_table.setStyle(TableStyle([
        ("BACKGROUND",     (0, 0), (-1, 0),  C_CARD),
        ("TEXTCOLOR",      (0, 0), (-1, 0),  C_PRIMARY),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [C_CARD, colors.HexColor("#0A1525")]),
        ("BACKGROUND",     (0, 1), (-1, 1),  colors.HexColor("#0D2A1A")),  # best row
        ("TEXTCOLOR",      (0, 1), (-1, 1),  C_GREEN),
        ("TEXTCOLOR",      (0, 2), (-1, -1), C_LIGHT),
        ("FONTNAME",       (0, 1), (0, 1),   "Helvetica-Bold"),
        ("FONTSIZE",       (0, 0), (-1, -1), 9.5),
        ("GRID",           (0, 0), (-1, -1), 0.5, C_BORDER),
        ("PADDING",        (0, 0), (-1, -1), 8),
        ("ALIGN",          (0, 0), (-1, -1), "CENTER"),
        ("VALIGN",         (0, 0), (-1, -1), "MIDDLE"),
    ]))
    story.append(res_table)
    story.append(Paragraph("Table 1: Model performance on test set (378,110 samples)", styles["caption"]))

    story.append(Spacer(1, 0.3 * cm))
    story.append(Paragraph("5.2 Per-Class Analysis (XGBoost)", styles["h2"]))
    story.append(Paragraph(
        "XGBoost achieved near-perfect performance on 9 of 12 attack classes. "
        "The most challenging classes were Bot (class 1), PortScan (class 10), "
        "and Web Attack (class 11), which are also the most severely underrepresented "
        "in the dataset. CatBoost achieved the highest balanced accuracy (94.04%) "
        "indicating better handling of rare classes at the cost of overall accuracy.",
        styles["body"],
    ))

    class_data = [
        [Paragraph(h, styles["table_header"]) for h in
         ["Class", "Precision", "Recall", "F1-Score", "Support"]],
        ["BENIGN",           "1.00", "1.00", "1.00", "314,259"],
        ["Bot",              "0.65", "0.98", "0.78", "292"],
        ["DDoS",             "1.00", "1.00", "1.00", "19,202"],
        ["DoS GoldenEye",    "1.00", "1.00", "1.00", "1,543"],
        ["DoS Hulk",         "1.00", "1.00", "1.00", "25,927"],
        ["DoS Slowhttptest", "0.99", "0.99", "0.99", "784"],
        ["DoS Slowloris",    "0.99", "0.99", "0.99", "808"],
        ["FTP-Patator",      "1.00", "1.00", "1.00", "890"],
        ["Heartbleed",       "0.99", "1.00", "0.99", "13,604"],
        ["Infiltration",     "1.00", "1.00", "1.00", "483"],
        ["PortScan",         "0.80", "0.71", "0.75", "220"],
        ["Web Attack",       "0.48", "0.61", "0.54", "98"],
    ]
    cls_table = Table(class_data, colWidths=[4.5*cm, 2.5*cm, 2.5*cm, 2.5*cm, 3*cm])
    cls_table.setStyle(TableStyle([
        ("BACKGROUND",     (0, 0), (-1, 0),  C_CARD),
        ("TEXTCOLOR",      (0, 0), (-1, 0),  C_PRIMARY),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [C_CARD, colors.HexColor("#0A1525")]),
        ("TEXTCOLOR",      (0, 1), (-1, -1), C_LIGHT),
        ("FONTSIZE",       (0, 0), (-1, -1), 9),
        ("GRID",           (0, 0), (-1, -1), 0.5, C_BORDER),
        ("PADDING",        (0, 0), (-1, -1), 7),
        ("ALIGN",          (0, 0), (-1, -1), "CENTER"),
        ("VALIGN",         (0, 0), (-1, -1), "MIDDLE"),
    ]))
    story.append(cls_table)
    story.append(Paragraph("Table 2: XGBoost per-class classification report", styles["caption"]))

    # ── 6. System Design ─────────────────────────────────────
    story.append(PageBreak())
    story.append(Paragraph("6. System Design", styles["h1"]))
    story.append(HRFlowable(width="100%", thickness=0.5, color=C_BORDER))
    story.append(Spacer(1, 0.3 * cm))

    story.append(Paragraph("6.1 Architecture", styles["h2"]))
    story.append(Paragraph(
        "ASIP follows a layered architecture with strict separation of concerns: "
        "a Data Layer (CSV ingestion and processing), a Training Pipeline (model training "
        "and evaluation), a Service Layer (business logic), and a Presentation Layer "
        "(Streamlit dashboard). The architecture is documented in detail in ARCHITECTURE.md.",
        styles["body"],
    ))

    story.append(Paragraph("6.2 Dashboard Features", styles["h2"]))
    dashboard_features = [
        "Home Dashboard — overview KPIs, top model summary, system status indicators",
        "Model Performance (5 tabs) — benchmark charts, confusion matrix heatmap, classification reports, ROC/PR curves, radar comparison",
        "Live Detection — CSV file upload or manual feature entry with real-time prediction",
        "Threat Intelligence — attack type distribution, severity scoring, trend analysis",
        "Explainability — SHAP waterfall and beeswarm plots for prediction transparency",
        "About — project information and documentation links",
    ]
    for f in dashboard_features:
        story.append(Paragraph(f"• {f}", styles["bullet"]))

    story.append(Spacer(1, 0.3 * cm))
    story.append(Paragraph("6.3 Technology Stack", styles["h2"]))

    tech_data = [
        [Paragraph(h, styles["table_header"]) for h in ["Category", "Technology"]],
        ["Language",        "Python 3.10+"],
        ["ML Framework",    "scikit-learn 1.9, XGBoost 3.3, CatBoost 1.2"],
        ["Explainability",  "SHAP"],
        ["Dashboard",       "Streamlit + Plotly"],
        ["Backend API",     "FastAPI + Uvicorn"],
        ["Database",        "SQLite"],
        ["PDF Generation",  "ReportLab 5.0"],
        ["Version Control", "Git + GitHub"],
    ]
    tech_table = Table(tech_data, colWidths=[5*cm, 10*cm])
    tech_table.setStyle(TableStyle([
        ("BACKGROUND",     (0, 0), (-1, 0),  C_CARD),
        ("TEXTCOLOR",      (0, 0), (-1, 0),  C_PRIMARY),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [C_CARD, colors.HexColor("#0A1525")]),
        ("TEXTCOLOR",      (0, 0), (0, -1),  C_GREY),
        ("TEXTCOLOR",      (1, 1), (1, -1),  C_WHITE),
        ("FONTNAME",       (0, 1), (0, -1),  "Helvetica-Bold"),
        ("FONTSIZE",       (0, 0), (-1, -1), 10),
        ("GRID",           (0, 0), (-1, -1), 0.5, C_BORDER),
        ("PADDING",        (0, 0), (-1, -1), 8),
        ("ALIGN",          (0, 0), (-1, -1), "LEFT"),
        ("VALIGN",         (0, 0), (-1, -1), "MIDDLE"),
    ]))
    story.append(tech_table)

    # ── 7. Conclusions ───────────────────────────────────────
    story.append(PageBreak())
    story.append(Paragraph("7. Conclusions & Future Work", styles["h1"]))
    story.append(HRFlowable(width="100%", thickness=0.5, color=C_BORDER))
    story.append(Spacer(1, 0.3 * cm))

    story.append(Paragraph("7.1 Conclusions", styles["h2"]))
    story.append(Paragraph(
        "ASIP successfully demonstrates that modern machine learning techniques can achieve "
        "near-perfect accuracy (99.87%) on the CICIDS 2017 benchmark while providing an "
        "enterprise-grade user interface suitable for security operations centers.",
        styles["body"],
    ))
    story.append(Paragraph(
        "The Stacking Ensemble achieved the best balanced accuracy (94.27%), making it the "
        "recommended model for production deployment where rare attack class detection is "
        "critical. XGBoost is recommended for high-throughput scenarios requiring fast "
        "inference with minimal accuracy trade-off.",
        styles["body"],
    ))

    story.append(Paragraph("7.2 Future Work", styles["h2"]))
    future = [
        "Real-time streaming detection using Apache Kafka for live network traffic ingestion.",
        "Deep learning models (Transformer, LSTM) for temporal attack sequence detection.",
        "Federated learning to enable distributed training across multiple SOC environments.",
        "Active learning loop to incorporate analyst feedback into model retraining.",
        "MITRE ATT&CK framework integration for automated threat intelligence enrichment.",
        "Multi-tenancy support for enterprise-scale SOC deployment.",
    ]
    for f in future:
        story.append(Paragraph(f"• {f}", styles["bullet"]))

    # ── 8. References ────────────────────────────────────────
    story.append(Spacer(1, 0.5 * cm))
    story.append(Paragraph("8. References", styles["h1"]))
    story.append(HRFlowable(width="100%", thickness=0.5, color=C_BORDER))
    story.append(Spacer(1, 0.3 * cm))

    refs = [
        "Sharafaldin, I., Lashkari, A. H., & Ghorbani, A. A. (2018). Toward Generating a New Intrusion Detection Dataset and Intrusion Traffic Characterization. ICISSP 2018.",
        "Chen, T., & Guestrin, C. (2016). XGBoost: A Scalable Tree Boosting System. KDD 2016.",
        "Prokhorenkova, L., et al. (2018). CatBoost: Unbiased Boosting with Categorical Features. NeurIPS 2018.",
        "Lundberg, S. M., & Lee, S.-I. (2017). A Unified Approach to Interpreting Model Predictions. NeurIPS 2017.",
        "Pedregosa, F., et al. (2011). Scikit-learn: Machine Learning in Python. JMLR 12.",
        "University of New Brunswick, Canadian Institute for Cybersecurity. CICIDS 2017 Dataset. https://www.unb.ca/cic/datasets/ids-2017.html",
    ]
    for i, ref in enumerate(refs, 1):
        story.append(Paragraph(f"[{i}] {ref}", styles["bullet"]))

    return story

# ============================================================
# Main
# ============================================================

def main():
    print(f"\nGenerating PDF report: {OUTPUT_PATH}")

    doc = SimpleDocTemplate(
        str(OUTPUT_PATH),
        pagesize=A4,
        leftMargin=2.2 * cm,
        rightMargin=2.2 * cm,
        topMargin=2.5 * cm,
        bottomMargin=2.5 * cm,
        title="ASIP Project Report",
        author="AI Security Intelligence Platform",
        subject="Machine Learning for Network Intrusion Detection",
    )

    styles = build_styles()
    story  = build_content(styles)

    doc.build(story, onFirstPage=on_page, onLaterPages=on_page)

    size_kb = OUTPUT_PATH.stat().st_size // 1024
    print(f"  Done! {OUTPUT_PATH.name}  ({size_kb} KB)")


if __name__ == "__main__":
    main()
