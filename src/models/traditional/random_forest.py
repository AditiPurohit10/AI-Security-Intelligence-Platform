"""
Random Forest Model
-------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Random Forest implementation using the common
training framework.
"""

from sklearn.ensemble import RandomForestClassifier

from src.core.base_model import BaseModel
from src.core.data_loader import DataLoader
from src.core.trainer import Trainer

from src.utils.config import (
    RANDOM_STATE,
    N_JOBS,
    SCORING_METRIC,
    RANDOM_FOREST_MODEL,
    RANDOM_FOREST_METADATA
)

from src.utils.logger import logger


class RandomForestModel(BaseModel):
    """
    Random Forest classifier.
    """

    def __init__(self):

        super().__init__(

            model_name="RandomForest",

            model_path=RANDOM_FOREST_MODEL

        )

        self.build_model()

    # =====================================================
    # Build Model
    # =====================================================

    def build_model(self):

        self.model = RandomForestClassifier(

            random_state=RANDOM_STATE,

            n_jobs=N_JOBS,

            class_weight="balanced"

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

        10,
        20,
        30,
        None

    ],

    "min_samples_split": [

        2,
        5,
        10

    ],

    "min_samples_leaf": [

        1,
        2,
        4

    ],

    "max_features": [

        "sqrt",
        "log2",
        None

    ],

    "bootstrap": [

        True,
        False

    ],

    "class_weight": [

        None,
        "balanced"

    ]

}


# =====================================================
# Main
# =====================================================

def main():
    """
    Train and evaluate Random Forest.
    """

    try:

        logger.info("=" * 80)
        logger.info("Random Forest Training Started")
        logger.info("=" * 80)

        logger.info("Loading training dataset...")

        X_train, y_train = DataLoader.get_train_data()

        logger.info("Loading testing dataset...")

        X_test, y_test = DataLoader.get_test_data()

        model = RandomForestModel()

        trainer = Trainer(model)

        trainer.train(

            X_train=X_train,

            y_train=y_train,

            X_test=X_test,

            y_test=y_test,

            param_grid=PARAM_GRID,

            metadata_path=RANDOM_FOREST_METADATA,

            scoring=SCORING_METRIC

        )

        logger.info("=" * 80)
        logger.info("Random Forest Training Finished Successfully")
        logger.info("=" * 80)

    except Exception:

        logger.exception(
            "Random Forest training failed."
        )

        raise


if __name__ == "__main__":

    main()