# ASIP — System Architecture

## Overview

The AI Security Intelligence Platform (ASIP) is built as a layered, modular system with clear separation between data ingestion, ML inference, business logic, and the user interface.

---

## Architecture Diagram

```mermaid
flowchart TD
    subgraph DATA["📦 Data Layer"]
        D1[CICIDS 2017\nRaw CSV Files]
        D2[Preprocessing\nPipeline]
        D3[Feature\nEngineering]
        D4[Train / Val /\nTest Split]
        D1 --> D2 --> D3 --> D4
    end

    subgraph TRAIN["🧠 Training Pipeline"]
        T1[Decision Tree]
        T2[Random Forest]
        T3[XGBoost]
        T4[CatBoost]
        T5[Stacking\nEnsemble]
        D4 --> T1 & T2 & T3 & T4
        T1 & T2 & T3 & T4 --> T5
    end

    subgraph ARTIFACTS["📁 Model Artifacts"]
        A1[".pkl Model Files\nmodels/"]
        A2["Confusion Matrices\nreports/metrics/"]
        A3["Classification Reports\nreports/metrics/"]
        A4["ROC / PR Curves\nreports/metrics/"]
        A5["SHAP Values\nreports/shap/"]
        TRAIN --> A1
        TRAIN --> A2 & A3 & A4 & A5
    end

    subgraph BACKEND["⚙️ Backend (FastAPI)"]
        B1["/predict Endpoint"]
        B2["Model Loader\nService"]
        B3["Prediction\nService"]
        B4["SQLite\nLogging"]
        B1 --> B2 --> B3 --> B4
    end

    subgraph DASHBOARD["🖥️ Streamlit Dashboard"]
        direction TB
        UI1["🏠 Home\nOverview & KPIs"]
        UI2["📊 Model Performance\n5 Analysis Tabs"]
        UI3["🛡️ Live Detection\nCSV / Manual Input"]
        UI4["🚨 Threat Intelligence\nAttack Analytics"]
        UI5["🧬 Explainability\nSHAP Charts"]
    end

    subgraph SERVICES["🔗 Service Layer"]
        S1[BenchmarkService]
        S2[PredictorService]
        S3[IntelligenceService]
        S4[SHAPService]
        S5[ReportService]
    end

    A1 --> B2
    A1 --> S2
    A2 & A3 & A4 --> S1
    A5 --> S4

    S1 --> UI2
    S2 --> UI3
    S3 --> UI4
    S4 --> UI5

    SERVICES --> DASHBOARD

    USER["👤 Security Analyst"]
    USER -->|Browser| DASHBOARD
    USER -->|HTTP| BACKEND
```

---

## Data Flow

### 1. Offline Training Flow

```
CICIDS 2017 CSVs
    → Preprocessing (clean, normalize, encode labels)
    → Feature Engineering (48 selected features)
    → Train/Val/Test Split (60/20/20)
    → Model Training (5 algorithms)
    → Hyperparameter Tuning (GridSearchCV / RandomSearch)
    → Model Serialization (.pkl)
    → Evaluation Artifact Generation
        ├── confusion_matrix.csv (per model)
        ├── classification_report.txt (per model)
        ├── roc_curves.csv (pre-computed)
        └── pr_curves.csv (pre-computed)
```

### 2. Live Inference Flow

```
User Input (CSV or manual features)
    → Input Validation (Streamlit)
    → Feature Alignment (same 48 features as training)
    → Model Inference (XGBoost / selected model)
    → Label Decode (0-11 → attack name)
    → Risk Score Calculation
    → SHAP Explanation Generation
    → Result Display (prediction card + SHAP chart)
    → SQLite Log Entry
```

### 3. Dashboard Load Flow

```
Dashboard App Startup
    → Load CSS (fonts, animations, style)
    → Read model_results.csv (benchmark summary)
    → Read confusion matrices (on tab open)
    → Read ROC/PR CSVs (on tab open)
    → Render Plotly charts (interactive)
```

---

## Component Map

| Layer | Module | Responsibility |
|-------|--------|---------------|
| **UI — Views** | `views/home.py` | Overview KPIs, top models, system status |
| | `views/model_performance.py` | 5-tab evaluation dashboard |
| | `views/live_detection.py` | Real-time prediction interface |
| | `views/threat_intelligence.py` | Attack analytics & trends |
| | `views/about.py` | Project information |
| **UI — Components** | `components/eval_charts.py` | CM heatmap, ROC, PR, radar |
| | `components/charts.py` | Benchmark bar charts |
| | `components/kpi.py` | KPI metric cards |
| | `components/sidebar.py` | Navigation menu |
| | `components/header.py` | Branded header |
| **Service Layer** | `services/benchmark_service.py` | Model metrics business logic |
| | `services/predictor_service.py` | Inference orchestration |
| | `services/shap_service.py` | Explainability |
| | `services/report_service.py` | Report generation |
| **Data Layer** | `utils/data_loader.py` | CSV/metrics loading |
| | `utils/formatting.py` | Display formatting |
| **ML Core** | `src/models/` | Training pipelines |
| | `src/preprocessing/` | Data cleaning pipeline |
| | `src/explainability/` | SHAP integration |
| | `src/api/` | FastAPI REST endpoints |

---

## Attack Class Taxonomy

```
Network Traffic
├── BENIGN (class 0)         — Normal traffic
├── Bot (class 1)            — Botnet C&C communication
├── DDoS (class 2)           — Distributed Denial of Service
├── DoS Attacks
│   ├── DoS GoldenEye (3)    — HTTP DoS
│   ├── DoS Hulk (4)         — HTTP flood
│   ├── DoS Slowhttptest (5) — Slow POST
│   └── DoS Slowloris (6)    — Slow GET headers
├── FTP-Patator (7)          — FTP brute force
├── Heartbleed (8)           — OpenSSL vulnerability exploit
├── Infiltration (9)         — Advanced persistent threat
├── PortScan (10)            — Network reconnaissance
└── Web Attack (11)          — SQL injection, XSS, etc.
```

---

## Technology Decisions

| Decision | Rationale |
|----------|-----------|
| **Streamlit** for dashboard | Fast iteration, Python-native, no JavaScript required |
| **Plotly** for charts | Interactive, dark-mode capable, Streamlit integration |
| **XGBoost** as primary | Best accuracy (99.87%) with fast inference |
| **Stacking Ensemble** as secondary | Best balanced accuracy across rare attack classes |
| **Pre-computed eval artifacts** | Dashboard loads instantly without re-running inference |
| **SQLite** for logging | Zero-config, file-based, sufficient for SOC demo use |
| **SHAP** for explainability | Industry standard, model-agnostic, plot-ready |
