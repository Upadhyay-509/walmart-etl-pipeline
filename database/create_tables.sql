DROP TABLE IF EXISTS walmart_sales;

CREATE TABLE walmart_sales (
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

CREATE INDEX idx_walmart_sales_store_date ON walmart_sales(store, date);
CREATE INDEX idx_walmart_sales_date ON walmart_sales(date);
