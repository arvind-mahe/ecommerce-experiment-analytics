# Experiment Design

## Project Title

E-Commerce Product Analytics & Simulated Checkout Experimentation Platform

## Business Problem

An e-commerce company wants to evaluate whether a redesigned checkout flow improves purchase conversion compared to the existing checkout experience.

## Project Objective

This project builds an end-to-end product analytics workflow using real public e-commerce transaction data and a simulated checkout experiment layer.

The goal is to measure funnel drop-off, evaluate A/B test performance, and generate a business recommendation for whether the Treatment checkout flow should be rolled out.

## Dataset Strategy

The project uses a hybrid dataset strategy:

1. Real public e-commerce transaction data for customer, order, product, country, timestamp, and revenue behavior.
2. Simulated experiment assignment for Control and Treatment checkout variants.
3. Simulated funnel events to model user progression from product view to purchase completion.

## Experiment Groups

- Control: Existing checkout flow
- Treatment: Redesigned checkout flow

## Primary Metric

Purchase conversion rate:

```text
purchase_complete sessions / total exposed sessions
Secondary Metrics
Product view rate
Add-to-cart rate
Checkout initiation rate
Revenue per session
Average order value
Drop-off rate by funnel step
Segmentation Dimensions
Device
Country
Acquisition channel
Customer type
Funnel Stages
page_view
→ product_view
→ add_to_cart
→ checkout_initiated
→ purchase_complete
Hypotheses
Null Hypothesis

The Treatment checkout flow has the same purchase conversion rate as the Control checkout flow.

Alternative Hypothesis

The Treatment checkout flow has a different purchase conversion rate from the Control checkout flow.

Statistical Test

A two-proportion Z-test will be used because the primary outcome is binary at the session level:

purchase or no purchase
Decision Rule
If the p-value is less than 0.05 and the Treatment conversion rate is higher than the Control conversion rate, recommend rollout.

If the p-value is less than 0.05 and the Treatment conversion rate is lower, reject the Treatment.

If the p-value is greater than or equal to 0.05, recommend continuing the experiment or collecting more data.
