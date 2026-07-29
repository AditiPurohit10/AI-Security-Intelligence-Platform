"""
LightGBM Model
-------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

LightGBM implementation using the common
training framework.
"""

from lightgbm import LGBMClassifier

from src.core.base_model import BaseModel
from src.core.data_loader import DataLoader
from src.core.trainer import Trainer

from src.utils.config import (
    RANDOM_STATE,
    N_JOBS,
    LIGHTGBM_MODEL,
    LIGHTGBM_METADATA
)

from src.utils.logger import logger


class LightGBMModel(BaseModel):
    """
    LightGBM Classifier.
    """

    def __init__(self):

        super().__init__(

            model_name="LightGBM",

            model_path=LIGHTGBM_MODEL

        )

        self.build_model()

    # =====================================================
    # Build Model
    # =====================================================

    def build_model(self):
        """
        Initialize LightGBM classifier.
        """

        self.model = LGBMClassifier(

            objective="multiclass",

            metric="multi_logloss",

            random_state=RANDOM_STATE,

            n_jobs=N_JOBS,

            class_weight="balanced",

            force_col_wise=True,

            verbose=-1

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

    "learning_rate": [

        0.03,

        0.05,

        0.10

    ],

    "max_depth": [

        -1,

        10,

        20

    ],

    "num_leaves": [

        31,

        63,

        127

    ],

    "subsample": [

        0.8,

        1.0

    ],

    "colsample_bytree": [

        0.8,

        1.0

    ],

    "min_child_samples": [

        20,

        50

    ],

    "reg_lambda": [

        0.0,

        1.0

    ]

}


# =====================================================
# Main
# =====================================================

def main():
    """
    Train and evaluate the LightGBM model.
    """

    try:

        logger.info("=" * 80)
        logger.info("LightGBM Training Started")
        logger.info("=" * 80)

        # -------------------------------------------------
        # Load Dataset
        # -------------------------------------------------

        logger.info("Loading training dataset...")

        X_train, y_train = DataLoader.get_train_data()

        logger.info("Loading testing dataset...")

        X_test, y_test = DataLoader.get_test_data()

        # -------------------------------------------------
        # Initialize Model
        # -------------------------------------------------

        model = LightGBMModel()

        trainer = Trainer(model)

        # -------------------------------------------------
        # Train Model
        # -------------------------------------------------

        trainer.train(

            X_train=X_train,

            y_train=y_train,

            X_test=X_test,

            y_test=y_test,

            param_grid=PARAM_GRID,

            metadata_path=LIGHTGBM_METADATA,

            scoring="balanced_accuracy"

        )

        logger.info("=" * 80)
        logger.info("LightGBM Training Finished Successfully")
        logger.info("=" * 80)

    except Exception:

        logger.exception("LightGBM training failed.")

        raise


if __name__ == "__main__":

    main()