"""
Hyperparameter Tuner
-------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Reusable hyperparameter optimization engine.
"""

import time
from typing import Dict, Tuple

from sklearn.model_selection import (
    RandomizedSearchCV,
    StratifiedKFold
)

from src.utils.logger import logger
from src.utils.config import (
    RANDOM_STATE,
    N_JOBS,
    CV_FOLDS,
    N_ITER_SEARCH,
    TUNING_SAMPLE_SIZE,
    VERBOSE
)


class HyperparameterTuner:
    """
    Generic hyperparameter tuning engine.
    """

    @staticmethod
    def tune(
        estimator,
        param_grid,
        X_train,
        y_train,
        scoring: str = "f1_weighted"
    ) -> Tuple[Dict, float, float]:
        """
        Perform randomized hyperparameter search.

        Returns
        -------
        best_params : dict
        best_score : float
        tuning_time : float
        """

        logger.info("=" * 80)
        logger.info("Hyperparameter Tuning Started")
        logger.info("=" * 80)

        try:

            # =====================================================
            # Sample Dataset
            # =====================================================

            sample_size = min(
                TUNING_SAMPLE_SIZE,
                len(X_train)
            )

            X_sample = X_train.sample(
                n=sample_size,
                random_state=RANDOM_STATE
            )

            y_sample = y_train.loc[X_sample.index]

            logger.info(f"Tuning Sample Size: {sample_size}")

            # =====================================================
            # Cross Validation
            # =====================================================

            cv = StratifiedKFold(

                n_splits=CV_FOLDS,

                shuffle=True,

                random_state=RANDOM_STATE

            )

            # =====================================================
            # Random Search
            # =====================================================

            search = RandomizedSearchCV(

                estimator=estimator,

                param_distributions=param_grid,

                n_iter=N_ITER_SEARCH,

                cv=cv,

                scoring=scoring,

                n_jobs=N_JOBS,

                verbose=VERBOSE,

                random_state=RANDOM_STATE

            )

            start = time.time()

            search.fit(
                X_sample,
                y_sample
            )

            tuning_time = round(
                time.time() - start,
                2
            )

            logger.info("=" * 80)
            logger.info("Hyperparameter Tuning Completed")
            logger.info("=" * 80)

            logger.info(
                f"Best Score: {search.best_score_:.5f}"
            )

            logger.info(
                f"Best Parameters: {search.best_params_}"
            )

            logger.info(
                f"Tuning Time: {tuning_time} sec"
            )

            return (

                search.best_params_,

                search.best_score_,

                tuning_time

            )

        except Exception:

            logger.exception(
                "Hyperparameter tuning failed."
            )

            raise