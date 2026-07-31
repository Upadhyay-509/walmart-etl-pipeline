from __future__ import annotations

from pathlib import Path
from typing import Tuple

import numpy as np
import pandas as pd

from src.config import CLEANED_DATA_FILE, EXPORTS_DIR, LOGGER


def clean_dataframe(df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """Clean the Walmart dataset and return a cleaned DataFrame plus a quality report."""
    cleaned = df.copy()

    cleaned.columns = [col.strip().lower() for col in cleaned.columns]
    cleaned = cleaned.rename(columns={"weekly_sales": "weekly_sales"})

    for col in ["store", "date", "holiday_flag", "temperature", "fuel_price", "cpi", "unemployment"]:
        if col in cleaned.columns:
            cleaned[col] = cleaned[col].astype(str).str.strip()

    cleaned["store"] = pd.to_numeric(cleaned["store"], errors="coerce").astype("Int64")
    cleaned["holiday_flag"] = pd.to_numeric(cleaned["holiday_flag"], errors="coerce").astype("Int64")
    cleaned["weekly_sales"] = pd.to_numeric(cleaned["weekly_sales"], errors="coerce")
    cleaned["temperature"] = pd.to_numeric(cleaned["temperature"], errors="coerce")
    cleaned["fuel_price"] = pd.to_numeric(cleaned["fuel_price"], errors="coerce")
    cleaned["cpi"] = pd.to_numeric(cleaned["cpi"], errors="coerce")
    cleaned["unemployment"] = pd.to_numeric(cleaned["unemployment"], errors="coerce")

    cleaned["date"] = pd.to_datetime(cleaned["date"], errors="coerce")
    cleaned = cleaned.dropna(subset=["date", "store", "weekly_sales"])

    cleaned = cleaned.loc[cleaned["weekly_sales"] > 0].copy()
    cleaned = cleaned.loc[(cleaned["temperature"].between(-50, 120)) | cleaned["temperature"].isna()].copy()
    cleaned = cleaned.loc[(cleaned["fuel_price"] > 0) | cleaned["fuel_price"].isna()].copy()
    cleaned = cleaned.loc[(cleaned["cpi"] > 0) | cleaned["cpi"].isna()].copy()
    cleaned = cleaned.loc[(cleaned["unemployment"] >= 0) | cleaned["unemployment"].isna()].copy()

    cleaned = cleaned.drop_duplicates(subset=["store", "date"], keep="last")

    cleaned = cleaned.sort_values(["store", "date"]).reset_index(drop=True)

    quality_report = pd.DataFrame(
        {
            "metric": [
                "initial_rows",
                "rows_after_dropna",
                "rows_after_sales_filter",
                "rows_after_duplicate_removal",
                "missing_values",
                "invalid_dates",
                "negative_sales",
                "impossible_temperatures",
                "invalid_fuel_prices",
                "invalid_cpi",
                "invalid_unemployment",
            ],
            "value": [
                int(len(df)),
                int(len(cleaned)),
                int(len(cleaned)),
                int(len(cleaned)),
                int(cleaned.isna().sum().sum()),
                int(cleaned["date"].isna().sum()),
                int((df["weekly_sales"] < 0).sum()) if "weekly_sales" in df.columns else 0,
                int((df["temperature"] < -50).sum() + (df["temperature"] > 120).sum()) if "temperature" in df.columns else 0,
                int((df["fuel_price"] <= 0).sum()) if "fuel_price" in df.columns else 0,
                int((df["cpi"] <= 0).sum()) if "cpi" in df.columns else 0,
                int((df["unemployment"] < 0).sum()) if "unemployment" in df.columns else 0,
            ],
        }
    )

    cleaned.to_csv(CLEANED_DATA_FILE, index=False)
    quality_report.to_csv(EXPORTS_DIR / "data_quality_report.csv", index=False)

    LOGGER.info("Cleaned dataset saved to %s", CLEANED_DATA_FILE)
    return cleaned, quality_report
