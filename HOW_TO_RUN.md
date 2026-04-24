# How to Run — Sales & Inventory Analytics Pipeline

## Prerequisites

- Python 3.10 or higher
- pip (Python package manager)
- ~50 MB free disk space

---

## Step-by-Step Setup

### 1. Open Terminal

Navigate to the project folder:

```bash
cd path/to/project1_sales_inventory_analytics
```

### 2. (Optional) Create a Virtual Environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Expected output:
```
Successfully installed pandas-2.x numpy-1.x matplotlib-3.x openpyxl-3.x
```

### 4. Run the Pipeline

```bash
python main.py
```

---

## What Happens When You Run It

The pipeline runs 6 sequential steps and prints progress at each:

```
>>> Generating sample data...
Generated sales_data.csv — 1210 rows
Generated inventory_data.csv — 10 rows

>>> Loading data...
[Loader] Sales: 1210 rows, 12 columns
[Loader] Inventory: 10 rows, 9 columns

>>> Cleaning data...
[Cleaner] Removed 10 duplicate rows
[Cleaner] Imputed 36 missing revenue values
[Cleaner] Clean sales shape: (1200, 15)
[Cleaner] Clean inventory shape: (10, 11)

>>> Calculating KPIs...
===== KPI SUMMARY =====
  Total Revenue ($): 4,123,456.78
  Total Profit ($): 1,512,345.67
  Overall Margin (%): 36.68
  Total Orders: 1,200
  Avg Order Value ($): 3,436.21
  Low Stock Items: 3
  Total Inventory Value ($): 98,450.00

>>> Generating charts...
[Viz] Saved monthly_revenue.png
[Viz] Saved category_breakdown.png
[Viz] Saved region_performance.png
[Viz] Saved top_products.png
[Viz] Saved sales_rep_performance.png
[Viz] Saved inventory_status.png

>>> Exporting Excel report...
[Exporter] Report saved: output/sales_inventory_report.xlsx

===== PIPELINE COMPLETE =====
Charts  -> output/charts/
Report  -> output/sales_inventory_report.xlsx
```

---

## Output Files

After running, the `output/` folder contains:

```
output/
├── charts/
│   ├── monthly_revenue.png
│   ├── category_breakdown.png
│   ├── region_performance.png
│   ├── top_products.png
│   ├── sales_rep_performance.png
│   └── inventory_status.png
└── sales_inventory_report.xlsx   ← Open in Excel
```

The Excel file has 7 sheets:
1. **KPI Summary** — headline numbers
2. **Monthly Revenue** — month-by-month breakdown
3. **By Category** — category performance
4. **By Region** — regional split
5. **Top Products** — best sellers
6. **Sales Rep Performance** — individual rep metrics
7. **Inventory Turnover** — stock movement analysis

---

## Running Individual Modules

You can run individual components independently:

```bash
# Only generate data
python data/generate_data.py

# Test KPI calculations only
python -c "
import pandas as pd, sys
sys.path.insert(0, '.')
from src.data_cleaner import clean_sales, clean_inventory
from src.data_loader import load_all
from src import kpi_calculator as kpi
sales, inv = load_all('data')
sales = clean_sales(sales)
inv = clean_inventory(inv)
print(kpi.summary_kpis(sales, inv))
"
```

---

## Troubleshooting

| Error | Fix |
|-------|-----|
| `ModuleNotFoundError: pandas` | Run `pip install -r requirements.txt` |
| `FileNotFoundError: sales_data.csv` | Run `python data/generate_data.py` first |
| Charts not showing | Charts save to `output/charts/` — open the PNG files directly |
| Excel file locked | Close Excel before re-running the pipeline |
