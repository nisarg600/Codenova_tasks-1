"""Core data cleaning, feature engineering, and KPI aggregation functions."""

from __future__ import annotations

from pathlib import Path
from typing import Dict

import numpy as np
import pandas as pd

DATE_COLUMNS = ("Order_Date", "Promised_Delivery_Date", "Actual_Delivery_Date")
COMPLETED_STATUSES = ("Delivered", "Delayed")
WEEKDAY_ORDER = (
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday",
)


def load_raw_data(csv_path: str | Path) -> pd.DataFrame:
    """Load the raw e-commerce shipping dataset from a CSV file."""
    return pd.read_csv(csv_path)


def clean_shipping_data(df: pd.DataFrame) -> tuple[pd.DataFrame, Dict[str, int]]:
    """Deduplicate, parse dates, and filter to valid completed deliveries.

    Returns the cleaned DataFrame along with an audit dictionary of row counts
    removed at each preprocessing stage.
    """
    raw_rows = len(df)
    deduped = df.drop_duplicates().copy()
    duplicates_removed = raw_rows - len(deduped)

    for col in DATE_COLUMNS:
        deduped[col] = pd.to_datetime(deduped[col], errors="coerce")

    completed = deduped[deduped["Delivery_Status"].isin(COMPLETED_STATUSES)].copy()
    non_completed_removed = len(deduped) - len(completed)

    valid = completed.dropna(subset=list(DATE_COLUMNS)).copy()
    missing_date_removed = len(completed) - len(valid)

    audit = {
        "raw_rows": raw_rows,
        "duplicates_removed": duplicates_removed,
        "non_completed_removed": non_completed_removed,
        "missing_date_removed": missing_date_removed,
        "completed_orders": len(valid),
    }
    return valid, audit


def compute_delay_metrics(df: pd.DataFrame) -> pd.DataFrame:
    """Add Delivery_Days, On_Time, Delay_Days, Weekday, and Day_Type columns."""
    enriched = df.copy()
    enriched["Delivery_Days"] = (
        enriched["Actual_Delivery_Date"] - enriched["Order_Date"]
    ).dt.total_seconds() / 86400.0
    enriched["On_Time"] = (
        enriched["Actual_Delivery_Date"] <= enriched["Promised_Delivery_Date"]
    )
    enriched["Delay_Days"] = (
        (
            enriched["Actual_Delivery_Date"] - enriched["Promised_Delivery_Date"]
        ).dt.total_seconds()
        / 86400.0
    ).clip(lower=0.0)
    enriched["Weekday"] = pd.Categorical(
        enriched["Order_Date"].dt.day_name(),
        categories=list(WEEKDAY_ORDER),
        ordered=True,
    )
    enriched["Day_Type"] = np.where(
        enriched["Order_Date"].dt.day_of_week >= 5, "Weekend", "Weekday"
    )
    return enriched


def compute_core_kpis(df: pd.DataFrame) -> pd.DataFrame:
    """Compute top-level executive KPI summary metrics."""
    on_time_pct = float(df["On_Time"].mean() * 100.0)
    delay_pct = float((~df["On_Time"]).mean() * 100.0)
    delayed_only = df.loc[~df["On_Time"], "Delay_Days"]

    return pd.DataFrame(
        {
            "Metric": [
                "Total Completed Orders",
                "Average Delivery Duration (Days)",
                "On-Time Delivery Rate (%)",
                "Delivery Delay Percentage (%)",
                "Average Delay - All Orders (Days)",
                "Average Delay - Delayed Orders Only (Days)",
            ],
            "Value": [
                int(len(df)),
                round(float(df["Delivery_Days"].mean()), 2),
                round(on_time_pct, 2),
                round(delay_pct, 2),
                round(float(df["Delay_Days"].mean()), 2),
                round(float(delayed_only.mean()) if len(delayed_only) else 0.0, 2),
            ],
        }
    )


def summarize_by_dimension(
    df: pd.DataFrame, group_col: str, sort_by: str = "Average_Delivery", ascending: bool = False
) -> pd.DataFrame:
    """Aggregate delivery performance metrics by any categorical dimension."""
    summary = df.groupby(group_col, observed=False).agg(
        Average_Delivery=("Delivery_Days", "mean"),
        Average_Delay=("Delay_Days", "mean"),
        On_Time_Rate_Pct=("On_Time", lambda s: s.mean() * 100.0),
        Total_Orders=("Order_ID", "count"),
    )
    return summary.sort_values(sort_by, ascending=ascending).round(2)


def summarize_weekdays(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate delivery metrics ordered Monday through Sunday."""
    return (
        df.groupby("Weekday", observed=False)
        .agg(
            Average_Delivery=("Delivery_Days", "mean"),
            Average_Delay=("Delay_Days", "mean"),
            On_Time_Rate_Pct=("On_Time", lambda s: s.mean() * 100.0),
            Total_Orders=("Order_ID", "count"),
        )
        .round(2)
    )


def summarize_monthly_trends(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate monthly average delivery duration, on-time rate, and order volume."""
    monthly = df.groupby(df["Order_Date"].dt.to_period("M")).agg(
        Average_Delivery=("Delivery_Days", "mean"),
        Average_Delay=("Delay_Days", "mean"),
        On_Time_Rate_Pct=("On_Time", lambda s: s.mean() * 100.0),
        Total_Orders=("Order_ID", "count"),
    )
    monthly.index = monthly.index.astype(str)
    monthly.index.name = "Order_Month"
    return monthly.round(2)
