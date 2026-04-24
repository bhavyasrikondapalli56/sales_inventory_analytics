# Project Overview — Sales & Inventory Analytics Pipeline

## Background & Motivation

In any equipment or product-based business, two of the most critical operational datasets are **sales transactions** and **inventory levels**. Business leaders need to answer questions like:

- Which products and regions are driving the most revenue?
- Are profit margins healthy, or are discounts eroding them?
- Which products are at risk of stockout?
- How efficiently is inventory turning over?

This project simulates exactly the kind of reporting and analytics work a Data Analyst would own — from raw CSV data all the way to a stakeholder-ready Excel report with KPIs and charts.

---

## Business Domain

**Simulated Company:** An industrial equipment and parts distributor (similar to American Equipments and Parts LLC)

**Datasets Used:**
- **Sales Data** — 1,200 order records with product, region, sales rep, pricing, and discount info
- **Inventory Data** — Stock levels, reorder points, and valuation for 10 product SKUs

---

## Architecture — How the Pipeline Works

```
[Data Layer]          [Processing Layer]         [Output Layer]
generate_data.py  →   data_loader.py         →   output/charts/*.png
  (CSV files)     →   data_cleaner.py        →   output/sales_inventory_report.xlsx
                  →   kpi_calculator.py
                  →   visualizer.py
                  →   report_exporter.py
```

### Module Responsibilities

#### `data/generate_data.py`
Creates synthetic but realistic CSV files with intentional data issues:
- ~3% of revenue values are null (simulating missing entries)
- ~10 duplicate order rows (simulating ETL errors)
This makes the project a realistic data quality exercise, not just a clean-data demo.

#### `src/data_loader.py`
Simple CSV loading functions using `pd.read_csv()` with proper type parsing (dates as datetime). Acts as the data ingestion layer.

#### `src/data_cleaner.py`
Handles all data quality issues:
- **Deduplication** — removes rows with duplicate `order_id`
- **Null imputation** — recalculates missing revenue from `qty × price × (1 − discount)`
- **Feature engineering** — derives `profit`, `profit_margin_pct`, `year_month`, `month_name`, `stock_status`, `inventory_value`

#### `src/kpi_calculator.py`
Pure aggregation functions — each returns a clean DataFrame or dict:
- `summary_kpis()` — top-line business metrics
- `monthly_revenue()` — time-series aggregation
- `revenue_by_category()` / `revenue_by_region()` — dimensional slicing
- `top_products()` — ranked product performance
- `sales_rep_performance()` — individual contributor metrics
- `inventory_turnover()` — COGS-to-inventory ratio per SKU

#### `src/visualizer.py`
Generates 6 matplotlib charts:
1. **Monthly Revenue & Profit** — dual-axis bar + line (trend analysis)
2. **Category Breakdown** — horizontal bar + pie chart
3. **Regional Performance** — bar chart with labeled values
4. **Top 5 Products** — horizontal bar ranked by revenue
5. **Sales Rep Performance** — bar chart for individual KPIs
6. **Inventory Status** — pie (stock health) + bar (stock levels)

All charts are saved as PNG files in `output/charts/`.

#### `src/report_exporter.py`
Writes a multi-sheet `.xlsx` file using `openpyxl` via Pandas ExcelWriter. Each analysis table gets its own sheet with auto-fitted column widths for readability.

#### `main.py`
Orchestrates all steps in sequence. Can be thought of as the DAG (Directed Acyclic Graph) of the pipeline — each step depends on the previous one completing successfully.

---

## Key Analytical Concepts Used

| Concept | Where Applied |
|---------|--------------|
| Data Cleaning & Validation | `data_cleaner.py` — null imputation, deduplication |
| Exploratory Data Analysis | KPI calculator — groupby aggregations |
| KPI Tracking | `summary_kpis()` — revenue, profit, margin |
| Trend Analysis | `monthly_revenue()` — time-series |
| Inventory Turnover | `inventory_turnover()` — COGS/inventory ratio |
| Data Storytelling | `visualizer.py` — 6 business charts |
| Executive Reporting | `report_exporter.py` — Excel with 7 sheets |

---

## What a Recruiter / Hiring Manager Sees

This project demonstrates:

1. **End-to-end ownership** — from raw data to final deliverable
2. **Practical SQL/Pandas thinking** — groupby, aggregation, joins (merge)
3. **Data quality awareness** — handling nulls, duplicates proactively
4. **Business context** — KPIs tied to real business questions, not just academic exercises
5. **Communication skills** — clean charts and structured Excel reports ready for leadership

---

## Possible Extensions (to grow this project)

- Connect to a real PostgreSQL/BigQuery database instead of CSV files
- Add a Streamlit web dashboard for interactive filtering
- Automate monthly report emailing with smtplib
- Add forecasting with Prophet or statsmodels
- Export a Tableau-ready `.hyper` extract
