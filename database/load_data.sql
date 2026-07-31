DELETE FROM walmart_sales;

.mode csv
.import --skip 1 data/cleaned/walmart_sales_cleaned.csv walmart_sales
