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

This is a small demo project using a 4-row sample sales.csv (columns: id, Product, Price). The pipeline reads the CSV with Pandas, removes duplicate rows and rows with missing prices, and loads the 2 clean records into a SQLite database (sales.db).

## Example SQL queries

'''sql
-- Count clean records
SELECT COUNT(*) FROM sales;

-- Total price per product
SELECT Product, SUM(Price) AS total_price FROM sales GROUP BY Product;
'''
