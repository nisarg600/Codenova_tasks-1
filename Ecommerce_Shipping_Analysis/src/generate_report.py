"""CLI entry point to run the analytics pipeline and export an Excel KPI workbook."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

from .shipping_analytics import (
    clean_shipping_data,
    compute_core_kpis,
    compute_delay_metrics,
    load_raw_data,
    summarize_by_dimension,
    summarize_monthly_trends,
    summarize_weekdays,
)


def _style_worksheet(ws) -> None:
    """Apply clean header styling and auto-fit column widths to an openpyxl sheet."""
    header_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
    header_font = Font(color="FFFFFF", bold=True)

    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center")

    ws.freeze_panes = "A2"

    for col_idx, col_cells in enumerate(ws.columns, start=1):
        max_len = max((len(str(c.value)) if c.value is not None else 0) for c in col_cells)
        ws.column_dimensions[get_column_letter(col_idx)].width = min(max_len + 4, 42)


def export_excel_report(project_root: str | Path | None = None) -> Path:
    """Run the full analysis and export a multi-sheet Excel KPI report."""
    root = Path(project_root) if project_root else Path(__file__).resolve().parent.parent
    csv_path = root / "Dataset" / "ecommerce_shipping.csv"
    reports_dir = root / "Reports"
    reports_dir.mkdir(parents=True, exist_ok=True)
    output_path = reports_dir / "Ecommerce_Shipping_KPI_Report.xlsx"

    raw_df = load_raw_data(csv_path)
    cleaned_df, audit = clean_shipping_data(raw_df)
    df = compute_delay_metrics(cleaned_df)

    sheets = {
        "Executive_KPIs": compute_core_kpis(df),
        "Data_Audit": pd.DataFrame(
            [{"Stage": k.replace("_", " ").title(), "Rows": v} for k, v in audit.items()]
        ),
        "Carrier_Performance": summarize_by_dimension(df, "Carrier").reset_index(),
        "Warehouse_Performance": summarize_by_dimension(df, "Warehouse").reset_index(),
        "Shipping_Mode": summarize_by_dimension(df, "Shipping_Mode").reset_index(),
        "State_Performance": summarize_by_dimension(
            df, "Customer_State", ascending=True
        ).reset_index(),
        "Weekday_Analysis": summarize_weekdays(df).reset_index(),
        "Weekend_vs_Weekday": summarize_by_dimension(df, "Day_Type").reset_index(),
        "Holiday_Analysis": summarize_by_dimension(df, "Holiday_Period").reset_index(),
        "Monthly_Trends": summarize_monthly_trends(df).reset_index(),
    }

    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        for sheet_name, table in sheets.items():
            table.to_excel(writer, sheet_name=sheet_name, index=False)
            _style_worksheet(writer.book[sheet_name])

    return output_path


if __name__ == "__main__":
    report_path = export_excel_report()
    print(f"Exported Excel KPI report to: {report_path}")
