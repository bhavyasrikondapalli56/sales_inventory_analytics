import pandas as pd


def clean_sales(df: pd.DataFrame) -> pd.DataFrame:
    before = len(df)

    # Remove duplicates
    df = df.drop_duplicates(subset=["order_id"])
    print(f"[Cleaner] Removed {before - len(df)} duplicate rows")

    # Fill missing revenue from quantity * price * (1 - discount)
    mask = df["revenue"].isna()
    df = df.copy()
    df.loc[mask, "revenue"] = (
        df.loc[mask, "quantity"] * df.loc[mask, "unit_price"] * (1 - df.loc[mask, "discount_pct"])
    ).round(2)
    print(f"[Cleaner] Imputed {mask.sum()} missing revenue values")

    # Derive profit and margin
    df["profit"] = (df["revenue"] - df["cogs"]).round(2)
    df["profit_margin_pct"] = ((df["profit"] / df["revenue"]) * 100).round(2)

    # Ensure date is datetime
    df["date"] = pd.to_datetime(df["date"])
    df["year_month"] = df["date"].dt.to_period("M").astype(str)
    df["month_name"] = df["date"].dt.strftime("%b %Y")

    print(f"[Cleaner] Clean sales shape: {df.shape}")
    return df.reset_index(drop=True)


def clean_inventory(df: pd.DataFrame) -> pd.DataFrame:
    df["stock_status"] = df.apply(
        lambda r: "Low Stock" if r["stock_on_hand"] <= r["reorder_point"] else "Adequate",
        axis=1,
    )
    df["inventory_value"] = (df["stock_on_hand"] * df["unit_cost"]).round(2)
    print(f"[Cleaner] Clean inventory shape: {df.shape}")
    return df
