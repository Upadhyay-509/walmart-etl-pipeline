from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.cleaner import clean_dataframe
from src.config import LOGGER, RAW_DATA_FILE
from src.eda import create_visualizations
from src.feature_engineering import engineer_features
from src.loader import load_raw_data, save_dataframe
from src.preprocessing import preprocess_dataframe
from src.sql_utils import connect_db, execute_sql_file, load_dataframe_to_sqlite
from src.validator import validate_dataframe


def run_pipeline() -> None:
    """Run the full Walmart data pipeline end to end."""
    LOGGER.info("Starting Walmart analytics pipeline")
    raw_df = load_raw_data(RAW_DATA_FILE)
    save_dataframe(raw_df, Path("data/raw/walmart_sales_raw_copy.csv"))

    cleaned_df, quality_report = clean_dataframe(raw_df)
    validation_log, issues = validate_dataframe(cleaned_df)
    processed_df = preprocess_dataframe(cleaned_df)
    featured_df = engineer_features(processed_df)
    create_visualizations(featured_df)

    conn = connect_db()
    execute_sql_file(conn, Path("database/schema.sql"))
    execute_sql_file(conn, Path("database/create_tables.sql"))
    load_dataframe_to_sqlite(cleaned_df, conn)

    LOGGER.info("Pipeline completed. Validation issues: %s", issues)


if __name__ == "__main__":
    run_pipeline()
