"""Load and validate raw transaction CSVs."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

REQUIRED_COLUMNS = {"date", "description", "amount"}


def load_transactions(path: str | Path) -> pd.DataFrame:
    """Load a transactions CSV and normalize it.

    Expected columns: date, description, amount.
    Amounts are negative for spending, positive for income.
    """
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Transaction file not found: {path}")

    df = pd.read_csv(path)

    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"CSV missing required columns: {sorted(missing)}")

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

    bad_rows = df["date"].isna() | df["amount"].isna()
    if bad_rows.any():
        df = df.loc[~bad_rows].copy()

    df["month"] = df["date"].dt.to_period("M").astype(str)
    return df.sort_values("date").reset_index(drop=True) 