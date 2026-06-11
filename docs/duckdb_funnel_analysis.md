# DuckDB Funnel Analysis Layer

## Purpose

This layer uses DuckDB SQL to analyze product funnel performance across Control and Treatment experiment variants.

The goal is to calculate conversion rates, drop-off rates, revenue metrics, and funnel progression using analytics-ready Parquet tables.

## Input Tables

The SQL layer reads the following Parquet files:

| View | Source |
|---|---|
| user_sessions | data/curated/analytics/user_sessions.parquet |
| funnel_events | data/curated/analytics/funnel_events.parquet |
| user_demographics | data/curated/analytics/user_demographics.parquet |
| orders_base | data/curated/analytics/orders_base.parquet |

## SQL Files

| File | Purpose |
|---|---|
| sql/01_create_views.sql | Creates DuckDB views over Parquet files |
| sql/02_funnel_analysis.sql | Calculates variant-level funnel conversion metrics |
| sql/03_funnel_step_metrics.sql | Calculates step-level funnel metrics for visualization |

## Funnel Stages

The funnel contains five stages:

```text
page_view
→ product_view
→ add_to_cart
→ checkout_initiated
→ purchase_complete
Key Metrics

The funnel analysis calculates:

Total sessions
Page view sessions
Product view sessions
Add-to-cart sessions
Checkout initiated sessions
Purchase complete sessions
Step-level conversion rates
Step-level drop-off rates
Overall purchase conversion rate
Total revenue
Revenue per session
Average order value
Why DuckDB?

DuckDB is used because it can query Parquet files directly using SQL without requiring a separate database server.

This makes the project lightweight while still demonstrating a modern analytical workflow.

Output Files

The analysis writes:

outputs/funnel_summary.csv
outputs/funnel_step_metrics.csv
Business Use

The output tables help answer:

Which experiment variant converts better?
Where do users drop off in the checkout journey?
Which variant generates higher revenue per session?
Which funnel step needs product improvement?
