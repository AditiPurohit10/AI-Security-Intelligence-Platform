# AI Security Intelligence Platform (ASIP)

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.x-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.9-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost-3.3-0073CF?style=for-the-badge)
![CatBoost](https://img.shields.io/badge/CatBoost-1.2-FFCA28?style=for-the-badge)
![Plotly](https://img.shields.io/badge/Plotly-5.x-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-22C55E?style=for-the-badge)

**An AI-powered cybersecurity platform for intelligent network intrusion detection,  
threat classification, and explainable ML analytics using the CICIDS 2017 dataset.**

[Features](#features) · [Architecture](#architecture) · [Results](#results) · [Installation](#installation) · [Usage](#usage) · [Deployment](#deployment)

</div>

---

## Overview

The **AI Security Intelligence Platform (ASIP)** is a production-oriented, end-to-end machine learning solution for cybersecurity operations. It automates the analysis of network traffic logs, classifies attack types across 12 categories, and surfaces insights through an interactive SOC (Security Operations Center) dashboard.

Built as a learning-to-production project that combines:
- **Machine Learning** for automated intrusion detection
- **Explainable AI (SHAP)** for analyst-friendly explanations
- **Interactive dashboards** for real-time security monitoring
- **REST APIs** (FastAPI) for integration with existing SOC tools

---

## Features

### 🧠 Machine Learning Detection
| Feature | Details |
|---------|---------|
| **Dataset** | CICIDS 2017 — 2.52 million network flow records |
| **Attack Classes** | 12 categories (BENIGN, DDoS, DoS, Bot, PortScan, etc.) |
| **Models** | Decision Tree, Random Forest, XGBoost, CatBoost, Stacking Ensemble |
| **Best Accuracy** | 99.87% (XGBoost) |
| **Best MCC** | 0.9958 (XGBoost) |

### 📊 Dashboard Capabilities
- **Live Detection** — Upload CSV or enter flow features for real-time classification
- **Model Performance** — Confusion matrices, ROC/PR curves, classification reports, radar comparisons
- **Threat Intelligence** — Attack distribution, severity scoring, trend analysis
- **Explainability** — SHAP feature importance per prediction

### 🔧 Engineering Features
- FastAPI REST backend with `/predict` endpoint
- SQLite logging of all detections
- Modular component architecture (services/views/components)
- Pre-computed ML evaluation artifacts for fast dashboard load times

---

## Architecture

```
AI-Security-Intelligence-Platform/
├── dashboard/                   # Streamlit SOC Dashboard
│   ├── app.py                   # Entry point & routing
│   ├── assets/                  # CSS, fonts, animations, logo
│   ├── components/              # Reusable UI components
│   │   ├── charts.py            # Benchmark Plotly charts
│   │   ├── eval_charts.py       # Confusion matrix, ROC, PR, radar
│   │   ├── kpi.py               # KPI cards
│   │   └── sidebar.py           # Navigation
│   ├── views/                   # Page-level view logic
│   │   ├── home.py
│   │   ├── model_performance.py # 5-tab evaluation dashboard
│   │   ├── live_detection.py
│   │   ├── threat_intelligence.py
│   │   └── about.py
│   ├── services/                # Business logic layer
│   └── utils/                   # Data loaders, helpers
├── src/                         # Core ML library
│   ├── models/                  # Training pipelines
│   ├── preprocessing/           # Feature engineering
│   ├── explainability/          # SHAP integration
│   └── api/                     # FastAPI backend
├── models/                      # Trained model artifacts (.pkl)
├── data/
│   ├── raw/                     # Original CICIDS 2017 CSV files
│   ├── processed/               # Cleaned & split datasets
│   └── sample/                  # Demo sample datasets
├── reports/
│   ├── metrics/                 # Per-model CSVs, confusion matrices
│   └── figures/                 # Saved chart exports
├── scripts/
│   └── precompute_roc_pr.py     # One-time ROC/PR pre-computation
├── docs/                        # Architecture, report, deployment guide
└── notebooks/                   # Exploratory analysis
```

---

## Results

### Model Benchmark (CICIDS 2017 Test Set — 378,110 samples)

| Model | Accuracy | Balanced Acc. | MCC | Macro F1 | Pred. Time |
|-------|----------|---------------|-----|----------|------------|
| **XGBoost** ⭐ | **99.87%** | 93.99% | **0.9958** | 92.04% | 3.65s |
| Stacking Ensemble | 99.86% | **94.27%** | 0.9954 | 91.39% | 0.48s |
| Random Forest | 99.86% | 93.27% | 0.9952 | 91.77% | 4.69s |
| Decision Tree | 99.85% | 93.10% | 0.9951 | 92.03% | 0.67s |
| CatBoost | 98.89% | 94.04% | 0.9647 | 82.00% | 0.88s |

### Attack Classes (12 categories)
`BENIGN` · `Bot` · `DDoS` · `DoS GoldenEye` · `DoS Hulk` · `DoS Slowhttptest` · `DoS Slowloris` · `FTP-Patator` · `Heartbleed` · `Infiltration` · `PortScan` · `Web Attack`

---

## Installation

### Prerequisites
- Python 3.10+
- Git

### Steps

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/AI-Security-Intelligence-Platform.git
cd AI-Security-Intelligence-Platform

# 2. Create virtual environment
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # Linux/Mac

# 3. Install dependencies
pip install -r requirements.txt

# 4. (Optional) Pre-compute ROC/PR curves
python scripts/precompute_roc_pr.py
```

> **Note:** Large model files (`random_forest.pkl` ≈ 453 MB) are tracked via Git LFS.  
> Run `git lfs pull` after cloning to download them.

---

## Usage

### Run the Dashboard

```bash
streamlit run dashboard/app.py
```

Open [http://localhost:8501](http://localhost:8501) in your browser.

### Run the API Backend (Optional)

```bash
uvicorn src.api.main:app --reload --port 8000
```

API docs available at [http://localhost:8000/docs](http://localhost:8000/docs)

### Demo with Sample Data

Sample datasets are provided in `data/sample/` for quick demonstration without the full CICIDS 2017 dataset.

---

## Deployment

See [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md) for full instructions on deploying to:
- **Streamlit Community Cloud** (recommended — free)
- **Render** (Docker-based, free tier)

---

## Tech Stack

| Category | Technologies |
|----------|-------------|
| **Language** | Python 3.10+ |
| **ML** | scikit-learn, XGBoost, CatBoost |
| **Explainability** | SHAP |
| **Dashboard** | Streamlit, Plotly |
| **Backend API** | FastAPI, Uvicorn |
| **Database** | SQLite |
| **Data** | Pandas, NumPy |
| **Reports** | ReportLab (PDF) |

---

## Dataset

**CICIDS 2017** — Canadian Institute for Cybersecurity Intrusion Detection System 2017

- **Records:** 2,830,743 total → 2,520,000 after cleaning
- **Features:** 78 raw → 48 selected
- **Source:** [UNB CIC](https://www.unb.ca/cic/datasets/ids-2017.html)
- **Split:** 60% train / 20% validation / 20% test

---

## Documentation

| Document | Description |
|----------|-------------|
| [ARCHITECTURE.md](docs/ARCHITECTURE.md) | System architecture & data flow diagram |
| [PROJECT_REPORT.md](docs/PROJECT_REPORT.md) | Full technical project report |
| [DEPLOYMENT.md](docs/DEPLOYMENT.md) | Step-by-step deployment guide |

---

## License

This project is licensed under the [MIT License](LICENSE).

---

## Author

Built as a production-oriented learning project combining Machine Learning and Cybersecurity.

**Status:** ✅ Version 1.0 — Complete