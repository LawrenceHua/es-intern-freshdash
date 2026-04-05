"""
KPI Calculation Utilities

TODO: Implement functions for calculating store KPIs.
"""

import pandas as pd


def waste_rate(df: pd.DataFrame) -> float:
    """Calculate overall waste rate as percentage."""
    total_stocked = df['stocked'].sum()
    total_wasted = df['wasted'].sum()
    if total_stocked == 0:
        return 0.0
    return (total_wasted / total_stocked) * 100


def avg_freshness(df: pd.DataFrame) -> float:
    """Calculate average freshness score."""
    return df['freshness_score'].mean()


def items_needing_attention(df: pd.DataFrame, threshold: float = 40.0) -> pd.DataFrame:
    """Find items with freshness below threshold."""
    return df[df['freshness_score'] < threshold]


# TODO: Add more KPI functions
# - revenue_by_department()
# - waste_cost()
# - freshness_by_department()
# - trending_items()
