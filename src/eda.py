from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import plotly.express as px

from src.config import IMAGES_DIR, LOGGER


def create_visualizations(df: pd.DataFrame) -> None:
    """Create analytical charts for the EDA notebook and report."""
    IMAGES_DIR.mkdir(parents=True, exist_ok=True)

    monthly_sales = df.groupby(["year", "month"])["weekly_sales"].sum().reset_index()
    monthly_sales["date_label"] = monthly_sales["year"].astype(str) + "-" + monthly_sales["month"].astype(str)
    plt.figure(figsize=(10, 5))
    plt.plot(monthly_sales["date_label"], monthly_sales["weekly_sales"], marker="o")
    plt.xticks(rotation=45)
    plt.title("Monthly Sales Trend")
    plt.ylabel("Sales")
    plt.tight_layout()
    plt.savefig(IMAGES_DIR / "monthly_sales_trend.png")
    plt.close()

    store_summary = df.groupby("store")["weekly_sales"].sum().reset_index().sort_values("weekly_sales", ascending=False)
    store_summary.head(10).plot(kind="bar", x="store", y="weekly_sales", figsize=(10, 5))
    plt.title("Top 10 Stores by Sales")
    plt.ylabel("Sales")
    plt.tight_layout()
    plt.savefig(IMAGES_DIR / "top_10_stores.png")
    plt.close()

    holiday_sales = df.groupby("holiday_flag")["weekly_sales"].mean().reset_index()
    fig = px.bar(holiday_sales, x="holiday_flag", y="weekly_sales", color="holiday_flag", title="Holiday vs Non-Holiday Sales")
    fig.write_image(IMAGES_DIR / "holiday_sales.png")

    correlation = df[["weekly_sales", "temperature", "fuel_price", "cpi", "unemployment"]].corr()
    fig = px.imshow(correlation, title="Correlation Heatmap")
    fig.write_image(IMAGES_DIR / "correlation_heatmap.png")

    LOGGER.info("EDA images saved to %s", IMAGES_DIR)
