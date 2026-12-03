"""Command-line entry point."""

from __future__ import annotations

import argparse
from pathlib import Path

from .analyzer import plot_category_spending, spending_by_category, spending_by_month
from .categorizer import add_categories
from .loader import load_transactions


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="finance-analyzer",
        description="Analyze a bank transaction CSV.",
    )
    parser.add_argument("csv", type=Path, help="Path to the transactions CSV")
    return parser


def main() -> None:
    args = build_parser().parse_args()

    df = load_transactions(args.csv)
    df = add_categories(df)

    print(f"Loaded {len(df)} transactions from {args.csv}\n")

    print("Spending by month:")
    print(spending_by_month(df).to_string(), end="\n\n")

    print("Spending by category:")
    print(spending_by_category(df).to_string(), end="\n\n")

    chart = plot_category_spending(df)
    print(f"Chart saved to {chart}")


if __name__ == "__main__":
    main()
    