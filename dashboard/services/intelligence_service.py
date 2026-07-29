"""
============================================================
Threat Intelligence Service
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Provides threat intelligence to dashboard views.
============================================================
"""

from services.backend import get_threat_intelligence


class IntelligenceService:
    """
    Dashboard Threat Intelligence Service.
    """

    def __init__(self):

        self.engine = get_threat_intelligence()

    # ======================================================
    # Get Single Threat
    # ======================================================

    def get(self, label):
        """
        Return intelligence for a predicted attack.
        """

        return self.engine.get(label)

    # ======================================================
    # Get Entire Database
    # ======================================================

    def get_all(self):
        """
        Return complete threat database.
        """

        return self.engine.get_all()