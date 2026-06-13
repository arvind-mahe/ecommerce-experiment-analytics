# Segment Analysis

## Purpose

The segment analysis layer identifies where the Treatment checkout flow performs better or worse than the Control flow.

This goes beyond overall A/B test results and helps determine whether the business should roll out the Treatment to all users or only specific user segments.

## Input Tables

The analysis reads DuckDB views created from:

```text
data/curated/analytics/user_sessions.parquet
data/curated/analytics/funnel_events.parquet
data/curated/analytics/user_demographics.parquet
Segments Analyzed

The analysis compares Control and Treatment performance across:

Segment Type	Description
device	Mobile, desktop, tablet
acquisition_channel	Organic search, paid search, social, email, direct
customer_type	New vs returning customers
customer_state	Customer state from Olist data
product_category	Primary product category for the session
Metrics Calculated

For each segment, the analysis calculates:

Control sessions
Control purchases
Control conversion rate
Treatment sessions
Treatment purchases
Treatment conversion rate
Absolute lift in percentage points
Relative lift percentage
Control revenue
Treatment revenue
Revenue per session lift
Minimum Sample Filter

The SQL query keeps only segments with at least:

100 Control sessions
100 Treatment sessions

This avoids over-interpreting tiny segments.

Output Files
outputs/segment_analysis.csv
outputs/segment_type_summary.csv
Business Use

The segment analysis helps answer:

Which user groups benefited most from the Treatment checkout flow?
Which segments had weak or negative lift?
Is the Treatment safe to roll out broadly?
Should rollout begin with only high-performing segments?
Are there segments that need additional product investigation?
Example Recommendation Language

If Treatment performs well overall and across most major segments:

Recommend full rollout, with continued monitoring by device and acquisition channel.

If Treatment performs well overall but poorly on a specific segment:

Recommend phased rollout, excluding the underperforming segment until further UX investigation is completed.

If Treatment does not perform consistently:

Continue experiment and investigate segment-level behavior before rollout.
