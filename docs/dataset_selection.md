# Dataset Selection

## Selected Dataset

Brazilian E-Commerce Public Dataset by Olist

## Reason for Selection

This project uses the Olist Brazilian E-Commerce dataset because it provides a realistic multi-table e-commerce data model with orders, customers, payments, order items, products, sellers, reviews, and geolocation data.

The dataset is stronger for portfolio use than a simple one-table transaction dataset because it supports multiple business analysis angles:

- Revenue analysis
- Product category analysis
- Customer location analysis
- Payment behavior
- Review analysis
- Delivery performance
- Simulated checkout funnel experimentation

## Project Use

The original Olist data will be used as the real transaction and business behavior layer.

A simulated experiment layer will be added to model:

- Control vs Treatment checkout assignment
- Session-level funnel exposure
- Funnel progression events
- Purchase conversion outcome

## Important Limitation

The original dataset does not contain actual website clickstream events or real A/B test assignment.

Therefore, this project clearly separates:

1. Real public transaction data
2. Simulated product experimentation data

This keeps the project honest while still demonstrating product analytics and experimentation skills.
