import pandas as pd
import numpy as np


def summary_kpis(sales: pd.DataFrame, inventory: pd.DataFrame) -> dict:
    total_revenue = sales["revenue"].sum()
    total_profit = sales["profit"].sum()
    total_orders = sales["order_id"].nunique()
    avg_order_value = total_revenue / total_orders if total_orders else 0
    overall_margin = (total_profit / total_revenue * 100) if total_revenue else 0
    low_stock_items = (inventory["stock_status"] == "Low Stock").sum()
    total_inventory_value = inventory["inventory_value"].sum()

    kpis = {
        "Total Revenue ($)": round(total_revenue, 2),
        "Total Profit ($)": round(total_profit, 2),
        "Overall Margin (%)": round(overall_margin, 2),
        "Total Orders": total_orders,
        "Avg Order Value ($)": round(avg_order_value, 2),
        "Low Stock Items": int(low_stock_items),
        "Total Inventory Value ($)": round(total_inventory_value, 2),
    }
    return kpis


def monthly_revenue(sales: pd.DataFrame) -> pd.DataFrame:
    return (
        sales.groupby("year_month")
        .agg(revenue=("revenue", "sum"), orders=("order_id", "nunique"), profit=("profit", "sum"))
        .round(2)
        .reset_index()
        .sort_values("year_month")
    )


def revenue_by_category(sales: pd.DataFrame) -> pd.DataFrame:
    return (
        sales.groupby("category")
        .agg(revenue=("revenue", "sum"), profit=("profit", "sum"), orders=("order_id", "nunique"))
        .round(2)
        .reset_index()
        .sort_values("revenue", ascending=False)
    )


def revenue_by_region(sales: pd.DataFrame) -> pd.DataFrame:
    return (
        sales.groupby("region")
        .agg(revenue=("revenue", "sum"), profit=("profit", "sum"), orders=("order_id", "nunique"))
        .round(2)
        .reset_index()
        .sort_values("revenue", ascending=False)
    )


def top_products(sales: pd.DataFrame, n: int = 5) -> pd.DataFrame:
    return (
        sales.groupby(["product_id", "product_name"])
        .agg(revenue=("revenue", "sum"), qty_sold=("quantity", "sum"), profit=("profit", "sum"))
        .round(2)
        .reset_index()
        .sort_values("revenue", ascending=False)
        .head(n)
    )


def sales_rep_performance(sales: pd.DataFrame) -> pd.DataFrame:
    return (
        sales.groupby("sales_rep")
        .agg(revenue=("revenue", "sum"), orders=("order_id", "nunique"), profit=("profit", "sum"))
        .round(2)
        .reset_index()
        .sort_values("revenue", ascending=False)
    )


def inventory_turnover(sales: pd.DataFrame, inventory: pd.DataFrame) -> pd.DataFrame:
    cogs_by_product = sales.groupby("product_id")["cogs"].sum().reset_index()
    merged = inventory.merge(cogs_by_product, on="product_id", how="left").fillna(0)
    merged["avg_inventory_value"] = merged["inventory_value"]
    merged["turnover_ratio"] = (merged["cogs"] / merged["avg_inventory_value"]).round(2)
    return merged[["product_id", "product_name", "stock_on_hand", "stock_status",
                    "inventory_value", "cogs", "turnover_ratio"]].sort_values("turnover_ratio", ascending=False)
