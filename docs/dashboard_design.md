# Dashboard Design

## Purpose

The Streamlit dashboard presents the project results in an interactive product analytics format.

It is designed for product managers, data analysts, analytics engineers, and business stakeholders.

## Dashboard File

```text
src/dashboard.py
How to Run
streamlit run src/dashboard.py
Input Files

The dashboard reads the following output files:

File	Purpose
outputs/funnel_summary.csv	Variant-level funnel conversion and drop-off metrics
outputs/funnel_step_metrics.csv	Step-level funnel progression metrics
outputs/ab_test_results.csv	A/B test statistical result
outputs/ab_test_counts.csv	Control vs Treatment session and purchase counts
outputs/ab_test_summary.txt	Human-readable A/B test summary
outputs/segment_analysis.csv	Segment-level conversion lift analysis
outputs/segment_type_summary.csv	Average lift by segment type
Dashboard Sections
Executive Summary

Shows key A/B testing results:

Control conversion rate
Treatment conversion rate
Absolute lift
Relative lift
P-value
Rollout decision
A/B Test Variant Summary

Compares Control and Treatment by:

Sessions
Purchases
Revenue
Conversion rate
Revenue per session
Average order value
Conversion Funnel Analysis

Visualizes user progression through the funnel:

page_view
→ product_view
→ add_to_cart
→ checkout_initiated
→ purchase_complete
Segment-Level Treatment Impact

Allows users to explore Treatment lift by:

Device
Acquisition channel
Customer type
Customer state
Product category
Business Recommendation

Translates statistical results and segment trends into a product rollout recommendation.

Portfolio Value

This dashboard demonstrates:

Product analytics storytelling
A/B testing communication
Funnel visualization
Segment analysis
Executive-facing dashboard design
