"""
Metrics Module
-------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Centralized evaluation metrics for all machine learning models.
"""

from typing import Dict

from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
    matthews_corrcoef
)

from src.utils.logger import logger


class Metrics:
    """
    Centralized evaluation metrics.
    """

    @staticmethod
    def calculate(y_true, y_pred) -> Dict:
        """
        Calculate classification metrics.

        Parameters
        ----------
        y_true
            Ground truth labels.

        y_pred
            Predicted labels.

        Returns
        -------
        dict
            Dictionary containing evaluation metrics.
        """

        try:

            return {

                # =====================================================
                # Overall Metrics
                # =====================================================

                "accuracy": accuracy_score(
                    y_true,
                    y_pred
                ),

                "balanced_accuracy": balanced_accuracy_score(
                    y_true,
                    y_pred
                ),

                "mcc": matthews_corrcoef(
                    y_true,
                    y_pred
                ),

                # =====================================================
                # Macro Metrics
                # =====================================================

                "macro_precision": precision_score(
                    y_true,
                    y_pred,
                    average="macro",
                    zero_division=0
                ),

                "macro_recall": recall_score(
                    y_true,
                    y_pred,
                    average="macro",
                    zero_division=0
                ),

                "macro_f1": f1_score(
                    y_true,
                    y_pred,
                    average="macro",
                    zero_division=0
                ),

                # =====================================================
                # Weighted Metrics
                # =====================================================

                "weighted_precision": precision_score(
                    y_true,
                    y_pred,
                    average="weighted",
                    zero_division=0
                ),

                "weighted_recall": recall_score(
                    y_true,
                    y_pred,
                    average="weighted",
                    zero_division=0
                ),

                "weighted_f1": f1_score(
                    y_true,
                    y_pred,
                    average="weighted",
                    zero_division=0
                )

            }

        except Exception:

            logger.exception("Failed to calculate metrics.")

            raise

    # =====================================================
    # Confusion Matrix
    # =====================================================

    @staticmethod
    def confusion(y_true, y_pred):
        """
        Generate confusion matrix.
        """

        return confusion_matrix(
            y_true,
            y_pred
        )

    # =====================================================
    # Classification Report
    # =====================================================

    @staticmethod
    def report(y_true, y_pred):
        """
        Generate classification report.
        """

        return classification_report(
            y_true,
            y_pred,
            zero_division=0
        )