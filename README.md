# E-Commerce Product Analytics & Simulated Checkout Experimentation Platform

## Overview

This project is an end-to-end product analytics and experimentation platform built to evaluate whether a redesigned e-commerce checkout flow improves purchase conversion.

The project combines real public e-commerce transaction data with a simulated checkout experimentation layer. It demonstrates how a data analyst, product analyst, or analytics engineer can move from raw data to business recommendation using SQL, A/B testing, statistical inference, segmentation, and dashboarding.

The project includes:

* Real public Olist e-commerce transaction data
* Raw CSV to curated Parquet pipeline
* Order-level analytics base table
* Simulated user sessions and checkout funnel events
* Control vs Treatment A/B test assignment
* DuckDB SQL funnel analysis
* Two-proportion Z-test using Statsmodels
* Segment-level product analytics
* Streamlit and Plotly dashboard
* Final business recommendation

---

## Business Problem

An e-commerce company wants to test whether a redesigned checkout flow improves user purchase conversion compared to the existing checkout experience.

The analysis answers the following business questions:

1. How do users move through the checkout funnel?
2. Where do users drop off before purchase?
3. Does the Treatment checkout flow improve conversion compared to Control?
4. Is the observed lift statistically significant?
5. Which customer segments benefit most from the Treatment?
6. Should the company roll out the new checkout flow?

---

## Dataset

This project uses the **Brazilian E-Commerce Public Dataset by Olist** as the real transaction data foundation.

The original dataset includes:

* Customers
* Orders
* Order items
* Payments
* Reviews
* Products
* Sellers
* Geolocation
* Product category translations

The Olist dataset provides realistic e-commerce business data such as order timestamps, customer geography, payment values, product categories, delivery status, and review scores.

---

## Dataset Strategy

The original Olist dataset does not contain website clickstream events or real A/B test assignment. To support product experimentation analysis, this project uses a hybrid strategy.

| Layer                  | Type             | Purpose                                                          |
| ---------------------- | ---------------- | ---------------------------------------------------------------- |
| Olist transaction data | Real public data | Orders, customers, products, revenue, reviews, delivery behavior |
| User sessions          | Simulated        | Session-level product behavior                                   |
| Funnel events          | Simulated        | User progression through checkout funnel                         |
| A/B test assignment    | Simulated        | Control vs Treatment experiment analysis                         |

This approach keeps the project honest while still demonstrating practical product analytics and experimentation methodology.

---

## Tech Stack

* Python
* Pandas
* NumPy
* DuckDB
* SQL
* Parquet
* Statsmodels
* SciPy
* Plotly
* Streamlit
* Git / GitHub

---

## Project Architecture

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
```

Full architecture details are documented in:

```text
docs/architecture.md
```

---

## Folder Structure

```text
ecommerce-experiment-analytics/
│
├── data/
│   ├── raw/
│   │   └── olist/
│   └── curated/
│       ├── olist/
│       └── analytics/
│
├── docs/
│   ├── architecture.md
│   ├── ab_testing_methodology.md
│   ├── business_insights.md
│   ├── curated_layer_design.md
│   ├── dashboard_design.md
│   ├── data_dictionary.md
│   ├── dataset_selection.md
│   ├── duckdb_funnel_analysis.md
│   ├── experiment_design.md
│   ├── final_project_metrics.md
│   ├── funnel_simulation_design.md
│   ├── methodology.md
│   ├── orders_base_design.md
│   ├── resume_bullets.md
│   └── segment_analysis.md
│
├── outputs/
│   ├── ab_test_counts.csv
│   ├── ab_test_results.csv
│   ├── ab_test_summary.txt
│   ├── funnel_summary.csv
│   ├── funnel_step_metrics.csv
│   ├── segment_analysis.csv
│   ├── segment_type_summary.csv
│   └── profiles/
│
├── sql/
│   ├── 01_create_views.sql
│   ├── 02_funnel_analysis.sql
│   ├── 03_funnel_step_metrics.sql
│   └── 04_segment_analysis.sql
│
├── src/
│   ├── build_curated_layer.py
│   ├── build_orders_base.py
│   ├── dashboard.py
│   ├── generate_project_metrics.py
│   ├── profile_raw_data.py
│   ├── run_ab_test.py
│   ├── run_funnel_analysis.py
│   ├── run_segment_analysis.py
│   └── simulate_funnel_events.py
│
├── notebooks/
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Data Pipeline

### 1. Raw Data Layer

Raw Olist CSV files are stored in:

```text
data/raw/olist/
```

Expected files:

