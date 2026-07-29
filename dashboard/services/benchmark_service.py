"""
============================================================
Benchmark Service
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Acts as the business layer between the dashboard
and the backend data loader.
============================================================
"""

from utils.data_loader import DashboardData


class BenchmarkService:
    """
    Service class for benchmark-related operations.
    """

    def __init__(self):

        self.dashboard = DashboardData()

    # ======================================================
    # Metrics
    # ======================================================

    def metrics(self):
        """
        Return benchmark metrics.
        """
        return self.dashboard.get_metrics()

    # ======================================================
    # Summary
    # ======================================================

    def summary(self):
        """
        Return dashboard summary.
        """
        return self.dashboard.get_dashboard_summary()

    # ======================================================
    # Ranking
    # ======================================================

    def ranking(self):
        """
        Return ranked models.
        """
        return self.dashboard.get_model_ranking()

    # ======================================================
    # Chart Data
    # ======================================================

    def chart_data(self):
        """
        Return chart-ready dataframe.
        """
        return self.dashboard.get_chart_data()