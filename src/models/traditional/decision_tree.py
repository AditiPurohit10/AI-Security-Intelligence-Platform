"""
Decision Tree Model
-------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Decision Tree implementation using the common
training framework.
"""

from sklearn.tree import DecisionTreeClassifier

from src.core.base_model import BaseModel
from src.core.data_loader import DataLoader
from src.core.trainer import Trainer

from src.utils.config import (
    RANDOM_STATE,
    SCORING_METRIC,
    DECISION_TREE_MODEL,
    DECISION_TREE_METADATA
)

from src.utils.logger import logger


class DecisionTreeModel(BaseModel):
    """
    Decision Tree Classifier.
    """

    def __init__(self):
        super().__init__(
            model_name="DecisionTree",
            model_path=DECISION_TREE_MODEL
        )

        self.build_model()

    # =====================================================
    # Build Model
    # =====================================================

    def build_model(self):
        """
        Initialize Decision Tree classifier.
        """

        self.model = DecisionTreeClassifier(

            random_state=RANDOM_STATE,

            class_weight="balanced"

        )


# =====================================================
# Hyperparameter Grid
# =====================================================

PARAM_GRID = {

    "criterion": [

        "gini",

        "entropy"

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

        None,

        "sqrt",

        "log2"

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
    Train and evaluate the Decision Tree model.
    """

    try:

        logger.info("=" * 80)
        logger.info("Decision Tree Training Started")
        logger.info("=" * 80)

        # --------------------------------------------
        # Load Dataset
        # --------------------------------------------

        logger.info("Loading training dataset...")

        X_train, y_train = DataLoader.get_train_data()

        X_test, y_test = DataLoader.get_test_data()

        # --------------------------------------------
        # Initialize Model
        # --------------------------------------------

        model = DecisionTreeModel()

        trainer = Trainer(model)

        # --------------------------------------------
        # Train Model
        # --------------------------------------------

        trainer.train(

            X_train=X_train,

            y_train=y_train,

            X_test=X_test,

            y_test=y_test,

            param_grid=PARAM_GRID,

            metadata_path=DECISION_TREE_METADATA,

            scoring=SCORING_METRIC

        )

        logger.info("=" * 80)
        logger.info("Decision Tree Training Finished Successfully")
        logger.info("=" * 80)

    except Exception:

        logger.exception("Decision Tree training failed.")

        raise


if __name__ == "__main__":

    main()