"""
Synthetic Store Data Generator

Generates realistic grocery store operations data.
Run: python3 data/generate_store_data.py
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta

np.random.seed(42)

DEPARTMENTS = {
    "Produce": [
        {"item": "Banana", "avg_price": 0.59, "shelf_life": 5, "daily_demand": 150},
        {"item": "Apple", "avg_price": 1.29, "shelf_life": 14, "daily_demand": 100},
        {"item": "Lettuce", "avg_price": 2.49, "shelf_life": 7, "daily_demand": 60},
        {"item": "Tomato", "avg_price": 1.99, "shelf_life": 7, "daily_demand": 80},
        {"item": "Avocado", "avg_price": 1.50, "shelf_life": 4, "daily_demand": 70},
        {"item": "Strawberry", "avg_price": 3.99, "shelf_life": 3, "daily_demand": 50},
    ],
    "Dairy": [
        {"item": "Milk", "avg_price": 3.99, "shelf_life": 10, "daily_demand": 120},
        {"item": "Yogurt", "avg_price": 1.29, "shelf_life": 14, "daily_demand": 80},
        {"item": "Cheese", "avg_price": 4.99, "shelf_life": 30, "daily_demand": 50},
    ],
    "Bakery": [
        {"item": "Bread", "avg_price": 3.49, "shelf_life": 5, "daily_demand": 100},
        {"item": "Muffin", "avg_price": 2.99, "shelf_life": 3, "daily_demand": 40},
        {"item": "Bagel", "avg_price": 4.49, "shelf_life": 4, "daily_demand": 35},
    ],
    "Meat": [
        {"item": "Chicken Breast", "avg_price": 5.99, "shelf_life": 3, "daily_demand": 60},
        {"item": "Ground Beef", "avg_price": 6.99, "shelf_life": 3, "daily_demand": 45},
        {"item": "Salmon", "avg_price": 9.99, "shelf_life": 2, "daily_demand": 25},
    ],
}


def generate_data(days: int = 90) -> pd.DataFrame:
    records = []
    start_date = datetime.now() - timedelta(days=days)

    for day in range(days):
        date = start_date + timedelta(days=day)
        dow = date.weekday()

        for dept_name, items in DEPARTMENTS.items():
            for product in items:
                base = product["daily_demand"]

                # Weekend boost
                if dow >= 5:
                    base = int(base * 1.3)

                # Random variation
                stocked = max(0, base + np.random.randint(-15, 15))
                sold = min(stocked, max(0, int(stocked * np.random.uniform(0.7, 0.98))))
                wasted = max(0, stocked - sold - np.random.randint(0, 5))

                # Freshness score (degrades over shelf life)
                days_on_shelf = np.random.randint(0, product["shelf_life"])
                freshness = max(0, min(100, 100 - (days_on_shelf / product["shelf_life"]) * 100 + np.random.randint(-10, 10)))

                records.append({
                    "date": date.strftime("%Y-%m-%d"),
                    "department": dept_name,
                    "item": product["item"],
                    "stocked": stocked,
                    "sold": sold,
                    "wasted": wasted,
                    "revenue": round(sold * product["avg_price"] * np.random.uniform(0.9, 1.1), 2),
                    "freshness_score": round(freshness, 1),
                    "shelf_life_days": product["shelf_life"],
                    "days_on_shelf": days_on_shelf,
                })

    return pd.DataFrame(records)


if __name__ == "__main__":
    df = generate_data()
    df.to_csv("data/sample_store_data.csv", index=False)
    print(f"Generated {len(df)} rows of store data")
    print(f"Date range: {df['date'].min()} to {df['date'].max()}")
    print(f"Departments: {df['department'].nunique()}")
    print(f"Items: {df['item'].nunique()}")
    print(f"\nSample:\n{df.head()}")
