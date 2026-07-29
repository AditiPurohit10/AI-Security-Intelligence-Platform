"""
CatBoost Model
-------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

CatBoost implementation using the common
training framework.
"""

from catboost import CatBoostClassifier

from src.core.base_model import BaseModel
from src.core.data_loader import DataLoader
from src.core.trainer import Trainer

from src.utils.config import (
    RANDOM_STATE,
    CATBOOST_MODEL,
    CATBOOST_METADATA
)

from src.utils.logger import logger


class CatBoostModel(BaseModel):
    """
    CatBoost Classifier.
    """

    def __init__(self):

        super().__init__(

            model_name="CatBoost",

            model_path=CATBOOST_MODEL

        )

        self.build_model()

    # =====================================================
    # Build Model
    # =====================================================

    def build_model(self):
        """
        Initialize CatBoost classifier.
        """

        self.model = CatBoostClassifier(

            loss_function="MultiClass",

            eval_metric="TotalF1",

            random_seed=RANDOM_STATE,

            auto_class_weights="Balanced",

            thread_count=-1,

            verbose=0

        )


# =====================================================
# Hyperparameter Grid
# =====================================================

PARAM_GRID = {

    "iterations": [

        100,

        200,

        300

    ],

    "depth": [

        4,

        6,

        8

    ],

    "learning_rate": [

        0.03,

        0.05,

        0.10

    ],

    "l2_leaf_reg": [

        1,

        3,

        5

    ],

    "border_count": [

        32,

        64,

        128

    ],

    "random_strength": [

        1,

        2,

        5

    ]

}


# =====================================================
# Main
# =====================================================

def main():
    """
    Train and evaluate CatBoost.
    """

    try:

        logger.info("=" * 80)
        logger.info("CatBoost Training Started")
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

        model = CatBoostModel()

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

            metadata_path=CATBOOST_METADATA,

            scoring="balanced_accuracy"

        )

        logger.info("=" * 80)
        logger.info("CatBoost Training Finished Successfully")
        logger.info("=" * 80)

    except Exception:

        logger.exception("CatBoost training failed.")

        raise


if __name__ == "__main__":

    main()