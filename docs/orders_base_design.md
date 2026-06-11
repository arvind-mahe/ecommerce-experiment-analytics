# Orders Base Table Design

## Purpose

The `orders_base` table is the main analytics-ready order-level dataset for this project.

It combines raw Olist entities into one business-friendly table that can be queried using DuckDB SQL.

## Output Location

```text
data/curated/analytics/orders_base.parquet
Grain

The grain of this table is:

One row per order_id

This means each row represents one customer order.

Source Tables

The table is built from the following curated Olist datasets:

Source Table	Purpose
olist_orders_dataset	Order status and lifecycle timestamps
olist_customers_dataset	Customer location and unique customer identifier
olist_order_items_dataset	Product, seller, item price, and freight values
olist_order_payments_dataset	Payment method, installments, and payment value
olist_order_reviews_dataset	Customer review score
olist_products_dataset	Product metadata
product_category_name_translation	English product category names
Key Aggregations
Order Items

Order-item records are aggregated to the order level.

Metrics created:

item_count
product_count
seller_count
total_item_price
total_freight_value
gross_order_value
Payments

Payment records are aggregated to the order level.

Metrics created:

payment_count
payment_type_count
total_payment_value
max_payment_installments
primary_payment_type
Reviews

Review records are aggregated to the order level.

Metrics created:

review_count
avg_review_score
min_review_score
max_review_score
Product Category

Each order receives one primary product category.

If an order contains multiple categories, the category with the highest item price is selected.

Derived Business Metrics

The table includes:

Column	Description
order_purchase_date	Date of order purchase
order_purchase_month	Month of purchase
purchase_to_delivery_days	Days from purchase to customer delivery
estimated_delivery_days	Estimated delivery duration
delivery_delay_days	Difference between actual and estimated delivery
is_delivered	Whether the order status is delivered
is_late_delivery	Whether delivery occurred after the estimated date
has_review	Whether the order has a review
is_low_review	Whether average review score is 2 or lower
is_high_review	Whether average review score is 4 or higher
revenue	Payment value, with fallback to gross order value
Validation Rules

The build script validates that:

The final table is not empty.
order_id is unique.
Required analytics columns are present.
Role in the Project

This table will be used to create:

Simulated user sessions
Simulated checkout experiment assignment
Funnel events
A/B testing metrics
Segment-level product analytics
Streamlit dashboard outputs
