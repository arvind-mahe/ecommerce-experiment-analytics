# E-Commerce Product Analytics & Simulated Checkout Experimentation Platform

## Overview

This project analyzes e-commerce customer behavior and simulates a checkout A/B test to evaluate whether a redesigned checkout flow improves purchase conversion.

The project combines product analytics, SQL-based funnel analysis, statistical A/B testing, and interactive dashboarding.

## Business Objective

The business goal is to understand user drop-off across the purchase funnel and determine whether the Treatment checkout flow should be rolled out based on statistical evidence.

## Dataset Strategy

This project uses a hybrid dataset strategy:

1. Public e-commerce transaction data for realistic customer, order, product, timestamp, country, and revenue patterns.
2. Simulated checkout experiment assignment for Control and Treatment variants.
3. Simulated funnel events to model product behavior from page view to purchase completion.

## Tech Stack

- Python
- Pandas
- NumPy
- DuckDB
- SQL
- Parquet
- Statsmodels
- SciPy
- Plotly
- Streamlit

## Project Architecture

```text
Public E-Commerce Dataset
        ↓
Raw CSV Layer
        ↓
Curated Parquet Layer
        ↓
DuckDB SQL Analytics Views
        ↓
Funnel Analysis
        ↓
A/B Testing
        ↓
Segment Analysis
        ↓
Plotly / Streamlit Dashboard
        ↓
Business Recommendation
Planned Folder Structure
ecommerce-experiment-analytics/
│
├── data/
│   ├── raw/
│   └── curated/
│
├── sql/
│
├── src/
│
├── outputs/
│   └── charts/
│
├── docs/
│   ├── experiment_design.md
│   ├── data_dictionary.md
│   └── methodology.md
│
├── notebooks/
│
├── README.md
├── requirements.txt
└── .gitignore
Planned Outputs
Funnel conversion summary
A/B test result table
Segment-level conversion analysis
Interactive Streamlit dashboard
Business recommendation report
Key Metrics to Build
Overall purchase conversion rate
Step-level funnel conversion rate
Funnel drop-off rate
Treatment vs Control lift
Two-proportion Z-test p-value
Revenue per session
Average order value
Conversion rate by segment
Status

Day 0 completed: project setup, environment setup, documentation foundation, and Git initialization.

## Status

- Day 0 completed: project setup, environment setup, documentation foundation, and Git initialization.
- Day 1 completed: selected Olist public e-commerce dataset, downloaded raw CSV files, and created raw dataset profiling workflow.

## Status

- Day 0 completed: project setup, environment setup, documentation foundation, and Git initialization.
- Day 1 completed: selected Olist public e-commerce dataset, downloaded raw CSV files, and created raw dataset profiling workflow.
- Day 2 completed: built curated Parquet layer with schema cleaning, timestamp conversion, validation checks, and build summary reporting.

## Status

- Day 0 completed: project setup, environment setup, documentation foundation, and Git initialization.
- Day 1 completed: selected Olist public e-commerce dataset, downloaded raw CSV files, and created raw dataset profiling workflow.
- Day 2 completed: built curated Parquet layer with schema cleaning, timestamp conversion, validation checks, and build summary reporting.
- Day 3 completed: built order-level analytics base table by joining Olist orders, customers, items, payments, reviews, products, and category translations.

## Status

- Day 0 completed: project setup, environment setup, documentation foundation, and Git initialization.
- Day 1 completed: selected Olist public e-commerce dataset, downloaded raw CSV files, and created raw dataset profiling workflow.
- Day 2 completed: built curated Parquet layer with schema cleaning, timestamp conversion, validation checks, and build summary reporting.
- Day 3 completed: built order-level analytics base table by joining Olist orders, customers, items, payments, reviews, products, and category translations.
- Day 4 completed: simulated product sessions, A/B test assignment, user demographics, and five-stage checkout funnel events.

## Status

- Day 0 completed: project setup, environment setup, documentation foundation, and Git initialization.
- Day 1 completed: selected Olist public e-commerce dataset, downloaded raw CSV files, and created raw dataset profiling workflow.
- Day 2 completed: built curated Parquet layer with schema cleaning, timestamp conversion, validation checks, and build summary reporting.
- Day 3 completed: built order-level analytics base table by joining Olist orders, customers, items, payments, reviews, products, and category translations.
- Day 4 completed: simulated product sessions, A/B test assignment, user demographics, and five-stage checkout funnel events.
- Day 5 completed: built DuckDB SQL funnel analysis layer with conversion, drop-off, revenue, and step-level metrics.

## Status

- Day 0 completed: project setup, environment setup, documentation foundation, and Git initialization.
- Day 1 completed: selected Olist public e-commerce dataset, downloaded raw CSV files, and created raw dataset profiling workflow.
- Day 2 completed: built curated Parquet layer with schema cleaning, timestamp conversion, validation checks, and build summary reporting.
- Day 3 completed: built order-level analytics base table by joining Olist orders, customers, items, payments, reviews, products, and category translations.
- Day 4 completed: simulated product sessions, A/B test assignment, user demographics, and five-stage checkout funnel events.
- Day 5 completed: built DuckDB SQL funnel analysis layer with conversion, drop-off, revenue, and step-level metrics.
- Day 6 completed: added A/B testing statistical layer with two-proportion Z-test, lift calculation, confidence interval, and rollout decision.

## Status

- Day 0 completed: project setup, environment setup, documentation foundation, and Git initialization.
- Day 1 completed: selected Olist public e-commerce dataset, downloaded raw CSV files, and created raw dataset profiling workflow.
- Day 2 completed: built curated Parquet layer with schema cleaning, timestamp conversion, validation checks, and build summary reporting.
- Day 3 completed: built order-level analytics base table by joining Olist orders, customers, items, payments, reviews, products, and category translations.
- Day 4 completed: simulated product sessions, A/B test assignment, user demographics, and five-stage checkout funnel events.
- Day 5 completed: built DuckDB SQL funnel analysis layer with conversion, drop-off, revenue, and step-level metrics.
- Day 6 completed: added A/B testing statistical layer with two-proportion Z-test, lift calculation, confidence interval, and rollout decision.
- Day 7 completed: added DuckDB segment analysis layer to compare Treatment impact by device, channel, customer type, state, and product category.

## Status

- Day 0 completed: project setup, environment setup, documentation foundation, and Git initialization.
- Day 1 completed: selected Olist public e-commerce dataset, downloaded raw CSV files, and created raw dataset profiling workflow.
- Day 2 completed: built curated Parquet layer with schema cleaning, timestamp conversion, validation checks, and build summary reporting.
- Day 3 completed: built order-level analytics base table by joining Olist orders, customers, items, payments, reviews, products, and category translations.
- Day 4 completed: simulated product sessions, A/B test assignment, user demographics, and five-stage checkout funnel events.
- Day 5 completed: built DuckDB SQL funnel analysis layer with conversion, drop-off, revenue, and step-level metrics.
- Day 6 completed: added A/B testing statistical layer with two-proportion Z-test, lift calculation, confidence interval, and rollout decision.
- Day 7 completed: added DuckDB segment analysis layer to compare Treatment impact by device, channel, customer type, state, and product category.
- Day 8 completed: built Streamlit and Plotly dashboard for executive KPIs, funnel analysis, A/B test results, segment lift, and business recommendation.
