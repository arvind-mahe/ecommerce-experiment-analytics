# Methodology

## Overview

This project combines product analytics, SQL-based funnel analysis, statistical A/B testing, and dashboarding.

The workflow follows this structure:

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
Funnel Analysis

The funnel analysis measures how users progress through the checkout journey.

The planned funnel stages are:

Page view
Product view
Add to cart
Checkout initiated
Purchase complete

Each funnel metric is calculated at the session level to avoid double-counting repeated events.

Primary Conversion Metric
purchase_complete sessions / exposed sessions
Drop-Off Metrics

Drop-off will be calculated between each stage:

page_view → product_view
product_view → add_to_cart
add_to_cart → checkout_initiated
checkout_initiated → purchase_complete
A/B Testing

The experiment compares purchase conversion rates between Control and Treatment groups.

The primary metric is binary at the session level:

1 = session completed purchase
0 = session did not complete purchase

A two-proportion Z-test will be used to determine whether the difference in conversion rates is statistically significant.

Statistical Decision Rule
p-value < 0.05 and Treatment conversion is higher: recommend rollout
p-value < 0.05 and Treatment conversion is lower: reject Treatment
p-value >= 0.05: continue experiment or collect more data
Segmentation

Results will be segmented by:

Device
Country
Acquisition channel
Customer type

The goal is to identify where the Treatment performs best or worst.

Business Recommendation

The final recommendation will combine:

Conversion lift
Statistical significance
Segment-level performance
Business risk
Rollout recommendation
