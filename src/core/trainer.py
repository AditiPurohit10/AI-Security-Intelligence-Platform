"""
Trainer Module
-------------------------------------------------------
Project : AI Security Intelligence Platform

Generic training engine for all machine learning models.
"""

import time

from src.core.evaluator import Evaluator
from src.core.hyperparameter_tuner import HyperparameterTuner
from src.core.model_registry import ModelRegistry
from src.core.benchmark import Benchmark

from src.utils.logger import logger


class Trainer:
    """
    Generic model trainer.
    """

    def __init__(self, model):
        self.model = model

    # =====================================================
    # Train Model
    # =====================================================

    def train(
        self,
        X_train,
        y_train,
        X_test,
        y_test,
        param_grid=None,
        metadata_path=None,
        scoring="f1_weighted"
    ):

        logger.info("=" * 80)
        logger.info(f"TRAINING : {self.model.model_name}")
        logger.info("=" * 80)

        tuning_time = 0
        best_score = None
        best_params = None

        # =====================================================
        # Hyperparameter Tuning
        # =====================================================

        if param_grid is not None:

            (
                best_params,
                best_score,
                tuning_time

            ) = HyperparameterTuner.tune(

                estimator=self.model.model,

                param_grid=param_grid,

                X_train=X_train,

                y_train=y_train,

                scoring=scoring

            )

            self.model.model.set_params(
                **best_params
            )

        else:

            logger.info("=" * 80)
            logger.info("Hyperparameter Tuning Skipped")
            logger.info("=" * 80)

        # =====================================================
        # Final Training
        # =====================================================

        training_time = self.model.train(

            X_train,

            y_train

        )

        # =====================================================
        # Evaluation
        # =====================================================

        prediction_start = time.time()

        results = Evaluator.evaluate(

            self.model,

            X_test,

            y_test

        )

        prediction_time = round(

            time.time() - prediction_start,

            3

        )

        # =====================================================
        # Save Model
        # =====================================================

        self.model.save()

        # =====================================================
        # Metadata
        # =====================================================

        metadata = {

            "model": self.model.model_name,

            "training_time": training_time,

            "prediction_time": prediction_time,

            "tuning_time": tuning_time,

            "best_score": best_score,

            "best_parameters": best_params,

            **results

        }

        # =====================================================
        # Save Metadata
        # =====================================================

        if metadata_path is not None:

            ModelRegistry.save(

                metadata,

                metadata_path

            )

        # =====================================================
        # Update Benchmark
        # =====================================================

        Benchmark.update(metadata)

        logger.info("=" * 80)
        logger.info("TRAINING FINISHED")
        logger.info("=" * 80)

        return metadata