```text
olist_customers_dataset.csv
olist_geolocation_dataset.csv
olist_order_items_dataset.csv
olist_order_payments_dataset.csv
olist_order_reviews_dataset.csv
olist_orders_dataset.csv
olist_products_dataset.csv
olist_sellers_dataset.csv
product_category_name_translation.csv
```

---

### 2. Curated Parquet Layer

Script:

```text
src/build_curated_layer.py
```

This script converts raw CSV files into curated Parquet files.

It performs:

* Required file validation
* Column name standardization
* Timestamp conversion
* Basic data quality checks
* Parquet export
* Build summary reporting

Output location:

```text
data/curated/olist/
```

---

### 3. Orders Base Table

Script:

```text
src/build_orders_base.py
```

This script joins multiple curated Olist tables into one analytics-ready order-level table.

Output:

```text
data/curated/analytics/orders_base.parquet
```

Table grain:

```text
One row per order_id
```

The table combines:

* Order lifecycle timestamps
* Customer geography
* Product category
* Item count
* Payment value
* Freight value
* Review score
* Delivery delay
* Revenue metrics

---

### 4. Simulated Product Sessions and Funnel Events

Script:

```text
src/simulate_funnel_events.py
```

This script creates three product analytics tables:

```text
data/curated/analytics/user_sessions.parquet
data/curated/analytics/funnel_events.parquet
data/curated/analytics/user_demographics.parquet
```

The simulation creates:

* User sessions
* Control/Treatment assignment
* Device type
* Acquisition channel
* Customer type
* Product category
* Purchase and non-purchase sessions
* Five-stage checkout funnel events

---

## Funnel Design

The checkout funnel contains five stages:

```text
page_view
→ product_view
→ add_to_cart
→ checkout_initiated
→ purchase_complete
```

Main funnel metrics include:

* Page-to-product conversion rate
* Product-to-cart conversion rate
* Cart-to-checkout conversion rate
* Checkout-to-purchase conversion rate
* Overall purchase conversion rate
* Step-level drop-off rate
* Revenue per session
* Average order value

---

## A/B Testing Methodology

The experiment compares two variants:

| Variant   | Description              |
| --------- | ------------------------ |
| Control   | Existing checkout flow   |
| Treatment | Redesigned checkout flow |

Primary metric:

```text
purchase_complete sessions / total exposed sessions
```

Statistical test:

```text
Two-proportion Z-test
```

Significance level:

```text
alpha = 0.05
```

Decision logic:

| Condition                             | Decision            |
| ------------------------------------- | ------------------- |
| p-value < 0.05 and Treatment lift > 0 | Recommend rollout   |
| p-value < 0.05 and Treatment lift < 0 | Reject Treatment    |
| p-value >= 0.05                       | Continue experiment |

The A/B testing script calculates:

* Control sessions
* Control purchases
* Control conversion rate
* Treatment sessions
* Treatment purchases
* Treatment conversion rate
* Absolute lift
* Relative lift
* Z-statistic
* P-value
* 95% confidence interval
* Revenue per session lift
* Rollout decision

---

## DuckDB SQL Analytics Layer

DuckDB is used to query Parquet files directly without setting up a separate database server.

SQL files:

```text
sql/01_create_views.sql
sql/02_funnel_analysis.sql
sql/03_funnel_step_metrics.sql
sql/04_segment_analysis.sql
```

Python runners:

```text
src/run_funnel_analysis.py
src/run_segment_analysis.py
```

Outputs:

```text
outputs/funnel_summary.csv
outputs/funnel_step_metrics.csv
outputs/segment_analysis.csv
outputs/segment_type_summary.csv
```

---

## Segment Analysis

The segment analysis identifies where the Treatment checkout flow performs better or worse.

Segments analyzed:

| Segment Type        | Description                                        |
| ------------------- | -------------------------------------------------- |
| device              | Mobile, desktop, tablet                            |
| acquisition_channel | Organic search, paid search, social, email, direct |
| customer_type       | New vs returning customers                         |
| customer_state      | Customer state from Olist                          |
| product_category    | Primary product category                           |

Segment metrics include:

* Control sessions
* Control purchases
* Control conversion rate
* Treatment sessions
* Treatment purchases
* Treatment conversion rate
* Absolute lift
* Relative lift
* Revenue per session lift

This analysis helps determine whether the Treatment should be rolled out broadly or only to high-performing segments.

---

## Dashboard

The dashboard is built with Streamlit and Plotly.

Run:

```bash
streamlit run src/dashboard.py
```

Dashboard sections:

* Executive Summary
* A/B Test KPIs
* Control vs Treatment conversion comparison
* Funnel visualization
* Step-level drop-off analysis
* Segment-level Treatment lift
* Business recommendation

---
## Dashboard Screenshots

