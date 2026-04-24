import pandas as pd
import os


def export_excel_report(
    kpis: dict,
    monthly: pd.DataFrame,
    by_cat: pd.DataFrame,
    by_region: pd.DataFrame,
    top: pd.DataFrame,
    rep_df: pd.DataFrame,
    turnover: pd.DataFrame,
    output_path: str,
):
    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        # KPI Summary sheet
        kpi_df = pd.DataFrame(list(kpis.items()), columns=["KPI", "Value"])
        kpi_df.to_excel(writer, sheet_name="KPI Summary", index=False)

        monthly.to_excel(writer, sheet_name="Monthly Revenue", index=False)
        by_cat.to_excel(writer, sheet_name="By Category", index=False)
        by_region.to_excel(writer, sheet_name="By Region", index=False)
        top.to_excel(writer, sheet_name="Top Products", index=False)
        rep_df.to_excel(writer, sheet_name="Sales Rep Performance", index=False)
        turnover.to_excel(writer, sheet_name="Inventory Turnover", index=False)

        # Auto-fit columns
        for sheet_name in writer.sheets:
            ws = writer.sheets[sheet_name]
            for col in ws.columns:
                max_len = max(len(str(cell.value)) if cell.value else 0 for cell in col)
                ws.column_dimensions[col[0].column_letter].width = min(max_len + 4, 40)

    print(f"[Exporter] Report saved: {output_path}")
