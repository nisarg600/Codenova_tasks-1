# E-Commerce Shipping & Delivery Analysis

![Author](https://img.shields.io/badge/Author-Nisarg%20Pawar-1B365D)
![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-3.1-150458?logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.11-11557C)
![Seaborn](https://img.shields.io/badge/Seaborn-0.13-4C72B0)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white)
![OpenPyXL](https://img.shields.io/badge/OpenPyXL-Excel%20Report-217346)

**Author:** Nisarg Pawar | **GitHub:** [@nisarg600](https://github.com/nisarg600) | **Email:** nisarg600@gmail.com

## 1. Project Overview
This project analyzes e-commerce shipping and delivery operations across **5,224 raw order records** (**5,070 completed deliveries** after deduplication and status filtering, spanning **January 2024 – December 2025**) to quantify delivery speed, SLA compliance, operational bottlenecks, and actionable logistics improvements.

![Executive KPI Dashboard](Charts/executive_dashboard.png)

---

## 2. Objectives
- Measure **Average Delivery Duration**, **On-Time Delivery Rate**, and **Delivery Delay Percentage**.
- Quantify delivery degradation across **weekdays vs. weekends**, **monthly seasonality**, and **documented retail holiday periods**.
- Benchmark **Carrier** and **Warehouse** performance, including **Warehouse × Carrier** route delay hotspots.
- Identify **state-wise geographic bottlenecks** and numerical drivers via correlation analysis.
- Deliver reproducible **Jupyter analysis**, **modular Python utilities + unit tests**, and an **executive Excel KPI workbook**.

---

## 3. Technologies Used
| Layer | Tools |
|---|---|
| **Language & Core Data** | Python, Pandas, NumPy |
| **Visualization** | Matplotlib, Seaborn |
| **Interactive & Reporting** | Jupyter Notebook, OpenPyXL (`Reports/Ecommerce_Shipping_KPI_Report.xlsx`) |
| **Engineering & QA** | Modular `src/` package, `unittest` suite (`tests/`) |

---

## 4. Methodology
1. **Data Audit & Cleaning:** Loaded `Dataset/ecommerce_shipping.csv` (`5,224` rows, `14` columns), removed `24` exact duplicates, parsed order/promised/actual timestamps, audited missing delivery dates (`85` Cancelled, `20` Returned), and filtered to `5,070` completed shipments (`Delivered` + `Delayed`).
2. **KPI & Feature Engineering:** Computed `Delivery_Days`, `On_Time`, `Delay_Days` (clipped at `0`), `Weekday`, and `Day_Type` (`Weekday` vs. `Weekend`).
3. **Time-Series & Calendar Analysis:** Evaluated weekday patterns, weekend dispatch lag, 24-month trends, and a documented retail holiday calendar (`Holiday_Period`).
4. **Carrier, Warehouse & Mode Benchmarking:** Measured duration, average delay, on-time SLA %, and volume across 5 carriers, 5 warehouses, 3 shipping tiers, and the `Warehouse × Carrier` interaction matrix.
5. **Geographic & Correlation Analysis:** Mapped state-level delivery performance across 18 states and analyzed numerical correlations.
6. **Automated Reporting & Testing:** Packaged core logic into `src/` with automated Excel export (`Reports/Ecommerce_Shipping_KPI_Report.xlsx`) and unit tests (`tests/test_shipping_analytics.py`).

---

## 5. Key Findings

### Executive KPI Summary (`5,070` Completed Orders)
| Metric | Value |
|---|---|
| **Total Completed Orders** | `5,070` |
| **Average Delivery Duration** | `5.70 days` |
| **On-Time Delivery Rate** | `56.67%` |
| **Delivery Delay Percentage** | `43.33%` |
| **Average Delay (All Orders / Delayed Only)** | `0.47 days` / `1.08 days` |

### Weekday, Weekend & Holiday Impact
| Segment | Orders | Avg Delivery | Avg Delay | On-Time Rate |
|---|---:|---:|---:|---:|
| **Weekday Orders** | 3,603 | 5.44 days | 0.35 days | 64.70% |
| **Weekend Orders** | 1,467 | 6.35 days | 0.77 days | 36.95% |
| **Non-Holiday Period** | 4,238 | 5.41 days | 0.28 days | 65.38% |
| **Holiday Period** | 832 | 7.21 days | 1.45 days | 12.26% |

- **Weekend Lag:** Orders placed on **Saturday** average `6.50 days` (`33.93%` on-time) vs. **Friday** at `5.22 days` (`66.67%` on-time) — a `0.91-day` gap between weekend and weekday orders.
- **Peak Seasonality:** November–December surges drive monthly averages up to `6.99 days` (Dec 2024) and `6.83 days` (Dec 2025), compared to `5.06–5.28 days` in spring/summer months.

### Carrier & Warehouse Benchmarks
| Carrier | Orders | Avg Delivery | Avg Delay | On-Time Rate |
|---|---:|---:|---:|---:|
| **FedEx** | 1,312 | 5.18 days | 0.25 days | 71.95% |
| **UPS** | 1,263 | 5.45 days | 0.36 days | 63.34% |
| **DHL** | 774 | 5.79 days | 0.46 days | 54.91% |
| **USPS** | 1,130 | 6.18 days | 0.64 days | 44.96% |
| **OnTrac** | 591 | 6.39 days | 0.87 days | 33.16% |

| Warehouse | Orders | Avg Delivery | Avg Delay | On-Time Rate |
|---|---:|---:|---:|---:|
| **WH-Midwest (IL)** | 986 | 5.11 days | 0.30 days | 67.75% |
| **WH-South (TX)** | 1,040 | 5.35 days | 0.36 days | 64.13% |
| **WH-East (NJ)** | 1,202 | 5.71 days | 0.50 days | 55.49% |
| **WH-Southeast (GA)** | 701 | 5.93 days | 0.68 days | 44.22% |
| **WH-West (CA)** | 1,141 | 6.38 days | 0.56 days | 49.17% |

- **Route Bottleneck Matrix:** The highest mean delays occur when **OnTrac** dispatches out of `WH-West (CA)` (`1.15 days` delay) and `WH-Southeast (GA)` (`1.10 days` delay), compared to `0.16 days` for **FedEx** out of `WH-Midwest (IL)` and `WH-South (TX)`.
- **State Bottlenecks:** Slowest destinations are **WA** (`7.09 days`, `31.25%` on-time), **MN** (`6.37 days`, `38.51%` on-time), **AZ** (`6.23 days`), **MA** (`6.08 days`), and **CO** (`5.99 days`); fastest are **TN** (`5.18 days`), **MI** (`5.32 days`), and **IL** (`5.35 days`).
- **Correlations:** `Distance_km` correlates positively with `Shipping_Cost_USD` (`r = 0.59`) and `Delivery_Days` (`r = 0.36`), while higher `Shipping_Cost_USD` (Express/Next-Day tiers) correlates negatively with `Delivery_Days` (`r = -0.20`).

<details>
<summary><strong>View All Detailed Visualizations (9 Charts)</strong></summary>

| Time-Series & Calendar | Carriers, Warehouses & Routes |
|---|---|
| ![Weekday Analysis](Charts/weekday_analysis.png) | ![Carrier Performance](Charts/carrier_performance.png) |
| ![Weekend vs Weekday](Charts/weekend_vs_weekday.png) | ![Warehouse Performance](Charts/warehouse_performance.png) |
| ![Monthly Trends](Charts/monthly_trends.png) | ![Warehouse x Carrier Heatmap](Charts/carrier_warehouse_heatmap.png) |
| ![Holiday Analysis](Charts/holiday_analysis.png) | ![State Performance](Charts/state_performance.png) |

![Correlation Heatmap](Charts/correlation_heatmap.png)

</details>

---

## 6. Business Recommendations
1. **Improve regional logistics planning:** Pre-position inventory closer to Pacific Northwest and Mountain corridors (`WA`, `MN`, `AZ`, `CO`) and re-route `WA` volume through lower-delay hubs.
2. **Rebalance carrier allocation:** Shift SLA-sensitive orders from `OnTrac` (`33.16%` on-time) and `USPS` (`44.96%` on-time) toward `FedEx` (`71.95%`) and `UPS` (`63.34%`), especially out of `WH-West (CA)` and `WH-Southeast (GA)`.
3. **Introduce weekend fulfillment shifts:** Closing the `0.91-day` weekend dispatch gap with Saturday/Sunday carrier pickups can raise overall on-time performance substantially.
4. **Scale peak & holiday capacity:** Add temporary carrier capacity and adjust customer-facing promised delivery estimates ahead of November–December and documented retail holiday windows.

---

## 7. Conclusion
By combining exploratory data analysis, operational SLA benchmarking, and automated Excel reporting, this project pinpoints where delays originate—weekend dispatch gaps, holiday surges, specific carrier-warehouse pairings, and distant destination states—providing a clear roadmap to improve delivery reliability and customer satisfaction.

---

## Repository Structure & Quick Start

```text
Ecommerce_Shipping_Analysis/
├── Charts/                              # 10 publication-grade 300 DPI PNG visualizations
├── Dataset/
│   └── ecommerce_shipping.csv           # Raw dataset (5,224 records, 14 columns)
├── Notebook/
│   └── Ecommerce_Shipping_Analysis.ipynb # Executed end-to-end analysis notebook
├── Reports/
│   └── Ecommerce_Shipping_KPI_Report.xlsx # Multi-sheet formatted Excel KPI workbook
├── src/
│   ├── __init__.py
│   ├── shipping_analytics.py            # Modular cleaning & KPI aggregation functions
│   └── generate_report.py               # Automated Excel KPI report generator
├── tests/
│   └── test_shipping_analytics.py       # Unit tests for data cleaning & KPI invariants
├── README.md
└── requirements.txt
```

### Run Locally
```powershell
# 1. Create and activate virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run unit tests
python -m unittest discover -s tests -v

# 4. Generate the multi-sheet Excel KPI report
python -m src.generate_report

# 5. Launch the Jupyter Notebook
cd Notebook
jupyter notebook Ecommerce_Shipping_Analysis.ipynb
```

---

## Author & License
- **Nisarg Pawar** — Data Analytics & Engineering ([GitHub @nisarg600](https://github.com/nisarg600))
- Licensed under the [MIT License](../LICENSE).
