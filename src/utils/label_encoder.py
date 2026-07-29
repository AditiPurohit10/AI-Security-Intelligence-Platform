"""
Label Encoder Manager
-------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Reusable label encoder for multiclass classification.
"""

import joblib

from sklearn.preprocessing import LabelEncoder

from src.utils.config import LABEL_ENCODER
from src.utils.logger import logger


class LabelEncoderManager:

    def __init__(self):

        self.encoder = LabelEncoder()

    # =====================================================
    # Fit
    # =====================================================

    def fit(self, y):

        logger.info("Fitting Label Encoder...")

        self.encoder.fit(y)

        return self.encoder

    # =====================================================
    # Transform
    # =====================================================

    def transform(self, y):

        return self.encoder.transform(y)

    # =====================================================
    # Fit Transform
    # =====================================================

    def fit_transform(self, y):

        logger.info("Encoding Labels...")

        return self.encoder.fit_transform(y)

    # =====================================================
    # Inverse Transform
    # =====================================================

    def inverse_transform(self, y):

        return self.encoder.inverse_transform(y)

    # =====================================================
    # Save
    # =====================================================

    def save(self):

        joblib.dump(

            self.encoder,

            LABEL_ENCODER

        )

        logger.info(

            f"Label Encoder saved to {LABEL_ENCODER}"

        )

    # =====================================================
    # Load
    # =====================================================

    def load(self):

        self.encoder = joblib.load(

            LABEL_ENCODER

        )

        logger.info(

            "Label Encoder loaded."

        )

        return self.encoder

    # =====================================================
    # Classes
    # =====================================================

    @property
    def classes_(self):

        return self.encoder.classes_