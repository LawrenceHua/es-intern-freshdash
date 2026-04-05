"""
Reusable Chart Components

TODO: Create functions that return Plotly figures for common chart types.
"""

import plotly.express as px
import plotly.graph_objects as go
import pandas as pd


def freshness_trend(df: pd.DataFrame, group_by: str = "department") -> go.Figure:
    """
    TODO: Create a line chart of freshness scores over time.
    """
    fig = px.line(title="Freshness Over Time")
    return fig


def department_comparison(df: pd.DataFrame) -> go.Figure:
    """
    TODO: Create a bar chart comparing departments on key metrics.
    """
    fig = px.bar(title="Department Comparison")
    return fig


def waste_breakdown(df: pd.DataFrame) -> go.Figure:
    """
    TODO: Create a pie chart of waste by department or category.
    """
    fig = px.pie(title="Waste Breakdown")
    return fig
