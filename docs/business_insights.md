# Business Insights

## Objective

The goal of this project is to evaluate whether a redesigned checkout flow improves purchase conversion in an e-commerce environment.

The analysis uses real Olist order data as the transaction foundation and a simulated checkout experimentation layer for product analytics.

## Key Questions

This project answers:

1. How do users move through the checkout funnel?
2. Does the Treatment checkout flow improve purchase conversion?
3. Is the observed lift statistically significant?
4. Which user segments benefit most?
5. Should the business roll out the Treatment checkout flow?

## Funnel Insights

The funnel analysis compares user progression across five stages:

```text
page_view
→ product_view
→ add_to_cart
→ checkout_initiated
→ purchase_complete

The main funnel metrics include:

page-to-product conversion
product-to-cart conversion
cart-to-checkout conversion
checkout-to-purchase conversion
overall purchase conversion
step-level drop-off
A/B Testing Insights

The A/B testing layer compares Control and Treatment conversion rates using a two-proportion Z-test.

The analysis evaluates:

conversion lift
statistical significance
confidence interval
revenue per session
rollout decision

See detailed metrics in:

docs/final_project_metrics.md
Segment Insights

The segment analysis compares Treatment impact across:

device
acquisition channel
customer type
customer state
product category

This helps determine whether the Treatment flow should be rolled out broadly or targeted to specific high-performing segments.

Business Recommendation

Use the decision from:

outputs/ab_test_summary.txt

Recommended decision framework:

Result	Recommendation
Positive lift, p-value < 0.05	Roll out Treatment
Negative lift, p-value < 0.05	Reject Treatment
p-value >= 0.05	Continue experiment
Important Limitation

The Olist dataset does not contain real clickstream or A/B test assignment data.

Therefore, this project uses:

Real public transaction data for revenue, customers, orders, products, and reviews.
Simulated session and funnel data for product experimentation.

This limitation is documented clearly to keep the analysis honest.
