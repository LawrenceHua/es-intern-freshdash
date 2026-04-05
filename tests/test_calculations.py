"""Tests for KPI calculations."""
import pytest
import pandas as pd
from utils.calculations import waste_rate, avg_freshness


def test_waste_rate():
    df = pd.DataFrame({
        'stocked': [100, 100],
        'wasted': [10, 20],
    })
    assert waste_rate(df) == 15.0


def test_waste_rate_zero():
    df = pd.DataFrame({'stocked': [0], 'wasted': [0]})
    assert waste_rate(df) == 0.0


def test_avg_freshness():
    df = pd.DataFrame({'freshness_score': [80, 90, 70]})
    assert avg_freshness(df) == 80.0
