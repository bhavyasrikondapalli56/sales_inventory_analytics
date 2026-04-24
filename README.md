# Sales & Inventory Analytics Pipeline

A Python-based end-to-end data analytics pipeline that processes sales and inventory data, calculates key business KPIs, generates visualizations, and exports a multi-sheet Excel report — the exact type of work done by a Data Analyst in equipment/retail businesses.

---

## What This Project Does

- Generates realistic sales and inventory datasets (with intentional data quality issues)
- Cleans and validates the data (handles nulls, duplicates, type conversions)
- Calculates business KPIs: Revenue, Profit, Margin %, Order Volume, Inventory Turnover
- Produces 6 publication-ready charts
- Exports a 7-sheet Excel report ready for stakeholder review

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.10+ | Core language |
| Pandas | Data manipulation & EDA |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| OpenPyXL | Excel report generation |

---

## Project Structure

```
project1_sales_inventory_analytics/
├── data/
│   ├── generate_data.py        # Synthetic data generator
│   ├── sales_data.csv          # Auto-generated on first run
│   └── inventory_data.csv      # Auto-generated on first run
├── src/
│   ├── data_loader.py          # CSV loading utilities
│   ├── data_cleaner.py         # Cleaning & feature engineering
│   ├── kpi_calculator.py       # All KPI aggregation functions
│   ├── visualizer.py           # Chart generation (6 charts)
│   └── report_exporter.py      # Excel multi-sheet export
├── output/
│   ├── charts/                 # PNG chart files (auto-created)
│   └── sales_inventory_report.xlsx
├── main.py                     # Pipeline entry point
├── requirements.txt
├── HOW_TO_RUN.md
└── PROJECT_OVERVIEW.md
```

---

## Quick Start

```bash
# 1. Clone / navigate to project folder
cd project1_sales_inventory_analytics

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the pipeline
python main.py
```

Outputs appear in the `output/` folder.

---

## KPIs Calculated

- **Total Revenue & Profit** — absolute dollar values
- **Overall Profit Margin %** — revenue efficiency
- **Average Order Value** — pricing health indicator
- **Low Stock Alerts** — inventory risk flag
- **Inventory Turnover Ratio** — how fast stock moves
- **Revenue by Region / Category / Sales Rep** — performance segmentation

---

## Charts Generated

| Chart | Insight |
|-------|---------|
| Monthly Revenue & Profit | Trend over time (bar + line combo) |
| Revenue by Category | Horizontal bar + pie chart |
| Revenue by Region | Regional performance bar chart |
| Top 5 Products | Highest-earning products |
| Sales Rep Performance | Individual rep contribution |
| Inventory Stock Status | Low-stock pie + stock levels bar |

---

## Skills Demonstrated

- Data Cleaning & Validation (null imputation, deduplication)
- Exploratory Data Analysis (EDA)
- KPI Definition & Tracking
- Dashboard / Report Development
- Business Storytelling via visualizations
- Excel report generation for stakeholder delivery
