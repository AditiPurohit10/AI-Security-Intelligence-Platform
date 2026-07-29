# ASIP — Deployment Guide

## Streamlit Community Cloud (Recommended — Free)

### Prerequisites
- GitHub account
- Project pushed to a public (or private) GitHub repository

### Steps

#### 1. Push to GitHub

```bash
# In your project directory
git init   # if not already a git repo
git add .
git commit -m "Initial ASIP deployment commit"
git remote add origin https://github.com/YOUR_USERNAME/AI-Security-Intelligence-Platform.git
git push -u origin main
```

> **Large files warning:** `random_forest.pkl` is ~453 MB.  
> GitHub blocks files > 100 MB. Either:
> - Use [Git LFS](https://git-lfs.com/): `git lfs track "*.pkl"`
> - Or exclude large models and use only the lightweight ones (XGBoost: 6.3 MB, CatBoost: 1.3 MB)

#### 2. Deploy on Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Click **New app**
3. Connect your GitHub repository
4. Set **Main file path** to: `dashboard/app.py`
5. Click **Deploy**

Streamlit Cloud will automatically install from `requirements.txt`.

#### 3. Streamlit Configuration

The `.streamlit/config.toml` file is already included and configures:
- Dark theme matching the ASIP design
- Wide layout
- Server settings for cloud deployment

---

## Render (Docker-based Alternative)

### Steps

#### 1. Create a `render.yaml` in the project root:

```yaml
services:
  - type: web
    name: asip-dashboard
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: streamlit run dashboard/app.py --server.port $PORT --server.address 0.0.0.0
    envVars:
      - key: PYTHON_VERSION
        value: 3.10.0
```

#### 2. Deploy on Render

1. Go to [render.com](https://render.com)
2. Click **New → Web Service**
3. Connect your GitHub repository
4. Render will detect `render.yaml` automatically
5. Click **Create Web Service**

---

## Environment Variables

No API keys or secrets are required for the core dashboard. If you add external integrations (VirusTotal, etc.), create a `.streamlit/secrets.toml` file locally:

```toml
[virustotal]
api_key = "your_api_key_here"
```

This file is in `.gitignore` — never commit secrets.

---

## Requirements

The `requirements.txt` contains all necessary dependencies. Key ones:

```
streamlit
plotly
pandas
numpy
scikit-learn
xgboost
catboost
shap
fastapi
uvicorn
streamlit-option-menu
reportlab
```

---

## Troubleshooting

| Issue | Fix |
|-------|-----|
| `FileNotFoundError: model_results.csv` | Ensure `reports/metrics/model_results.csv` is committed |
| Large pkl files blocked by GitHub | Use Git LFS or exclude from repo |
| Streamlit Cloud timeout | Large models may exceed memory limits — use XGBoost/CatBoost only |
| ROC curves not showing | Run `python scripts/precompute_roc_pr.py` and commit the output CSVs |
