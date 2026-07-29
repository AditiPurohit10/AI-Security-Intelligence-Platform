"""
Common Utility Functions
-------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Reusable helper functions used throughout the project.
"""

import json
from pathlib import Path
from typing import Any, Dict, List, Union

import joblib
import pandas as pd

from src.utils.logger import logger

PathLike = Union[str, Path]


# ==========================================================
# Directory Utilities
# ==========================================================

def create_directories(paths: List[PathLike]) -> None:
    """
    Create multiple directories.
    """

    for path in paths:

        Path(path).mkdir(

            parents=True,

            exist_ok=True

        )

    logger.info("Directories created successfully.")


# ==========================================================
# CSV Utilities
# ==========================================================

def load_csv(filepath: PathLike) -> pd.DataFrame:
    """
    Load CSV.
    """

    filepath = Path(filepath)

    logger.info(f"Loading CSV: {filepath}")

    try:

        return pd.read_csv(filepath)

    except Exception:

        logger.exception(

            f"Failed to load CSV: {filepath}"

        )

        raise


def save_csv(
    df: pd.DataFrame,
    filepath: PathLike
) -> None:
    """
    Save DataFrame to CSV.
    """

    filepath = Path(filepath)

    filepath.parent.mkdir(

        parents=True,

        exist_ok=True

    )

    try:

        df.to_csv(

            filepath,

            index=False

        )

        logger.info(f"CSV saved: {filepath}")

    except Exception:

        logger.exception(

            f"Failed to save CSV: {filepath}"

        )

        raise


# ==========================================================
# JSON Utilities
# ==========================================================

def save_json(
    data: Dict[str, Any],
    filepath: PathLike
) -> None:
    """
    Save JSON.
    """

    filepath = Path(filepath)

    filepath.parent.mkdir(

        parents=True,

        exist_ok=True

    )

    try:

        with open(

            filepath,

            "w",

            encoding="utf-8"

        ) as file:

            json.dump(

                data,

                file,

                indent=4,

                ensure_ascii=False

            )

        logger.info(f"JSON saved: {filepath}")

    except Exception:

        logger.exception(

            f"Failed to save JSON: {filepath}"

        )

        raise


def load_json(
    filepath: PathLike
) -> Dict[str, Any]:
    """
    Load JSON.
    """

    filepath = Path(filepath)

    logger.info(f"Loading JSON: {filepath}")

    try:

        with open(

            filepath,

            "r",

            encoding="utf-8"

        ) as file:

            return json.load(file)

    except Exception:

        logger.exception(

            f"Failed to load JSON: {filepath}"

        )

        raise


# ==========================================================
# Model Utilities
# ==========================================================

def save_model(
    model: Any,
    filepath: PathLike
) -> None:
    """
    Save ML model.
    """

    filepath = Path(filepath)

    filepath.parent.mkdir(

        parents=True,

        exist_ok=True

    )

    try:

        joblib.dump(

            model,

            filepath

        )

        logger.info(f"Model saved: {filepath}")

    except Exception:

        logger.exception(

            f"Failed to save model: {filepath}"

        )

        raise


def load_model(
    filepath: PathLike
) -> Any:
    """
    Load ML model.
    """

    filepath = Path(filepath)

    logger.info(f"Loading model: {filepath}")

    try:

        return joblib.load(filepath)

    except Exception:

        logger.exception(

            f"Failed to load model: {filepath}"

        )

        raise


# ==========================================================
# File Utilities
# ==========================================================

def file_exists(
    filepath: PathLike
) -> bool:
    """
    Check whether a file exists.
    """

    return Path(filepath).exists()


def delete_file(
    filepath: PathLike
) -> None:
    """
    Delete file if it exists.
    """

    filepath = Path(filepath)

    if filepath.exists():

        filepath.unlink()

        logger.info(f"Deleted: {filepath}")


# ==========================================================
# Data Utilities
# ==========================================================

def dataframe_info(
    df: pd.DataFrame
) -> Dict[str, Any]:
    """
    Return DataFrame summary.
    """

    return {

        "rows": len(df),

        "columns": len(df.columns),

        "memory_mb": round(

            df.memory_usage(deep=True).sum()

            / (1024 ** 2),

            2

        )

    }


# ==========================================================
# Misc Utilities
# ==========================================================

def timer(start_time):
    """
    Return elapsed time.
    """

    from time import time

    return round(

        time() - start_time,

        3

    )