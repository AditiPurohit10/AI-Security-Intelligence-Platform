"""
============================================================
Backend Gateway
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Provides a single entry point to backend services.
============================================================
"""

import sys
from pathlib import Path

# ==========================================================
# Project Root
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# ==========================================================
# Backend Imports
# ==========================================================

from src.inference.stacking_predictor import StackingPredictor
from src.intelligence.attack_intelligence import ThreatIntelligence


# ==========================================================
# Factory Functions
# ==========================================================

def get_predictor():
    """
    Return the trained stacking predictor.
    """
    return StackingPredictor()


def get_threat_intelligence():
    """
    Return threat intelligence engine.
    """
    return ThreatIntelligence()