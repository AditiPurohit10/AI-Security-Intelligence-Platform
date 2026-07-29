"""
Threat Intelligence Module
-------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Provides human-readable intelligence for predicted attacks.
"""

import json

from pathlib import Path

from src.utils.logger import logger


class ThreatIntelligence:

    def __init__(self, database_path=None):

        if database_path is None:

            database_path = (
                Path(__file__).parent /
                "threat_database.json"
            )

        with open(database_path, "r", encoding="utf-8") as file:

            self.database = json.load(file)

        logger.info("Threat Intelligence Database Loaded.")

    # =====================================================
    # Get Intelligence
    # =====================================================

    def get(self, label):

        label = str(label)

        return self.database.get(

            label,

            {

                "attack_name": "Unknown",

                "severity": "Unknown",

                "risk_score": 0,

                "description": "No information available.",

                "symptoms": [],

                "recommendations": []

            }

        )
        # =====================================================
    # Get All Threats
    # =====================================================

    def get_all(self):
        """
        Return the complete threat database.
        """

        return self.database

    # =====================================================
    # Pretty Print
    # =====================================================

    def display(self, label):

        info = self.get(label)

        print("=" * 70)

        print(f"Attack          : {info['attack_name']}")

        print(f"Severity        : {info['severity']}")

        print(f"Risk Score      : {info['risk_score']}")

        print()

        print("Description")

        print(info["description"])

        print()

        print("Symptoms")

        for symptom in info["symptoms"]:

            print(f"• {symptom}")

        print()

        print("Recommendations")

        for recommendation in info["recommendations"]:

            print(f"✓ {recommendation}")

        print("=" * 70)

        return info