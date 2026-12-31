# Retail Sales ETL Pipeline and Data Warehouse

## Project Overview

An end-to-end ETL pipeline developed using Python,
Pandas and MySQL to process retail sales data and
generate meaningful business insights.

## Project Architecture

Extract → Transform → Load → Analyse

## Technologies Used

- Python
- Pandas
- NumPy
- MySQL
- SQLAlchemy
- PyMySQL
- Matplotlib

## Project Workflow

### 1. Extract

Read raw retail sales data from CSV files using Pandas.

### 2. Transform

- Remove duplicate records.
- Handle missing values.
- Convert date and numeric columns.
- Calculate total sales, cost and profit.

### 3. Load

Load the processed dataset into a MySQL database
using SQLAlchemy.

### 4. Analyse

Execute SQL queries to analyse:

- Total revenue and profit.
- Best-selling products.
- Regional sales.
- Monthly revenue.
- Top customers.

## Project Structure

- data: Raw input dataset.
- src: Python ETL scripts.
- output: Processed datasets and visualizations.
- sql: Analytical SQL queries.

## How to Run

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

   pip install -r requirements.txt

4. Create a MySQL database named retail_warehouse.
5. Configure your MYSQL_PASSWORD environment variable.
6. Run the pipeline:

   python src/main.py

## Learning Outcomes

- Understanding ETL architecture.
- Data cleaning and transformation.
- SQL database integration.
- Analytical querying.
- Python-based data pipeline development.
