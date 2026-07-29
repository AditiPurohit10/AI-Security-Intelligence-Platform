"""
============================================================
Formatting Utilities
------------------------------------------------------------
AI Security Intelligence Platform (ASIP)
============================================================
"""

MODEL_NAMES = {
    "DecisionTree": "Decision Tree",
    "RandomForest": "Random Forest",
    "StackingMeta": "Stacking Ensemble",
    "XGBoost": "XGBoost",
    "CatBoost": "CatBoost"
}


def format_model_name(name: str) -> str:
    """
    Convert backend model names into dashboard names.
    """
    return MODEL_NAMES.get(name, name)


def format_percentage(value: float) -> str:
    """
    Convert decimal to percentage.
    """
    return f"{value * 100:.2f}%"


def format_time(seconds: float) -> str:
    """
    Format time in seconds.
    """
    return f"{seconds:.3f} sec"


def format_training_time(seconds: float) -> str:
    """
    Format training time.
    """
    return f"{seconds:.2f} sec"


def format_mcc(value: float) -> str:
    """
    Format MCC score.
    """
    return f"{value:.4f}"