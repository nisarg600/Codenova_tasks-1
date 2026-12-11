# E-Commerce Shipping & Delivery Analysis

## 1. Project Overview
This project analyzes e-commerce shipping and delivery data to evaluate logistics performance, delivery delays, and regional bottlenecks across **5,224 raw order records** (**5,070 completed deliveries** after removing duplicates and non-completed orders).

## 2. Objectives
- Calculate average delivery duration.
- Analyze on-time delivery rates.
- Calculate delivery delay percentages.
- Compare weekday and weekend delivery performance.
- Evaluate carrier and warehouse performance.
- Identify regional (state-wise) delivery bottlenecks and seasonal/holiday trends.

## 3. Technologies Used
- **Python** (3.14)
- **Pandas** (Data cleaning and analysis)
- **NumPy** (Numerical calculations)
- **Matplotlib** (Creating graphs)
- **Seaborn** (Statistical visualizations)
- **Jupyter Notebook** (Interactive analysis and execution)
- **OpenPyXL** (Spreadsheet export/interop support)

## 4. Methodology
1. **Data Collection & Inspection:** Loaded `Dataset/ecommerce_shipping.csv` (5,224 rows, 14 columns) and inspected schema, missing values, duplicates, and status distributions.
2. **Data Cleaning:** Removed 24 exact duplicate rows, converted `Order_Date`, `Promised_Delivery_Date`, and `Actual_Delivery_Date` to datetime, investigated missing delivery dates (85 `Cancelled` and 20 `Returned` records), and filtered to 5,070 completed deliveries (`Delivered` and `Delayed`).
3. **KPI Calculation:** Computed `Delivery_Days`, `On_Time` flag, `On-Time Delivery Rate`, `Delivery Delay Percentage`, and `Delay_Days`.
4. **Time-Series Analysis:** Analyzed delivery duration across weekdays, weekend vs. weekday orders, monthly trends (Jan 2024 – Dec 2025), and a documented holiday calendar (`Holiday_Period`).
5. **Carrier & Warehouse Analysis:** Aggregated average delivery duration, average delay, on-time rate, and order volume across 5 carriers and 5 warehouses.
6. **Geographic & Correlation Analysis:** Evaluated state-wise delivery performance across 18 customer states and plotted a correlation heatmap of numerical shipping metrics.
7. **Business Recommendations:** Derived actionable logistics improvements from the empirical bottlenecks.

## 5. Key Findings
From the executed notebook ([Notebook/Ecommerce_Shipping_Analysis.ipynb](Notebook/Ecommerce_Shipping_Analysis.ipynb)):

- **Overall Delivery KPIs (5,070 completed deliveries):**
  - **Average Delivery Duration:** `5.70 days`
  - **On-Time Delivery Rate:** `56.67%`
  - **Delivery Delay Percentage:** `43.33%`
  - **Average Delay:** `0.47 days` across all completed orders (`1.08 days` among delayed orders only)
- **Weekday vs. Weekend Performance:**
  - **Weekday orders** (`3,603` orders) averaged **`5.44 days`** with a **`64.70%`** on-time rate (`0.35 days` average delay).
  - **Weekend orders** (`1,467` orders) averaged **`6.35 days`** with only a **`36.95%`** on-time rate (`0.77 days` average delay) — Saturday had the slowest average delivery at `6.50 days` (`33.93%` on-time), compared to Friday at `5.22 days` (`66.67%` on-time).
- **Monthly & Holiday Trends:**
  - Peak winter months **November and December** showed the longest average delivery durations (`6.03`–`6.99 days` in Nov–Dec 2024; `6.35`–`6.83 days` in Nov–Dec 2025), compared to `5.06`–`5.28 days` in spring/summer lows (Apr 2024 `5.20d`, Aug 2024 `5.13d`, Jun 2025 `5.06d`).
  - **Holiday periods** (`832` orders) averaged **`7.21 days`** (`1.45 days` average delay, **`12.26%`** on-time rate), whereas **non-holiday periods** (`4,238` orders) averaged **`5.41 days`** (`0.28 days` average delay, **`65.38%`** on-time rate).
