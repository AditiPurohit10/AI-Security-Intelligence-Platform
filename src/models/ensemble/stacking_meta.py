"""
Stacking Meta Learner
-------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Meta learner for the production stacking ensemble.

Author:
Aditi Purohit
"""

from sklearn.linear_model import LogisticRegression

from src.core.base_model import BaseModel

from src.utils.config import (
    RANDOM_STATE,
    STACKING_META_MODEL
)


class StackingMetaModel(BaseModel):
    """
    Logistic Regression Meta Learner.
    """

    def __init__(self):

        super().__init__(

            model_name="StackingMeta",

            model_path=STACKING_META_MODEL

        )

        self.build_model()

    # =====================================================
    # Build Model
    # =====================================================

    def build_model(self):
        """
        Initialize Logistic Regression.
        """

        self.model = LogisticRegression(

            solver="lbfgs",

            max_iter=3000,

            class_weight="balanced",

            random_state=RANDOM_STATE

        )