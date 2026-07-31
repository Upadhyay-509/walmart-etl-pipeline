from __future__ import annotations

import logging
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
CLEANED_DATA_DIR = DATA_DIR / "cleaned"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
EXPORTS_DIR = DATA_DIR / "exports"
DATABASE_DIR = PROJECT_ROOT / "database"
REPORTS_DIR = PROJECT_ROOT / "reports"
IMAGES_DIR = PROJECT_ROOT / "images"
NOTEBOOKS_DIR = PROJECT_ROOT / "notebooks"
DB_PATH = DATABASE_DIR / "walmart.db"

RAW_DATA_FILE = RAW_DATA_DIR / "walmart_sales.csv"
CLEANED_DATA_FILE = CLEANED_DATA_DIR / "walmart_sales_cleaned.csv"
PROCESSED_DATA_FILE = PROCESSED_DATA_DIR / "walmart_sales_processed.csv"
FEATURED_DATA_FILE = PROCESSED_DATA_DIR / "walmart_sales_featured.csv"
VALIDATION_REPORT_FILE = EXPORTS_DIR / "validation_report.csv"
QUALITY_REPORT_FILE = EXPORTS_DIR / "data_quality_report.csv"
SQL_OUTPUT_FILE = EXPORTS_DIR / "sql_query_outputs.csv"


def setup_logger(name: str = "walmart_pipeline") -> logging.Logger:
    """Configure a module-level logger for the pipeline."""
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)
    formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
    handler = logging.StreamHandler()
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    return logger


LOGGER = setup_logger()