- **Carrier Performance:**
  - **Best performing:** `FedEx` (`5.18 days` average delivery, `0.25 days` average delay, `71.95%` on-time across `1,312` orders), followed by `UPS` (`5.45 days`, `63.34%` on-time).
  - **Slowest performing:** `OnTrac` (`6.39 days` average delivery, `0.87 days` average delay, `33.16%` on-time across `591` orders) and `USPS` (`6.18 days`, `0.64 days` delay, `44.96%` on-time across `1,130` orders).
- **Warehouse Performance:**
  - **Fastest / Most Reliable:** `WH-Midwest (IL)` (`5.11 days` average delivery, `0.30 days` delay, `67.75%` on-time across `986` orders) and `WH-South (TX)` (`5.35 days`, `64.13%` on-time).
  - **Highest Bottlenecks:** `WH-West (CA)` (`6.38 days` average delivery, `0.56 days` delay, `49.17%` on-time across `1,141` orders) and `WH-Southeast (GA)` (`5.93 days`, highest average delay at `0.68 days`, `44.22%` on-time across `701` orders).
- **State-Wise Bottlenecks:**
  - Slowest destination states were **WA** (`7.09 days`, `31.25%` on-time), **MN** (`6.37 days`, `38.51%` on-time), **AZ** (`6.23 days`, `45.49%` on-time), **MA** (`6.08 days`), and **CO** (`5.99 days`).
  - Fastest destination states included **TN** (`5.18 days`), **MI** (`5.32 days`), and **IL** (`5.35 days`).
- **Numerical Correlations:**
  - `Distance_km` correlates positively with `Shipping_Cost_USD` (`r = 0.59`) and `Delivery_Days` (`r = 0.36`), while higher `Shipping_Cost_USD` (driven by Express/Next-Day tiers) correlates negatively with `Delivery_Days` (`r = -0.20`).

## 6. Business Recommendations
1. **Improve logistics planning in high-delay states:** Pre-position regional inventory or partner with faster regional carriers for shipments to `WA`, `MN`, `AZ`, `MA`, and `CO`.
2. **Review carrier performance regularly:** Shift volume away from `OnTrac` and `USPS` on time-sensitive routes toward `FedEx` and `UPS`, or enforce stricter SLA penalties.
3. **Optimize warehouse operations & weekend dispatch:** Address processing bottlenecks at `WH-West (CA)` and `WH-Southeast (GA)`, and introduce Saturday/Sunday fulfillment shifts to close the `0.91-day` weekend delivery gap.
4. **Prepare additional logistics capacity during peak & holiday periods:** Scale carrier capacity and adjust promised delivery windows ahead of November–December and documented retail holiday peaks.

## 7. Conclusion
The project provides clear, data-driven insights into e-commerce shipping performance across time, carriers, warehouses, and states, highlighting concrete opportunities to reduce delivery delays, optimize fulfillment operations, and improve customer satisfaction.

---

## Project Structure & How to Run
```text
Ecommerce_Shipping_Analysis/
├── Dataset/
│   └── ecommerce_shipping.csv
├── Notebook/
│   └── Ecommerce_Shipping_Analysis.ipynb
├── Charts/
│   ├── weekday_analysis.png
│   ├── weekend_vs_weekday.png
│   ├── monthly_trends.png
│   ├── holiday_analysis.png
│   ├── carrier_performance.png
│   ├── warehouse_performance.png
│   ├── state_performance.png
│   └── correlation_heatmap.png
├── README.md
└── requirements.txt
```

To launch Jupyter Notebook using the project's virtual environment:
```powershell
cd Ecommerce_Shipping_Analysis\Notebook
..\.venv\Scripts\jupyter.exe notebook Ecommerce_Shipping_Analysis.ipynb
```
