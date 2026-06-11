# Data Dictionary

This document defines the raw, curated, and analytical datasets used in the project.

## Planned Tables

---

## user_sessions

Session-level table containing user session metadata and experiment assignment.

| Column | Description |
|---|---|
| session_id | Unique session identifier |
| user_id | Unique user identifier |
| session_start | Timestamp when the session started |
| device | Device used by the customer |
| variant | Experiment group: Control or Treatment |

---

## funnel_events

Event-level table containing user progression through the e-commerce funnel.

| Column | Description |
|---|---|
| event_id | Unique event identifier |
| session_id | Session associated with the event |
| timestamp | Event timestamp |
| event_name | Funnel event name |
| product_category | Product category viewed or purchased |
| cart_value | Simulated cart value for the session |

---

## user_demographics

User-level table containing customer profile information.

| Column | Description |
|---|---|
| user_id | Unique user identifier |
| signup_country | Customer signup country |
| acquisition_channel | Marketing channel that acquired the user |
| customer_type | New or returning customer |

---

## orders

Transaction-level table from the public e-commerce dataset.

| Column | Description |
|---|---|
| order_id | Unique order identifier |
| user_id | Customer associated with the order |
| order_timestamp | Timestamp of order |
| revenue | Order revenue |
| country | Customer or order country |

---

## products

Product-level table if available in the selected public dataset.

| Column | Description |
|---|---|
| product_id | Unique product identifier |
| product_name | Name of product |
| product_category | Product category |
| unit_price | Product price |
