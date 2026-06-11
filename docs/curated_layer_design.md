# Curated Layer Design

## Purpose

The curated layer converts raw Olist CSV files into analytics-ready Parquet files.

This layer improves the project by separating raw source data from cleaned analytical data.

## Source

Raw CSV files are stored in:

```text
data/raw/olist/
Output

Curated Parquet files are stored in:

data/curated/olist/
Transformations Applied

The curated build script applies the following transformations:

Reads each raw CSV file.
Standardizes column names.
Converts known timestamp columns to datetime format.
Performs basic validation checks.
Writes each cleaned table as a Parquet file.
Creates a build summary report.
Validation Checks

The script validates that:

All expected raw files exist.
No input table is empty.
No table has duplicated column names.
Why Parquet?

Parquet is used because it is efficient for analytical workloads and works well with DuckDB.

Using Parquet also demonstrates a modern analytics engineering workflow:

Raw CSV → Curated Parquet → DuckDB SQL Views → Analytics Outputs
Curated Tables

The curated layer contains:

Table	Description
olist_customers_dataset	Customer and customer location metadata
olist_geolocation_dataset	Brazilian zip code geolocation data
olist_order_items_dataset	Order-item level product and seller data
olist_order_payments_dataset	Payment method and installment data
olist_order_reviews_dataset	Customer review scores and timestamps
olist_orders_dataset	Order lifecycle timestamps and status
olist_products_dataset	Product metadata
olist_sellers_dataset	Seller location metadata
product_category_name_translation	Product category Portuguese-to-English translation
Build Summary

The script saves a build summary to:

outputs/profiles/curated_build_summary.csv

This file records row counts, column counts, missing values, duplicate rows, and output paths for each curated table.
