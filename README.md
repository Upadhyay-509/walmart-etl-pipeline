# Walmart Retail Data Engineering & Analytics Pipeline

## Project Overview
This repository presents an end-to-end data engineering and analytics workflow for the Walmart sales dataset. The project demonstrates SQL database design, Python-based data cleaning, validation, preprocessing, feature engineering, exploratory data analysis, and business insight generation.

## Objectives
- Build a production-like data pipeline from raw CSV to analytical dataset.
- Demonstrate advanced SQL for reporting and analytics.
- Implement reusable Python modules for cleaning and preprocessing.
- Provide an interview-ready portfolio project.

## Architecture
1. Raw CSV ingestion
2. Data cleaning and validation
3. Preprocessing and feature engineering
4. SQLite database creation and SQL analysis
5. EDA and export of analytical outputs

## Dataset Description
The dataset contains weekly retail sales records with fields such as store, date, weekly_sales, holiday_flag, temperature, fuel_price, cpi, and unemployment.

## Database Schema
The SQLite database includes a fact table named `walmart_sales` with primary key constraints, indexes, and analytical support columns.

## Workflow
- Load raw data
- Clean invalid or inconsistent values
- Validate business rules
- Engineer features such as year, month, quarter, and rolling averages
- Store results in SQLite and export CSV outputs

## SQL Skills Demonstrated
- SELECT, WHERE, ORDER BY, GROUP BY, HAVING
- CASE WHEN, aggregate functions, joins, CTEs, subqueries
- Window functions, ranking, moving averages, rolling metrics

## Python Skills Demonstrated
- Pandas and NumPy preprocessing
- Reusable functions and modular scripts
- Logging, type hints, and structured data pipelines
- Exploratory visualizations with Matplotlib and Plotly

## Folder Structure
- data/: raw, cleaned, processed, and export files
- database/: SQL scripts and SQLite database
- notebooks/: Jupyter notebooks for each stage
- src/: reusable pipeline modules
- reports/ and images/: outputs and charts

## Business Questions Answered
- Which stores perform best and worst?
- What is the effect of holidays on sales?
- How do sales vary by season and temperature?
- What are the key trends over time?

## Future Scope
- Add automated scheduling and orchestration
- Add dashboards in Streamlit or Power BI
- Extend with more advanced SQL analytics and forecasting
