"""Aggregations and chart generation."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from .config import OUTPUTS


def spending_by_category(df: pd.DataFrame) -> pd.Series:
    """Total spending (positive amounts) per category."""
    spending = df.loc[df["amount"] < 0].copy()
    spending["amount"] = spending["amount"].abs()
    return spending.groupby("category")["amount"].sum().sort_values(ascending=False)


def spending_by_month(df: pd.DataFrame) -> pd.Series:
    """Total spending per month."""
    spending = df.loc[df["amount"] < 0].copy()
    spending["amount"] = spending["amount"].abs()
    return spending.groupby("month")["amount"].sum().sort_index()


def plot_category_spending(df: pd.DataFrame, out_dir: Path = OUTPUTS) -> Path:
    """Save a bar chart of spending by category; return the file path."""
    totals = spending_by_category(df)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "spending_by_category.png"

    fig, ax = plt.subplots(figsize=(8, 5))
    totals.plot(kind="bar", ax=ax, color="#4C72B0")
    ax.set_title("Spending by Category")
    ax.set_xlabel("Category")
    ax.set_ylabel("Amount")
    fig.tight_layout()
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    return out_path