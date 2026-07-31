from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import List

import pandas as pd

from src.config import DB_PATH, LOGGER


def connect_db(db_path: str | Path | None = None) -> sqlite3.Connection:
    """Create a connection to the SQLite database."""
    path = Path(db_path) if db_path else DB_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    LOGGER.info("Connected to %s", path)
    return conn


def execute_sql_file(conn: sqlite3.Connection, sql_file: str | Path) -> None:
    """Execute all SQL statements from a .sql file."""
    path = Path(sql_file)
    with path.open("r", encoding="utf-8") as handle:
        sql_script = handle.read()
    conn.executescript(sql_script)
    conn.commit()


def read_query(conn: sqlite3.Connection, query: str) -> pd.DataFrame:
    """Run a SQL query and return a pandas DataFrame."""
    return pd.read_sql_query(query, conn)


def export_query_results(conn: sqlite3.Connection, query: str, output_path: str | Path) -> None:
    """Export SQL results to CSV."""
    df = read_query(conn, query)
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)


def load_dataframe_to_sqlite(df: pd.DataFrame, conn: sqlite3.Connection, table_name: str = "walmart_sales") -> None:
    """Load a DataFrame into SQLite using pandas."""
    df.to_sql(table_name, conn, if_exists="replace", index=False)
    conn.commit()
    LOGGER.info("Loaded %s rows into SQLite table %s", len(df), table_name)
