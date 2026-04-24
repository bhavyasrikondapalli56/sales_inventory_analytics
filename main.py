"""
Sales & Inventory Analytics Pipeline
Entry point — run this to execute the full analysis pipeline.
"""

import os
import sys

BASE_DIR = os.path.dirname(__file__)
DATA_DIR = os.path.join(BASE_DIR, "data")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

sys.path.insert(0, BASE_DIR)

from data.generate_data import generate_sales_data, generate_inventory_data
from src.data_loader import load_all
from src.data_cleaner import clean_sales, clean_inventory
from src import kpi_calculator as kpi
from src.visualizer import generate_all
from src.report_exporter import export_excel_report


def run():
    os.makedirs(DATA_DIR, exist_ok=True)
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Step 1: Generate data if not present
    sales_path = os.path.join(DATA_DIR, "sales_data.csv")
    inv_path = os.path.join(DATA_DIR, "inventory_data.csv")
    if not os.path.exists(sales_path) or not os.path.exists(inv_path):
        print(">>> Generating sample data...")
        generate_sales_data().to_csv(sales_path, index=False)
        generate_inventory_data().to_csv(inv_path, index=False)

    # Step 2: Load
    print("\n>>> Loading data...")
    raw_sales, raw_inventory = load_all(DATA_DIR)

    # Step 3: Clean
    print("\n>>> Cleaning data...")
    sales = clean_sales(raw_sales)
    inventory = clean_inventory(raw_inventory)

    # Step 4: Calculate KPIs
    print("\n>>> Calculating KPIs...")
    kpis = kpi.summary_kpis(sales, inventory)
    print("\n===== KPI SUMMARY =====")
    for k, v in kpis.items():
        print(f"  {k}: {v:,.2f}" if isinstance(v, float) else f"  {k}: {v:,}")

    monthly = kpi.monthly_revenue(sales)
    by_cat = kpi.revenue_by_category(sales)
    by_region = kpi.revenue_by_region(sales)
    top = kpi.top_products(sales)
    rep_df = kpi.sales_rep_performance(sales)
    turnover = kpi.inventory_turnover(sales, inventory)

    # Step 5: Visualize
    print("\n>>> Generating charts...")
    charts_dir = os.path.join(OUTPUT_DIR, "charts")
    generate_all(monthly, by_cat, by_region, top, rep_df, inventory, charts_dir)

    # Step 6: Export Excel report
    print("\n>>> Exporting Excel report...")
    report_path = os.path.join(OUTPUT_DIR, "sales_inventory_report.xlsx")
    export_excel_report(kpis, monthly, by_cat, by_region, top, rep_df, turnover, report_path)

    print("\n===== PIPELINE COMPLETE =====")
    print(f"Charts  -> {charts_dir}")
    print(f"Report  -> {report_path}")


if __name__ == "__main__":
    run()
