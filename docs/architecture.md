# Project Architecture

## Project Name

E-Commerce Product Analytics & Simulated Checkout Experimentation Platform

## Architecture Overview

This project uses a layered analytics architecture:

```text
Public Olist E-Commerce Dataset
        ↓
Raw CSV Layer
        ↓
Curated Parquet Layer
        ↓
Order-Level Analytics Base Table
        ↓
Simulated Product Sessions + Funnel Events
        ↓
DuckDB SQL Analytics Layer
        ↓
A/B Testing Statistical Layer
        ↓
Segment Analysis Layer
        ↓
Streamlit + Plotly Dashboard
        ↓
Business Recommendation
Layer 1 — Raw Data

Raw Olist CSV files are stored in:

data/raw/olist/

The raw layer contains:

customers
orders
order items
payments
reviews
products
sellers
geolocation
product category translation
Layer 2 — Curated Parquet

The script below converts raw CSV files to Parquet:

src/build_curated_layer.py

Output location:

data/curated/olist/

This layer performs:

file validation
column standardization
timestamp conversion
Parquet export
build summary reporting
Layer 3 — Orders Base Table

The script below builds the order-level analytics table:

src/build_orders_base.py

Output:

data/curated/analytics/orders_base.parquet

The table grain is:

one row per order_id

It combines:

order lifecycle data
customer geography
item revenue
freight value
payment method
product category
review score
delivery performance
Layer 4 — Simulated Product Sessions

The script below creates product analytics data:

src/simulate_funnel_events.py

Outputs:

data/curated/analytics/user_sessions.parquet
data/curated/analytics/funnel_events.parquet
data/curated/analytics/user_demographics.parquet

This layer simulates:

user sessions
Control/Treatment assignment
device type
acquisition channel
product funnel events
purchase and non-purchase sessions
Layer 5 — DuckDB SQL Analytics

DuckDB reads Parquet files directly.

SQL files:

sql/01_create_views.sql
sql/02_funnel_analysis.sql
sql/03_funnel_step_metrics.sql
sql/04_segment_analysis.sql

Python runners:

src/run_funnel_analysis.py
src/run_segment_analysis.py

Outputs:

outputs/funnel_summary.csv
outputs/funnel_step_metrics.csv
outputs/segment_analysis.csv
outputs/segment_type_summary.csv
Layer 6 — A/B Testing

The script below performs statistical testing:

src/run_ab_test.py

It calculates:

Control conversion rate
Treatment conversion rate
absolute lift
relative lift
z-statistic
p-value
confidence interval
revenue per session lift
rollout decision

Outputs:

outputs/ab_test_results.csv
outputs/ab_test_counts.csv
outputs/ab_test_summary.txt
Layer 7 — Dashboard

The dashboard is built with Streamlit and Plotly:

src/dashboard.py

Run with:

streamlit run src/dashboard.py

Dashboard sections:

executive summary
A/B test KPIs
funnel visualization
drop-off analysis
segment analysis
business recommendation
Design Strength

This project demonstrates both:

analytics engineering + product analytics

It combines data pipeline design, SQL modeling, experiment analysis, statistical testing, and dashboard storytelling.
