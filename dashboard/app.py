"""
============================================================
AI Security Intelligence Platform (ASIP)
Professional SOC Dashboard
============================================================
"""

import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = BASE_DIR.parent

if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st

from config import *

# ==========================================================
# Components
# ==========================================================

from components.header import show_header
from components.sidebar import show_sidebar

# ==========================================================
# Views
# ==========================================================

from views.home import show_home
from views.model_performance import show_model_performance
from views.live_detection import show_live_detection
from views.threat_intelligence import show_threat_intelligence
from views.about import show_about

# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title=APP_TITLE,
    page_icon=APP_ICON,
    layout=LAYOUT,
    initial_sidebar_state=SIDEBAR_STATE,
)

# ==========================================================
# LOAD CSS
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent

# Load all stylesheets: fonts → animations → main styles
for css_name in ("fonts.css", "animations.css", "style.css"):
    css_file = BASE_DIR / "assets" / css_name
    if css_file.exists():
        with open(css_file, "r", encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ==========================================================
# SIDEBAR
# ==========================================================

selected = show_sidebar()

# ==========================================================
# HEADER
# ==========================================================

show_header()

# ==========================================================
# ROUTING
# ==========================================================

if selected == "Dashboard":

    show_home()

elif selected == "Model Performance":

    show_model_performance()

elif selected == "Live Detection":

    show_live_detection()

elif selected == "Threat Intelligence":

    show_threat_intelligence()


elif selected == "About":

    show_about()