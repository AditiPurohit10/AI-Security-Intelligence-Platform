"""
Evaluator Module
-------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Evaluates machine learning models and saves
all evaluation artifacts.
"""

from pathlib import Path
from typing import Dict

import pandas as pd

from src.core.metrics import Metrics
from src.utils.common import save_csv
from src.utils.config import METRICS_PATH
from src.utils.logger import logger


class Evaluator:
    """
    Generic model evaluation class.
    """

    @staticmethod
    def evaluate(model, X_test, y_test) -> Dict:
        """
        Evaluate a trained model.

        Parameters
        ----------
        model
            Trained machine learning model.

        X_test
            Test features.

        y_test
            Test labels.

        Returns
        -------
        dict
            Dictionary containing evaluation metrics.
        """

        logger.info("=" * 80)
        logger.info(f"Evaluating {model.model_name}")
        logger.info("=" * 80)

        METRICS_PATH.mkdir(parents=True, exist_ok=True)

        try:

            # =====================================================
            # Prediction
            # =====================================================

            predictions = model.predict(X_test)

            # =====================================================
            # Metrics
            # =====================================================

            metrics = Metrics.calculate(
                y_test,
                predictions
            )

            confusion = Metrics.confusion(
                y_test,
                predictions
            )

            report = Metrics.report(
                y_test,
                predictions
            )

            # =====================================================
            # Save Metrics
            # =====================================================

            save_csv(

                pd.DataFrame([metrics]),

                METRICS_PATH /
                f"{model.model_name}_metrics.csv"

            )

            # =====================================================
            # Save Confusion Matrix
            # =====================================================

            save_csv(

                pd.DataFrame(confusion),

                METRICS_PATH /
                f"{model.model_name}_confusion_matrix.csv"

            )

            # =====================================================
            # Save Classification Report
            # =====================================================

            report_file = (

                Path(METRICS_PATH)

                /

                f"{model.model_name}_classification_report.txt"

            )

            with open(

                report_file,

                "w",

                encoding="utf-8"

            ) as file:

                file.write(report)

            logger.info(
                f"{model.model_name} evaluation completed successfully."
            )

            return metrics

        except Exception:

            logger.exception(
                f"Evaluation failed for {model.model_name}"
            )

            raise