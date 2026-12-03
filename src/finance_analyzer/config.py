"""Central configuration: paths and category rules."""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_RAW = PROJECT_ROOT / "data" / "raw"
DATA_SAMPLE = PROJECT_ROOT / "data" / "sample"
OUTPUTS = PROJECT_ROOT / "outputs"

# Map lowercase substring -> category.
# First match wins, so put specific rules before general ones.
CATEGORY_RULES: dict[str, list[str]] = {
    "Food": ["restaurant", "coffee", "cafe", "pizza", "grocer", "supermarket", "bakery"],
    "Transport": ["uber", "lyft", "fuel", "gas station", "transit", "parking"],
    "Shopping": ["amazon", "walmart", "target", "mall", "store"],
    "Bills": ["electric", "water", "internet", "phone", "insurance", "rent"],
    "Entertainment": ["netflix", "spotify", "cinema", "steam", "concert"],
}

DEFAULT_CATEGORY = "Other"