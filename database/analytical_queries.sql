-- 1. Basic sales overview
SELECT store, COUNT(*) AS rows, ROUND(SUM(weekly_sales), 2) AS total_sales
FROM walmart_sales
GROUP BY store
ORDER BY total_sales DESC;

-- 2. Holiday impact
SELECT holiday_flag, ROUND(AVG(weekly_sales), 2) AS avg_sales
FROM walmart_sales
GROUP BY holiday_flag;

-- 3. Top performing stores
SELECT store, ROUND(SUM(weekly_sales), 2) AS total_sales
FROM walmart_sales
GROUP BY store
ORDER BY total_sales DESC
LIMIT 10;

-- 4. Worst performing stores
SELECT store, ROUND(SUM(weekly_sales), 2) AS total_sales
FROM walmart_sales
GROUP BY store
ORDER BY total_sales ASC
LIMIT 10;

-- 5. Monthly sales
SELECT substr(date, 1, 7) AS month, ROUND(SUM(weekly_sales), 2) AS total_sales
FROM walmart_sales
GROUP BY month
ORDER BY month;

-- 6. Quarterly sales
SELECT (CAST(substr(date, 6, 2) AS INTEGER) - 1) / 3 + 1 AS quarter, ROUND(SUM(weekly_sales), 2) AS total_sales
FROM walmart_sales
GROUP BY quarter
ORDER BY quarter;

-- 7. Yearly sales
SELECT substr(date, 1, 4) AS year, ROUND(SUM(weekly_sales), 2) AS total_sales
FROM walmart_sales
GROUP BY year
ORDER BY year;

-- 8. Temperature bracket analysis
SELECT CASE
    WHEN temperature < 50 THEN 'Cold'
    WHEN temperature < 70 THEN 'Mild'
    ELSE 'Warm'
END AS temperature_band,
ROUND(AVG(weekly_sales), 2) AS avg_sales
FROM walmart_sales
GROUP BY temperature_band;

-- 9. Window function - ranking stores by sales
SELECT store, SUM(weekly_sales) AS total_sales,
       RANK() OVER (ORDER BY SUM(weekly_sales) DESC) AS sales_rank
FROM walmart_sales
GROUP BY store;

-- 10. Running total by store
SELECT store, date, weekly_sales,
       SUM(weekly_sales) OVER (PARTITION BY store ORDER BY date) AS running_total
FROM walmart_sales
ORDER BY store, date;

-- 11. Moving average by store
SELECT store, date, weekly_sales,
       AVG(weekly_sales) OVER (PARTITION BY store ORDER BY date ROWS BETWEEN 3 PRECEDING AND CURRENT ROW) AS moving_avg
FROM walmart_sales
ORDER BY store, date;
