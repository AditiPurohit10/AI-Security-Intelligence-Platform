"""
Project Configuration File
-------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Contains all project paths, model paths,
artifacts, reports, and ML configuration.
"""

from pathlib import Path

# =============================================================================
# Project Information
# =============================================================================

PROJECT_NAME = "AI Security Intelligence Platform"
VERSION = "2.0.0"

# =============================================================================
# Project Root
# =============================================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

# =============================================================================
# Data Directories
# =============================================================================

DATA_PATH = PROJECT_ROOT / "data"

RAW_DATA_PATH = DATA_PATH / "raw"
PROCESSED_DATA_PATH = DATA_PATH / "processed"
EXTERNAL_DATA_PATH = DATA_PATH / "external"

# =============================================================================
# Dataset Paths
# =============================================================================

MERGED_DATASET = PROCESSED_DATA_PATH / "master_dataset.csv"

CLEAN_DATASET = PROCESSED_DATA_PATH / "clean_dataset.csv"

FEATURE_DATASET = PROCESSED_DATA_PATH / "feature_dataset.csv"

SELECTED_FEATURES = PROCESSED_DATA_PATH / "selected_features.csv"

TRAIN_DATA = PROCESSED_DATA_PATH / "train.csv"

VALIDATION_DATA = PROCESSED_DATA_PATH / "validation.csv"

TEST_DATA = PROCESSED_DATA_PATH / "test.csv"

BALANCED_TRAIN_DATA = PROCESSED_DATA_PATH / "balanced_train.csv"

# =============================================================================
# Models
# =============================================================================

MODELS_PATH = PROJECT_ROOT / "models"

METADATA_PATH = MODELS_PATH / "metadata"

DECISION_TREE_MODEL = MODELS_PATH / "decision_tree.pkl"

RANDOM_FOREST_MODEL = MODELS_PATH / "random_forest.pkl"

XGBOOST_MODEL = MODELS_PATH / "xgboost.pkl"

LIGHTGBM_MODEL = MODELS_PATH / "lightgbm.pkl"

CATBOOST_MODEL = MODELS_PATH / "catboost.pkl"

STACKING_MODEL = MODELS_PATH / "stacking_ensemble.pkl"

# =============================================================================
# Metadata
# =============================================================================

DECISION_TREE_METADATA = METADATA_PATH / "decision_tree.json"

RANDOM_FOREST_METADATA = METADATA_PATH / "random_forest.json"

XGBOOST_METADATA = METADATA_PATH / "xgboost.json"

LIGHTGBM_METADATA = METADATA_PATH / "lightgbm.json"

CATBOOST_METADATA = METADATA_PATH / "catboost.json"

STACKING_METADATA = METADATA_PATH / "stacking_ensemble.json"

# =============================================================================
# Artifacts
# =============================================================================

ARTIFACTS_PATH = PROJECT_ROOT / "artifacts"

LABEL_ENCODER = ARTIFACTS_PATH / "label_encoder.pkl"

SCALER = ARTIFACTS_PATH / "scaler.pkl"

FEATURE_LIST = ARTIFACTS_PATH / "selected_features.json"

# =============================================================================
# Reports
# =============================================================================

REPORTS_PATH = PROJECT_ROOT / "reports"

METRICS_PATH = REPORTS_PATH / "metrics"

FIGURES_PATH = REPORTS_PATH / "figures"

SHAP_PATH = REPORTS_PATH / "shap"

FEATURE_IMPORTANCE = METRICS_PATH / "feature_importance.csv"

MODEL_RESULTS = METRICS_PATH / "model_results.csv"

TUNING_RESULTS = REPORTS_PATH / "hyperparameter_results.json"

# =============================================================================
# Figures
# =============================================================================

CONFUSION_MATRIX_PATH = FIGURES_PATH / "confusion_matrix"

ROC_CURVE_PATH = FIGURES_PATH / "roc_curve"

FEATURE_IMPORTANCE_PLOT = FIGURES_PATH / "feature_importance.png"

# =============================================================================
# Dashboard
# =============================================================================

DASHBOARD_PATH = PROJECT_ROOT / "dashboard"

# =============================================================================
# Machine Learning Settings
# =============================================================================

RANDOM_STATE = 42

TARGET_COLUMN = "Label"

CLASSIFICATION_TYPE = "multiclass"

TEST_SIZE = 0.15

VALIDATION_SIZE = 0.15

SCORING_METRIC = "f1_weighted"

# =============================================================================
# Dataset Filtering
# =============================================================================

MIN_CLASS_SIZE = 50

# =============================================================================
# Training Configuration
# =============================================================================

USE_BALANCED_DATA = True

# =============================================================================
# Development Mode
# =============================================================================

DEVELOPMENT_MODE = True

# =============================================================================
# Hyperparameter Configuration
# =============================================================================

if DEVELOPMENT_MODE:

    CV_FOLDS = 3

    N_ITER_SEARCH = 10

    TUNING_SAMPLE_SIZE = 50000

    N_JOBS = -1

    VERBOSE = 1

else:

    CV_FOLDS = 5

    N_ITER_SEARCH = 20

    TUNING_SAMPLE_SIZE = 100000

    N_JOBS = -1

    VERBOSE = 1

# =============================================================================
# Create Directories
# =============================================================================

DIRECTORIES = [

    DATA_PATH,

    RAW_DATA_PATH,

    PROCESSED_DATA_PATH,

    EXTERNAL_DATA_PATH,

    MODELS_PATH,

    METADATA_PATH,

    ARTIFACTS_PATH,

    REPORTS_PATH,

    METRICS_PATH,

    FIGURES_PATH,

    SHAP_PATH,

    DASHBOARD_PATH

]

for directory in DIRECTORIES:

    directory.mkdir(
        parents=True,
        exist_ok=True
    )
    # =============================================================================
# Stacking Meta Model
# =============================================================================

STACKING_META_MODEL = MODELS_PATH / "stacking_meta.pkl"

STACKING_META_METADATA = METADATA_PATH / "stacking_meta.json"
STACKING_MODEL = MODELS_PATH / "stacking_ensemble.pkl"
STACKING_MODEL = MODELS_PATH / "stacking_ensemble.pkl"
# =====================================================
# Explainability
# =====================================================

EXPLAINABILITY_PATH = (
    PROJECT_ROOT
    / "artifacts"
    / "explainability"
)

EXPLAINABILITY_PATH.mkdir(
    parents=True,
    exist_ok=True
)