### Executive Summary

![Executive Summary](assets/screenshots/dashboard_executive_summary.png)

### A/B Test Results

![A/B Test Results](assets/screenshots/dashboard_ab_test_results.png)

### Funnel Analysis

![Funnel Analysis](assets/screenshots/dashboard_funnel_analysis.png)

### Segment Analysis

![Segment Analysis](assets/screenshots/dashboard_segment_analysis.png)

### Business Recommendation

![Business Recommendation](assets/screenshots/dashboard_business_recommendation.png)
## Key Output Files

| Output                             | Description                                          |
| ---------------------------------- | ---------------------------------------------------- |
| `outputs/funnel_summary.csv`       | Variant-level funnel conversion and drop-off 
metrics |
| `outputs/funnel_step_metrics.csv`  | Step-level funnel progression metrics                |
| `outputs/ab_test_results.csv`      | Statistical A/B test result                          |
| `outputs/ab_test_counts.csv`       | Control vs Treatment session and purchase counts     |
| `outputs/ab_test_summary.txt`      | Human-readable A/B test summary                      |
| `outputs/segment_analysis.csv`     | Segment-level Treatment lift                         |
| `outputs/segment_type_summary.csv` | Average lift by segment type                         |
| `docs/final_project_metrics.md`    | Final project metrics for README and resume use      |

---

## How to Run This Project

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd ecommerce-experiment-analytics
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add raw Olist data

Download the Olist dataset and place the CSV files inside:

```text
data/raw/olist/
```

### 5. Run the full pipeline

```bash
python src/profile_raw_data.py
python src/build_curated_layer.py
python src/build_orders_base.py
python src/simulate_funnel_events.py
python src/run_funnel_analysis.py
python src/run_ab_test.py
python src/run_segment_analysis.py
python src/generate_project_metrics.py
```

### 6. Launch the dashboard

```bash
streamlit run src/dashboard.py
```

---

## Final Metrics

Final generated metrics are saved in:

```text
docs/final_project_metrics.md
```

This file includes:

* Number of real Olist orders modeled
* Number of simulated sessions
* Number of funnel events
* Number of unique users
* Control conversion rate
* Treatment conversion rate
* Absolute lift
* Relative lift
* P-value
* Confidence interval
* Revenue per session lift
* Rollout decision

---

## Business Recommendation

The final recommendation is based on:

1. Treatment vs Control conversion lift
2. P-value from the two-proportion Z-test
3. 95% confidence interval for lift
4. Revenue per session impact
5. Segment-level consistency

The recommendation is written to:

```text
outputs/ab_test_summary.txt
```

and displayed in the Streamlit dashboard.

---
## Final A/B Test Result

| Metric | Value |
|---|---:|
| Control conversion rate | 24.77% |
| Treatment conversion rate | 27.89% |
| Absolute lift | 3.12 percentage points |
| Relative lift | 12.59% |
| P-value | < 0.001 |
| 95% confidence interval | [2.90%, 3.33%] |
| Revenue per session lift | +$4.50 |
| Decision | Recommend rollout |

## Project Value

This project demonstrates skills required for data analyst, product analyst, analytics engineer, and data engineer roles:

* Product analytics
* Funnel analysis
* A/B testing
* Statistical inference
* SQL analytics
* DuckDB-based OLAP workflow
* Parquet-based data modeling
* Data quality validation
* Segment analysis
* Dashboard storytelling
* Business recommendation writing

---

## Resume-Ready Summary

This project can be summarized as:

> Built an end-to-end product analytics and experimentation platform using Python, DuckDB, SQL, Statsmodels, Plotly, and Streamlit to evaluate a simulated checkout A/B test on top of real Olist e-commerce transaction data.

Resume bullets are available in:

```text
docs/resume_bullets.md
```

---

## Important Limitation

The original Olist dataset does not contain real website clickstream events or actual A/B test assignment.

Therefore, the project clearly separates:

1. Real public e-commerce transaction data
2. Simulated product sessions
3. Simulated checkout funnel events
4. Simulated Control/Treatment assignment

The purpose is to demonstrate product analytics and experimentation methodology using a realistic public data foundation.

---

## Project Status

Completed pipeline stages:

* Day 0: Project setup and documentation foundation
* Day 1: Dataset selection and raw data profiling
* Day 2: Curated Parquet layer
* Day 3: Order-level analytics base table
* Day 4: Simulated product sessions and funnel events
* Day 5: DuckDB funnel analysis
* Day 6: A/B testing statistical analysis
* Day 7: Segment-level product analytics
* Day 8: Streamlit and Plotly dashboard
* Day 9: Final documentation, architecture, metrics, and README polish
