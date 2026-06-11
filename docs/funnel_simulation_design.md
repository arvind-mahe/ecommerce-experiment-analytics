# Funnel Simulation Design

## Purpose

The original Olist dataset contains real e-commerce order, payment, customer, product, and review data. However, it does not contain website clickstream events or real A/B test assignments.

To support product analytics and experimentation, this project creates a simulated session and funnel-event layer on top of the real Olist transaction data.

## Output Tables

The simulation creates three analytics tables:

| Table | Grain | Description |
|---|---|---|
| user_sessions | One row per session | Session metadata, experiment variant, device, revenue, and order link |
| funnel_events | One row per event | Event-level user progression through the checkout funnel |
| user_demographics | One row per user | User-level customer profile and acquisition channel |

## Funnel Stages

The simulated funnel contains five stages:

```text
page_view
→ product_view
→ add_to_cart
→ checkout_initiated
→ purchase_complete
Experiment Variants

Each session is randomly assigned to one of two variants:

Variant	Description
Control	Existing checkout flow
Treatment	Redesigned checkout flow
Hybrid Data Strategy

This project uses a hybrid approach:

Real Olist order data supplies customer, product, revenue, geography, review, and delivery behavior.
Simulated sessions model product usage behavior.
Simulated A/B test assignment enables experimentation analysis.
Purchase Sessions

Each delivered Olist order becomes a purchase session.

This allows the final purchase events to preserve real order revenue, product category, customer location, review score, and delivery behavior.

Non-Purchase Sessions

Additional non-purchase sessions are generated to simulate users who enter the funnel but do not complete a purchase.

These sessions are sampled from real users and assigned:

Device
Experiment variant
Acquisition channel
Product category
Customer state
Variant Probability Design

The Treatment group receives slightly better funnel progression probabilities than the Control group.

This creates a realistic experiment scenario where the redesigned checkout flow may improve conversion.

Segment Adjustments

Progression probabilities are adjusted by:

Device
Acquisition channel

This creates realistic segment-level differences for later analysis.

Important Limitation

The experiment data is simulated and should not be interpreted as a real Olist A/B test.

The project is designed to demonstrate product analytics methodology, SQL funnel analysis, A/B testing, and dashboarding using a realistic public transaction dataset as the foundation.
