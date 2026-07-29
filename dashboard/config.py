"""
Dashboard Configuration
-------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)
"""

from pathlib import Path

# ======================================================
# Application
# ======================================================

APP_TITLE = "AI Security Intelligence Platform"

APP_ICON = "🛡️"

LAYOUT = "wide"

SIDEBAR_STATE = "expanded"

# ======================================================
# Theme
# ======================================================

PRIMARY_COLOR = "#00BFFF"

SECONDARY_COLOR = "#023E8A"

SUCCESS_COLOR = "#22C55E"

WARNING_COLOR = "#F59E0B"

DANGER_COLOR = "#EF4444"

BACKGROUND_COLOR = "#050C18"

TEXT_COLOR = "#F1F5F9"

# ======================================================
# Demo Mode
# ======================================================
# When True, the dashboard loads lightweight sample CSVs
# from data/sample/ instead of the full CICIDS 2017 data.
# Useful for Streamlit Cloud deployments without large files.

DEMO_MODE = False

# Paths
_PROJECT_ROOT = Path(__file__).resolve().parent.parent

SAMPLE_DATA_DIR = _PROJECT_ROOT / "data" / "sample"

SAMPLE_TRAFFIC_CSV = SAMPLE_DATA_DIR / "sample_traffic.csv"

SAMPLE_SCENARIO_CSV = SAMPLE_DATA_DIR / "sample_attack_scenario.csv"

# ======================================================
# Dashboard Information
# ======================================================

AUTHOR = "Aditi Purohit"

VERSION = "1.0.0"

DATASET = "CICIDS2017"

BEST_MODEL = "Stacking Ensemble"

TOTAL_ATTACKS = 12