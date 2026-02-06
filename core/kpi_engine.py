import pandas as pd

class KPIEngine:
    @staticmethod
    def calculate_growth(series):
        """Calculates percentage growth."""
        return series.pct_change() * 100

    @staticmethod
    def calculate_churn(active_users_start, active_users_end):
        """Calculates churn rate."""
        if active_users_start == 0:
            return 0
        return (active_users_start - active_users_end) / active_users_start * 100
