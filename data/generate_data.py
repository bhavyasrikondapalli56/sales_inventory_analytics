import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

np.random.seed(42)

PRODUCTS = [
    ("P001", "Industrial Pump", "Machinery", 1200, 800),
    ("P002", "Hydraulic Valve", "Parts", 350, 180),
    ("P003", "Steel Coupling", "Parts", 95, 40),
    ("P004", "Electric Motor", "Machinery", 2500, 1600),
    ("P005", "Bearing Set", "Parts", 75, 30),
    ("P006", "Pressure Gauge", "Instruments", 120, 60),
    ("P007", "Air Compressor", "Machinery", 3200, 2100),
    ("P008", "Safety Valve", "Parts", 210, 100),
    ("P009", "Digital Sensor", "Instruments", 450, 250),
    ("P010", "Gear Assembly", "Machinery", 890, 550),
]

REGIONS = ["North", "South", "East", "West", "Central"]
SALES_REPS = ["Alice Morgan", "Bob Chen", "Carol Davis", "David Lee", "Emma Wilson"]


def generate_sales_data(n=1200):
    start_date = datetime(2024, 1, 1)
    rows = []
    for i in range(n):
        pid, pname, category, price, cost = PRODUCTS[np.random.randint(0, len(PRODUCTS))]
        qty = np.random.randint(1, 50)
        discount = np.random.choice([0, 0.05, 0.10, 0.15], p=[0.5, 0.25, 0.15, 0.10])
        region = np.random.choice(REGIONS)
        rep = np.random.choice(SALES_REPS)
        sale_date = start_date + timedelta(days=np.random.randint(0, 365))
        revenue = round(qty * price * (1 - discount), 2)
        cogs = round(qty * cost, 2)
        # Introduce some nulls for cleaning exercise
        if np.random.random() < 0.03:
            revenue = None
        rows.append({
            "order_id": f"ORD-{10000 + i}",
            "date": sale_date.strftime("%Y-%m-%d"),
            "product_id": pid,
            "product_name": pname,
            "category": category,
            "region": region,
            "sales_rep": rep,
            "quantity": qty,
            "unit_price": price,
            "discount_pct": discount,
            "revenue": revenue,
            "cogs": cogs,
        })
    df = pd.DataFrame(rows)
    # Add a few duplicate rows for cleaning exercise
    dupes = df.sample(10)
    df = pd.concat([df, dupes], ignore_index=True)
    return df


def generate_inventory_data():
    rows = []
    for pid, pname, category, price, cost in PRODUCTS:
        stock = np.random.randint(20, 500)
        reorder_point = np.random.randint(30, 80)
        max_stock = np.random.randint(400, 600)
        rows.append({
            "product_id": pid,
            "product_name": pname,
            "category": category,
            "unit_cost": cost,
            "unit_price": price,
            "stock_on_hand": stock,
            "reorder_point": reorder_point,
            "max_stock": max_stock,
            "warehouse": np.random.choice(["WH-A", "WH-B", "WH-C"]),
        })
    return pd.DataFrame(rows)


if __name__ == "__main__":
    out_dir = os.path.dirname(__file__)
    sales = generate_sales_data()
    sales.to_csv(os.path.join(out_dir, "sales_data.csv"), index=False)
    print(f"Generated sales_data.csv — {len(sales)} rows")

    inventory = generate_inventory_data()
    inventory.to_csv(os.path.join(out_dir, "inventory_data.csv"), index=False)
    print(f"Generated inventory_data.csv — {len(inventory)} rows")
