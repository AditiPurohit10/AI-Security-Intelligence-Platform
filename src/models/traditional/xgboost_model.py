"""
XGBoost Model
-------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

XGBoost implementation using the common
training framework.
"""

from xgboost import XGBClassifier

from src.core.base_model import BaseModel
from src.core.data_loader import DataLoader
from src.core.trainer import Trainer

from src.utils.config import (
    RANDOM_STATE,
    N_JOBS,
    XGBOOST_MODEL,
    XGBOOST_METADATA
)

from src.utils.logger import logger


class XGBoostModel(BaseModel):
    """
    XGBoost Classifier.
    """

    def __init__(self):

        super().__init__(

            model_name="XGBoost",

            model_path=XGBOOST_MODEL

        )

        self.build_model()

    # =====================================================
    # Build Model
    # =====================================================

    def build_model(self):
        """
        Initialize XGBoost classifier.
        """

        self.model = XGBClassifier(

            objective="multi:softmax",

            eval_metric="mlogloss",

            random_state=RANDOM_STATE,

            n_jobs=N_JOBS,

            tree_method="hist",

            use_label_encoder=False,

            verbosity=0

        )


# =====================================================
# Hyperparameter Grid
# =====================================================

PARAM_GRID = {

    "n_estimators": [

        100,
        200,
        300

    ],

    "max_depth": [

        4,
        6,
        8

    ],

    "learning_rate": [

        0.03,
        0.05,
        0.1

    ],

    "subsample": [

        0.8,
        1.0

    ],

    "colsample_bytree": [

        0.8,
        1.0

    ],

    "gamma": [

        0,
        0.1,
        0.3

    ],

    "min_child_weight": [

        1,
        3,
        5

    ]

}


# =====================================================
# Main
# =====================================================

def main():
    """
    Train and evaluate XGBoost.
    """

    try:

        logger.info("=" * 80)
        logger.info("XGBoost Training Started")
        logger.info("=" * 80)

        logger.info("Loading training dataset...")

        X_train, y_train = DataLoader.get_train_data()

        logger.info("Loading testing dataset...")

        X_test, y_test = DataLoader.get_test_data()

        model = XGBoostModel()

        trainer = Trainer(model)

        trainer.train(

            X_train=X_train,

            y_train=y_train,

            X_test=X_test,

            y_test=y_test,

            param_grid=PARAM_GRID,

            metadata_path=XGBOOST_METADATA,

            scoring="balanced_accuracy"

        )

        logger.info("=" * 80)
        logger.info("XGBoost Training Finished Successfully")
        logger.info("=" * 80)

    except Exception:

        logger.exception(
            "XGBoost training failed."
        )

        raise


if __name__ == "__main__":

    main()