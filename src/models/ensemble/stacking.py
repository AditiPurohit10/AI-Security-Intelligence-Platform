"""
Stacking Ensemble
-------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Production implementation of stacking ensemble.

Author:
Aditi Purohit
"""

from src.models.traditional.random_forest import RandomForestModel
from src.models.traditional.xgboost_model import XGBoostModel
from src.models.traditional.catboost_model import CatBoostModel

from src.models.ensemble.meta_dataset import MetaDatasetGenerator
from src.models.ensemble.stacking_meta import StackingMetaModel

from src.core.trainer import Trainer

from src.utils.config import (
    STACKING_META_METADATA
)

from src.utils.logger import logger


def load_base_models():
    """
    Load trained base models.
    """

    logger.info("=" * 80)
    logger.info("Loading Base Models")
    logger.info("=" * 80)

    rf = RandomForestModel()
    rf.load()

    xgb = XGBoostModel()
    xgb.load()

    cat = CatBoostModel()
    cat.load()

    logger.info("Base models loaded successfully.")

    return rf, xgb, cat


def generate_meta_datasets(generator):
    """
    Generate validation and test meta datasets.
    """

    logger.info("=" * 80)
    logger.info("Generating Meta Datasets")
    logger.info("=" * 80)

    X_train_meta, y_train_meta = generator.validation_dataset()

    X_test_meta, y_test_meta = generator.testing_dataset()

    logger.info(
        f"Validation Meta Shape : {X_train_meta.shape}"
    )

    logger.info(
        f"Test Meta Shape : {X_test_meta.shape}"
    )

    return (

        X_train_meta,

        y_train_meta,

        X_test_meta,

        y_test_meta

    )


def main():
    """
    Train Stacking Meta Learner.
    """

    try:

        logger.info("=" * 80)
        logger.info("STACKING ENSEMBLE TRAINING STARTED")
        logger.info("=" * 80)

        # =====================================================
        # Load Base Models
        # =====================================================

        rf, xgb, cat = load_base_models()

        # =====================================================
        # Meta Dataset Generator
        # =====================================================

        generator = MetaDatasetGenerator(

            rf_model=rf,

            xgb_model=xgb,

            cat_model=cat

        )

        generator.summary()

        # =====================================================
        # Generate Meta Dataset
        # =====================================================

        (

            X_train,

            y_train,

            X_test,

            y_test

        ) = generate_meta_datasets(

            generator

        )

        # =====================================================
        # Meta Model
        # =====================================================

        model = StackingMetaModel()

        trainer = Trainer(model)

        # =====================================================
        # Train
        # =====================================================

        trainer.train(

            X_train=X_train,

            y_train=y_train,

            X_test=X_test,

            y_test=y_test,

            param_grid=None,

            metadata_path=STACKING_META_METADATA

        )

        logger.info("=" * 80)
        logger.info("STACKING ENSEMBLE TRAINING COMPLETED")
        logger.info("=" * 80)

    except Exception:

        logger.exception(

            "Stacking Ensemble training failed."

        )

        raise


if __name__ == "__main__":

    main()