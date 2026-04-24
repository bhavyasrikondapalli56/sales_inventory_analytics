import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import os


PALETTE = ["#2563EB", "#16A34A", "#DC2626", "#D97706", "#7C3AED"]


def _save(fig, out_dir: str, name: str):
    path = os.path.join(out_dir, name)
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"[Viz] Saved {name}")


def plot_monthly_revenue(monthly: pd.DataFrame, out_dir: str):
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.bar(monthly["year_month"], monthly["revenue"], color=PALETTE[0], alpha=0.85, label="Revenue")
    ax2 = ax.twinx()
    ax2.plot(monthly["year_month"], monthly["profit"], color=PALETTE[1], marker="o", linewidth=2, label="Profit")
    ax.set_title("Monthly Revenue & Profit", fontsize=14, fontweight="bold")
    ax.set_xlabel("Month")
    ax.set_ylabel("Revenue ($)")
    ax2.set_ylabel("Profit ($)")
    ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f"${x:,.0f}"))
    ax2.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f"${x:,.0f}"))
    plt.xticks(rotation=45, ha="right")
    lines1, labels1 = ax.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax.legend(lines1 + lines2, labels1 + labels2, loc="upper left")
    fig.tight_layout()
    _save(fig, out_dir, "monthly_revenue.png")


def plot_category_breakdown(by_cat: pd.DataFrame, out_dir: str):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    ax1.barh(by_cat["category"], by_cat["revenue"], color=PALETTE[:len(by_cat)])
    ax1.set_title("Revenue by Category", fontweight="bold")
    ax1.xaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f"${x:,.0f}"))
    ax1.set_xlabel("Revenue ($)")

    wedges, texts, autotexts = ax2.pie(
        by_cat["revenue"], labels=by_cat["category"],
        autopct="%1.1f%%", colors=PALETTE[:len(by_cat)], startangle=90
    )
    ax2.set_title("Revenue Share by Category", fontweight="bold")
    fig.tight_layout()
    _save(fig, out_dir, "category_breakdown.png")


def plot_region_performance(by_region: pd.DataFrame, out_dir: str):
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.bar(by_region["region"], by_region["revenue"], color=PALETTE)
    ax.bar_label(bars, fmt="$%.0f", padding=3, fontsize=9)
    ax.set_title("Revenue by Region", fontsize=13, fontweight="bold")
    ax.set_ylabel("Revenue ($)")
    ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f"${x:,.0f}"))
    fig.tight_layout()
    _save(fig, out_dir, "region_performance.png")


def plot_top_products(top: pd.DataFrame, out_dir: str):
    fig, ax = plt.subplots(figsize=(10, 5))
    colors = [PALETTE[0] if p > 0 else PALETTE[2] for p in top["profit"]]
    bars = ax.barh(top["product_name"], top["revenue"], color=colors)
    ax.bar_label(bars, fmt="$%.0f", padding=3, fontsize=9)
    ax.set_title("Top 5 Products by Revenue", fontsize=13, fontweight="bold")
    ax.set_xlabel("Revenue ($)")
    ax.xaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f"${x:,.0f}"))
    ax.invert_yaxis()
    fig.tight_layout()
    _save(fig, out_dir, "top_products.png")


def plot_sales_rep(rep_df: pd.DataFrame, out_dir: str):
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(rep_df["sales_rep"], rep_df["revenue"], color=PALETTE)
    ax.set_title("Sales Rep Performance", fontsize=13, fontweight="bold")
    ax.set_ylabel("Revenue ($)")
    ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f"${x:,.0f}"))
    plt.xticks(rotation=20, ha="right")
    fig.tight_layout()
    _save(fig, out_dir, "sales_rep_performance.png")


def plot_inventory_status(inventory: pd.DataFrame, out_dir: str):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    status_counts = inventory["stock_status"].value_counts()
    ax1.pie(status_counts, labels=status_counts.index, autopct="%1.0f%%",
            colors=[PALETTE[1], PALETTE[2]], startangle=90)
    ax1.set_title("Inventory Stock Status", fontweight="bold")

    ax2.barh(inventory["product_name"], inventory["stock_on_hand"], color=PALETTE[0], alpha=0.8)
    ax2.axvline(inventory["reorder_point"].mean(), color=PALETTE[2], linestyle="--", label="Avg Reorder Point")
    ax2.set_title("Stock on Hand per Product", fontweight="bold")
    ax2.set_xlabel("Units")
    ax2.legend()
    fig.tight_layout()
    _save(fig, out_dir, "inventory_status.png")


def generate_all(monthly, by_cat, by_region, top, rep_df, inventory, out_dir: str):
    os.makedirs(out_dir, exist_ok=True)
    plot_monthly_revenue(monthly, out_dir)
    plot_category_breakdown(by_cat, out_dir)
    plot_region_performance(by_region, out_dir)
    plot_top_products(top, out_dir)
    plot_sales_rep(rep_df, out_dir)
    plot_inventory_status(inventory, out_dir)
    print(f"[Viz] All charts saved to {out_dir}")
