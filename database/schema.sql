PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS walmart_sales (
    store INTEGER NOT NULL,
    date TEXT NOT NULL,
    weekly_sales REAL NOT NULL,
    holiday_flag INTEGER NOT NULL,
    temperature REAL,
    fuel_price REAL,
    cpi REAL,
    unemployment REAL,
    PRIMARY KEY (store, date)
);

CREATE INDEX IF NOT EXISTS idx_walmart_sales_store_date ON walmart_sales(store, date);
CREATE INDEX IF NOT EXISTS idx_walmart_sales_date ON walmart_sales(date);
CREATE INDEX IF NOT EXISTS idx_walmart_sales_holiday ON walmart_sales(holiday_flag);
