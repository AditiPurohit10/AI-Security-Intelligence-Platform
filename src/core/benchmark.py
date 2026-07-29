"""
Benchmark Module
-------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Maintains benchmark results of all trained models.
"""

from typing import Dict

import pandas as pd

from src.utils.common import save_csv
from src.utils.config import MODEL_RESULTS
from src.utils.logger import logger


class Benchmark:
    """
    Benchmark manager for machine learning models.
    """

    @staticmethod
    def update(result: Dict) -> None:
        """
        Update benchmark table.

        Parameters
        ----------
        result : dict
            Model evaluation results.
        """

        logger.info("Updating benchmark...")

        try:

            # ==========================================
            # Load Existing Benchmark
            # ==========================================

            df = pd.read_csv(MODEL_RESULTS)

        except FileNotFoundError:

            df = pd.DataFrame()

        # ==========================================
        # Remove Previous Entry (if any)
        # ==========================================

        if not df.empty and "model" in df.columns:

            df = df[df["model"] != result["model"]]

        # ==========================================
        # Append New Result
        # ==========================================

        df = pd.concat(

            [

                df,

                pd.DataFrame([result])

            ],

            ignore_index=True

        )

        # ==========================================
        # Sort by Weighted F1
        # ==========================================

        if "weighted_f1" in df.columns:

            df = df.sort_values(

                by="weighted_f1",

                ascending=False

            )

        # ==========================================
        # Save Benchmark
        # ==========================================

        save_csv(

            df,

            MODEL_RESULTS

        )

        logger.info("Benchmark updated successfully.")