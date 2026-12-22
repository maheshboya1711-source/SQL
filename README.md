# Sales Data Pipeline

A small data engineering project built with Python.

## What it does
- Reads sales data from a CSV file
- Cleans it by removing duplicates and missing values
- Loads the clean data into a SQLite database

## Tools
Python, Pandas, SQLite, Git, GitHub

## How to run
python pipeline.py

## About this project

This project uses a sample sales.csv with 1,025 rows (columns: id, Date, Product, Region, Quantity, Price). The file includes 25 duplicate rows and 20 rows with missing prices on purpose. The pipeline cleans these with Pandas and loads the 980 clean rows into a SQLite database (sales.db). Run generate_data.py first to recreate the sample data.

## Example SQL queries

```sql
-- Count clean records
SELECT COUNT(*) FROM sales;

-- Total price per product
SELECT Product, SUM(Price) AS total_price FROM sales GROUP BY Product;
```
