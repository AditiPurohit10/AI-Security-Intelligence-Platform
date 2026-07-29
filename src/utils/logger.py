"""
Centralized Logging Module
-------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Provides a reusable logger for the entire project.

Author:
Aditi Purohit
"""

import logging
import sys
from pathlib import Path
from logging.handlers import RotatingFileHandler

# =============================================================================
# Project Root
# =============================================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

# =============================================================================
# Log Directory
# =============================================================================

LOGS_PATH = PROJECT_ROOT / "logs"

LOGS_PATH.mkdir(parents=True, exist_ok=True)

LOG_FILE = LOGS_PATH / "project.log"

# =============================================================================
# Logger Configuration
# =============================================================================

logger = logging.getLogger("ASIP")

logger.setLevel(logging.INFO)

logger.propagate = False

# =============================================================================
# Formatter
# =============================================================================

formatter = logging.Formatter(

    fmt="%(asctime)s | %(levelname)-8s | %(name)s | "
        "%(filename)s:%(lineno)d | %(message)s",

    datefmt="%Y-%m-%d %H:%M:%S"

)

# =============================================================================
# Add Handlers Only Once
# =============================================================================

if not logger.handlers:

    # ---------------------------------------------------------
    # Console Handler
    # ---------------------------------------------------------

    console_handler = logging.StreamHandler(sys.stdout)

    console_handler.setLevel(logging.INFO)

    console_handler.setFormatter(formatter)

    # ---------------------------------------------------------
    # Rotating File Handler
    # ---------------------------------------------------------

    file_handler = RotatingFileHandler(

        LOG_FILE,

        maxBytes=5 * 1024 * 1024,

        backupCount=5,

        encoding="utf-8"

    )

    file_handler.setLevel(logging.INFO)

    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)

    logger.addHandler(file_handler)

# =============================================================================
# Helper Functions
# =============================================================================

def separator(length: int = 80):
    """
    Log a separator line.
    """

    logger.info("=" * length)


def log_title(title: str):
    """
    Log a formatted title.
    """

    separator()

    logger.info(title)

    separator()