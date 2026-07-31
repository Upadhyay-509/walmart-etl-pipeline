from __future__ import annotations

import pandas as pd

from src.config import LOGGER, PROCESSED_DATA_FILE


def preprocess_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Perform preprocessing steps including sorting, encoding, and outlier treatment."""
    processed = df.copy()
    processed = processed.sort_values(["store", "date"]).reset_index(drop=True)

    processed["holiday_flag"] = processed["holiday_flag"].fillna(0).astype(int)
    processed["holiday_flag_encoded"] = processed["holiday_flag"].map({0: "No", 1: "Yes"})

    for col in ["weekly_sales", "temperature", "fuel_price", "cpi", "unemployment"]:
        if col in processed.columns:
            processed[col] = pd.to_numeric(processed[col], errors="coerce")

    def cap_outliers(series: pd.Series) -> pd.Series:
        q1 = series.quantile(0.25)
        q3 = series.quantile(0.75)
        iqr = q3 - q1
        upper = q3 + 1.5 * iqr
        lower = q1 - 1.5 * iqr
        return series.clip(lower=lower, upper=upper)

    for col in ["weekly_sales", "temperature", "fuel_price"]:
        if col in processed.columns:
            processed[f"{col}_capped"] = cap_outliers(processed[col])

    processed["sales_norm"] = (processed["weekly_sales"] - processed["weekly_sales"].min()) / (
        processed["weekly_sales"].max() - processed["weekly_sales"].min()
    )
    processed["temperature_zscore"] = (processed["temperature"] - processed["temperature"].mean()) / processed["temperature"].std(ddof=0)

    processed.to_csv(PROCESSED_DATA_FILE, index=False)
    LOGGER.info("Processed dataset saved to %s", PROCESSED_DATA_FILE)
    return processed
