from __future__ import annotations

from pathlib import Path
from typing import List, Tuple

import pandas as pd

from src.config import EXPORTS_DIR, LOGGER


def validate_dataframe(df: pd.DataFrame) -> Tuple[pd.DataFrame, List[str]]:
    """Validate business rules and return a log report with issues."""
    issues: List[str] = []

    if (df["weekly_sales"] <= 0).any():
        issues.append("Negative or zero sales detected")

    if (df["temperature"] < -50).any() or (df["temperature"] > 120).any():
        issues.append("Temperature outside realistic range")

    if (df["fuel_price"] <= 0).any():
        issues.append("Fuel price must be positive")

    if (df["cpi"] <= 0).any():
        issues.append("CPI must be positive")

    if (df["unemployment"] < 0).any():
        issues.append("Unemployment cannot be negative")

    if df["date"].isna().any():
        issues.append("Invalid date values detected")

    duplicate_keys = df.duplicated(subset=["store", "date"], keep=False)
    if duplicate_keys.any():
        issues.append("Duplicate store-date combinations detected")

    validation_log = pd.DataFrame({"issue": issues})
    output_path = EXPORTS_DIR / "validation_report.csv"
    validation_log.to_csv(output_path, index=False)

    LOGGER.info("Validation report written to %s", output_path)
    return validation_log, issues
