# A/B Testing Methodology

## Purpose

This layer evaluates whether the simulated Treatment checkout flow improves purchase conversion compared to the Control checkout flow.

The analysis uses session-level conversion as the primary metric.

## Primary Metric

The primary metric is purchase conversion rate:

```text
purchase sessions / total exposed sessions

A session is counted as a purchase session if it reaches the purchase_complete stage.

Experiment Groups
Variant	Description
Control	Existing checkout flow
Treatment	Redesigned checkout flow
Hypotheses
Null Hypothesis

The Treatment checkout flow has the same purchase conversion rate as the Control checkout flow.

Alternative Hypothesis

The Treatment checkout flow has a different purchase conversion rate from the Control checkout flow.

Statistical Test

A two-proportion Z-test is used because the outcome is binary at the session level:

1 = purchase
0 = no purchase
Significance Level

The test uses:

alpha = 0.05
Metrics Calculated

The A/B testing layer calculates:

Control sessions
Control purchases
Control conversion rate
Treatment sessions
Treatment purchases
Treatment conversion rate
Absolute lift
Relative lift
Z-statistic
P-value
95% confidence interval for conversion lift
Revenue per session
Rollout decision
Decision Logic
Condition	Decision
p-value < 0.05 and Treatment lift > 0	Recommend rollout
p-value < 0.05 and Treatment lift < 0	Reject treatment
p-value >= 0.05	Continue experiment
Segment-Level Testing

The script also calculates segment-level A/B results by:

Device
Customer state
Product category

This helps identify where the Treatment performs better or worse.

Important Limitation

The A/B test assignment is simulated because the original Olist dataset does not contain real experiment assignment or clickstream data.

The purpose of this layer is to demonstrate product experimentation methodology using a realistic e-commerce transaction dataset as the foundation.
