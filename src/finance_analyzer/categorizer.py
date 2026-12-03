"""Rule-based transaction categorization."""

from __future__ import annotations

import pandas as pd

from .config import CATEGORY_RULES, DEFAULT_CATEGORY


def categorize_description(description: str) -> str:
    """Return the category for a single transaction description."""
    text = description.lower()
    for category, keywords in CATEGORY_RULES.items():
        if any(keyword in text for keyword in keywords):
            return category
    return DEFAULT_CATEGORY


def add_categories(df: pd.DataFrame, column: str = "description") -> pd.DataFrame:
    """Return a copy of df with a 'category' column added."""
    result = df.copy()
    result["category"] = result[column].map(categorize_description)
    return result