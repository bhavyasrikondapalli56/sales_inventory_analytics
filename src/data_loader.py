import pandas as pd
import os


def load_sales(path: str) -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["date"])
    print(f"[Loader] Sales: {len(df)} rows, {df.shape[1]} columns")
    return df


def load_inventory(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    print(f"[Loader] Inventory: {len(df)} rows, {df.shape[1]} columns")
    return df


def load_all(data_dir: str) -> tuple[pd.DataFrame, pd.DataFrame]:
    sales = load_sales(os.path.join(data_dir, "sales_data.csv"))
    inventory = load_inventory(os.path.join(data_dir, "inventory_data.csv"))
    return sales, inventory
