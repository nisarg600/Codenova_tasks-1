"""Unit tests for the e-commerce shipping analytics pipeline."""

import sys
import unittest
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.shipping_analytics import (  # noqa: E402
    clean_shipping_data,
    compute_core_kpis,
    compute_delay_metrics,
    load_raw_data,
    summarize_by_dimension,
)


class TestShippingAnalytics(unittest.TestCase):
    """Validate cleaning invariants and KPI calculations."""

    def test_cleaning_removes_duplicates_and_non_completed(self) -> None:
        sample = pd.DataFrame(
            {
                "Order_ID": ["ORD-1", "ORD-1", "ORD-2", "ORD-3", "ORD-4"],
                "Order_Date": [
                    "2025-01-01 10:00:00",
                    "2025-01-01 10:00:00",
                    "2025-01-02 10:00:00",
                    "2025-01-03 10:00:00",
                    "2025-01-04 10:00:00",
                ],
                "Promised_Delivery_Date": [
                    "2025-01-05 10:00:00",
                    "2025-01-05 10:00:00",
                    "2025-01-06 10:00:00",
                    "2025-01-07 10:00:00",
                    "2025-01-08 10:00:00",
                ],
                "Actual_Delivery_Date": [
                    "2025-01-04 10:00:00",
                    "2025-01-04 10:00:00",
                    "2025-01-08 10:00:00",
                    None,
                    "2025-01-07 10:00:00",
                ],
                "Delivery_Status": [
                    "Delivered",
                    "Delivered",
                    "Delayed",
                    "Cancelled",
                    "Returned",
                ],
            }
        )
        cleaned, audit = clean_shipping_data(sample)
        self.assertEqual(audit["duplicates_removed"], 1)
        self.assertEqual(audit["non_completed_removed"], 2)
        self.assertEqual(len(cleaned), 2)

    def test_kpi_invariants_and_delay_clipping(self) -> None:
        sample = pd.DataFrame(
            {
                "Order_ID": ["ORD-1", "ORD-2"],
                "Order_Date": pd.to_datetime(["2025-01-01", "2025-01-04"]),
                "Promised_Delivery_Date": pd.to_datetime(["2025-01-05", "2025-01-06"]),
                "Actual_Delivery_Date": pd.to_datetime(["2025-01-03", "2025-01-08"]),
                "Carrier": ["FedEx", "OnTrac"],
                "Delivery_Status": ["Delivered", "Delayed"],
            }
        )
        enriched = compute_delay_metrics(sample)
        self.assertEqual(list(enriched["Delay_Days"]), [0.0, 2.0])
        self.assertEqual(list(enriched["Day_Type"]), ["Weekday", "Weekend"])

        kpis = compute_core_kpis(enriched).set_index("Metric")["Value"]
        self.assertEqual(kpis["Total Completed Orders"], 2)
        self.assertEqual(kpis["Average Delivery Duration (Days)"], 3.0)
        self.assertAlmostEqual(
            kpis["On-Time Delivery Rate (%)"] + kpis["Delivery Delay Percentage (%)"],
            100.0,
            places=2,
        )

    def test_full_dataset_pipeline(self) -> None:
        csv_path = PROJECT_ROOT / "Dataset" / "ecommerce_shipping.csv"
        raw = load_raw_data(csv_path)
        cleaned, audit = clean_shipping_data(raw)
        df = compute_delay_metrics(cleaned)
        kpis = compute_core_kpis(df).set_index("Metric")["Value"]

        self.assertEqual(audit["completed_orders"], 5070)
        self.assertAlmostEqual(
            kpis["On-Time Delivery Rate (%)"] + kpis["Delivery Delay Percentage (%)"],
            100.0,
            places=2,
        )
        carrier_tbl = summarize_by_dimension(df, "Carrier")
        self.assertEqual(int(carrier_tbl["Total_Orders"].sum()), 5070)


if __name__ == "__main__":
    unittest.main()
