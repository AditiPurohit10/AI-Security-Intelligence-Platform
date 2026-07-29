"""
============================================================
Metrics Loader
------------------------------------------------------------
Project : AI Security Intelligence Platform (ASIP)

Loads model benchmark metrics for the dashboard.
============================================================
"""

from utils.data_loader import DashboardData


class MetricsLoader:
    """
    Wrapper around DashboardData.
    Provides benchmark metrics to dashboard components.
    """

    def __init__(self):

        self.dashboard = DashboardData()

    def metrics(self):
        """
        Return complete benchmark dataframe.
        """
        return self.dashboard.get_metrics()

    def summary(self):
        """
        Return dashboard KPI summary.
        """
        return self.dashboard.get_dashboard_summary()

    def ranking(self):
        """
        Return ranked models.
        """
        return self.dashboard.get_model_ranking()

    def chart_data(self):
        """
        Return dataframe for charts.
        """
        return self.dashboard.get_chart_data()