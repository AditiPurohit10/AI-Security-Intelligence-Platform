"""
Model Registry
-------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Stores and retrieves metadata for trained machine learning models.
"""

from pathlib import Path
from typing import Dict

from src.utils.common import save_json, load_json
from src.utils.logger import logger


class ModelRegistry:
    """
    Model metadata registry.
    """

    @staticmethod
    def save(metadata: Dict, filepath) -> None:
        """
        Save model metadata.

        Parameters
        ----------
        metadata : dict
            Model metadata.

        filepath : str or Path
            Destination JSON file.
        """

        filepath = Path(filepath)

        filepath.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        try:

            save_json(
                metadata,
                filepath
            )

            logger.info(
                f"Metadata saved successfully: {filepath}"
            )

        except Exception:

            logger.exception(
                f"Failed to save metadata: {filepath}"
            )

            raise

    @staticmethod
    def load(filepath) -> Dict:
        """
        Load model metadata.

        Parameters
        ----------
        filepath : str or Path

        Returns
        -------
        dict
        """

        filepath = Path(filepath)

        try:

            metadata = load_json(filepath)

            logger.info(
                f"Metadata loaded successfully: {filepath}"
            )

            return metadata

        except Exception:

            logger.exception(
                f"Failed to load metadata: {filepath}"
            )

            raise