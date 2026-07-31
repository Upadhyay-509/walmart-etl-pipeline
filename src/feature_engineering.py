from __future__ import annotations

import pandas as pd

from src.config import FEATURED_DATA_FILE, LOGGER


def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    """Create analytical features for the retail dataset."""
    featured = df.copy()
    featured = featured.sort_values(["store", "date"]).reset_index(drop=True)

    featured["year"] = featured["date"].dt.year
    featured["month"] = featured["date"].dt.month
    featured["quarter"] = featured["date"].dt.quarter
    featured["week_number"] = featured["date"].dt.isocalendar().week.astype(int)
    featured["day"] = featured["date"].dt.day
    featured["weekday"] = featured["date"].dt.day_name()
    featured["weekend_flag"] = featured["date"].dt.dayofweek.isin([5, 6]).astype(int)

    featured["season"] = pd.cut(
        featured["month"],
        bins=[0, 2, 5, 8, 11, 12],
        labels=["Winter1", "Spring", "Summer", "Fall", "Winter2"],
        include_lowest=True,
    )
    featured["holiday_category"] = featured["holiday_flag"].map({0: "Normal", 1: "Holiday"})

    featured["rolling_avg_sales_4"] = featured.groupby("store")["weekly_sales"].transform(lambda s: s.rolling(4, min_periods=1).mean())
    featured["rolling_median_sales_4"] = featured.groupby("store")["weekly_sales"].transform(lambda s: s.rolling(4, min_periods=1).median())
    featured["sales_growth"] = featured.groupby("store")["weekly_sales"].pct_change()
    featured["year_over_year_growth"] = featured.groupby(["store", "month"])["weekly_sales"].transform(lambda s: s.pct_change())
    featured["store_avg_sales"] = featured.groupby("store")["weekly_sales"].transform("mean")
    featured["store_max_sales"] = featured.groupby("store")["weekly_sales"].transform("max")
    featured["store_min_sales"] = featured.groupby("store")["weekly_sales"].transform("min")
    featured["sales_difference"] = featured["weekly_sales"] - featured["store_avg_sales"]
    featured["cumulative_sales"] = featured.groupby("store")["weekly_sales"].cumsum()
    featured["store_revenue_share"] = featured.groupby(["store", "year"])["weekly_sales"].transform(lambda s: s / s.sum())

    featured.to_csv(FEATURED_DATA_FILE, index=False)
    LOGGER.info("Feature-engineered dataset saved to %s", FEATURED_DATA_FILE)
    return featured
