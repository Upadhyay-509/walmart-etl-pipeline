from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.config import LOGGER, RAW_DATA_FILE


def load_raw_data(file_path: str | Path | None = None) -> pd.DataFrame:
    """Load the raw Walmart sales CSV file into a pandas DataFrame."""
    path = Path(file_path) if file_path else RAW_DATA_FILE
    if not path.exists():
        raise FileNotFoundError(f"Raw dataset not found at {path}")

    df = pd.read_csv(path)
    LOGGER.info("Loaded %s rows from %s", len(df), path)
    return df


def save_dataframe(df: pd.DataFrame, output_path: str | Path) -> None:
    """Save a DataFrame to CSV for downstream use."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
    LOGGER.info("Saved dataframe to %s", path)
