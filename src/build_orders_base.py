from pathlib import Path
import pandas as pd


CURATED_OLIST_DIR = Path("data/curated/olist")
ANALYTICS_DIR = Path("data/curated/analytics")
ANALYTICS_DIR.mkdir(parents=True, exist_ok=True)


def read_parquet_table(file_name: str) -> pd.DataFrame:
    path = CURATED_OLIST_DIR / file_name
    if not path.exists():
        raise FileNotFoundError(f"Missing curated table: {path}")
    return pd.read_parquet(path)


def build_order_items_agg(order_items: pd.DataFrame) -> pd.DataFrame:
    """
    Aggregates order-item level data into one row per order.
    """
    item_agg = (
        order_items
        .groupby("order_id", as_index=False)
        .agg(
            item_count=("order_item_id", "count"),
            product_count=("product_id", "nunique"),
            seller_count=("seller_id", "nunique"),
            total_item_price=("price", "sum"),
            total_freight_value=("freight_value", "sum"),
            first_shipping_limit_date=("shipping_limit_date", "min"),
        )
    )

    item_agg["gross_order_value"] = (
        item_agg["total_item_price"] + item_agg["total_freight_value"]
    )

    return item_agg


def build_payments_agg(payments: pd.DataFrame) -> pd.DataFrame:
    """
    Aggregates payment data into one row per order.
    """
    payment_agg = (
        payments
        .groupby("order_id", as_index=False)
        .agg(
            payment_count=("payment_sequential", "count"),
            payment_type_count=("payment_type", "nunique"),
            total_payment_value=("payment_value", "sum"),
            max_payment_installments=("payment_installments", "max"),
            primary_payment_type=("payment_type", lambda x: x.mode().iloc[0] if not x.mode().empty else None),
        )
    )

    return payment_agg


def build_reviews_agg(reviews: pd.DataFrame) -> pd.DataFrame:
    """
    Aggregates review data into one row per order.
    """
    review_agg = (
        reviews
        .groupby("order_id", as_index=False)
        .agg(
            review_count=("review_id", "count"),
            avg_review_score=("review_score", "mean"),
            min_review_score=("review_score", "min"),
            max_review_score=("review_score", "max"),
        )
    )

    return review_agg


def build_primary_product_category(
    order_items: pd.DataFrame,
    products: pd.DataFrame,
    category_translation: pd.DataFrame,
) -> pd.DataFrame:
    """
    Assigns a primary product category to each order.

    If an order has multiple products, this uses the category associated with the
    highest total item price in that order.
    """
    product_categories = products.merge(
        category_translation,
        on="product_category_name",
        how="left",
    )

    items_with_category = order_items.merge(
        product_categories[
            [
                "product_id",
                "product_category_name",
                "product_category_name_english",
            ]
        ],
        on="product_id",
        how="left",
    )

    category_value = (
        items_with_category
        .groupby(
            [
                "order_id",
                "product_category_name",
                "product_category_name_english",
            ],
            dropna=False,
            as_index=False,
        )
        .agg(category_item_value=("price", "sum"))
    )

    category_value = category_value.sort_values(
        ["order_id", "category_item_value"],
        ascending=[True, False],
    )

    primary_category = (
        category_value
        .drop_duplicates(subset=["order_id"], keep="first")
        .rename(
            columns={
                "product_category_name": "primary_product_category",
                "product_category_name_english": "primary_product_category_english",
            }
        )
        [
            [
                "order_id",
                "primary_product_category",
                "primary_product_category_english",
            ]
        ]
    )

    return primary_category


def add_business_metrics(df: pd.DataFrame) -> pd.DataFrame:
    """
    Adds derived fields useful for product analytics and business analysis.
    """
    df = df.copy()

    df["order_purchase_date"] = df["order_purchase_timestamp"].dt.date
    df["order_purchase_month"] = df["order_purchase_timestamp"].dt.to_period("M").astype(str)

    df["purchase_to_delivery_days"] = (
        df["order_delivered_customer_date"] - df["order_purchase_timestamp"]
    ).dt.days

    df["estimated_delivery_days"] = (
        df["order_estimated_delivery_date"] - df["order_purchase_timestamp"]
    ).dt.days

    df["delivery_delay_days"] = (
        df["order_delivered_customer_date"] - df["order_estimated_delivery_date"]
    ).dt.days

    df["is_delivered"] = df["order_status"].eq("delivered")

    df["is_late_delivery"] = df["delivery_delay_days"] > 0

    df["has_review"] = df["avg_review_score"].notna()

    df["is_low_review"] = df["avg_review_score"] <= 2

    df["is_high_review"] = df["avg_review_score"] >= 4

    df["revenue"] = df["total_payment_value"].fillna(df["gross_order_value"])

    df["customer_state"] = df["customer_state"].fillna("unknown")

    df["primary_product_category_english"] = (
        df["primary_product_category_english"]
        .fillna(df["primary_product_category"])
        .fillna("unknown")
    )

    return df


def validate_orders_base(df: pd.DataFrame) -> None:
    """
    Validates the final analytics base table.
    """
    if df.empty:
        raise ValueError("orders_base table is empty.")

    if not df["order_id"].is_unique:
        duplicated_orders = df["order_id"].duplicated().sum()
        raise ValueError(f"orders_base has duplicated order_id values: {duplicated_orders}")

    required_columns = [
        "order_id",
        "customer_id",
        "customer_unique_id",
        "order_status",
        "order_purchase_timestamp",
        "customer_state",
        "item_count",
        "total_item_price",
        "total_freight_value",
        "gross_order_value",
        "total_payment_value",
        "revenue",
        "primary_payment_type",
        "avg_review_score",
        "primary_product_category_english",
        "purchase_to_delivery_days",
        "is_delivered",
        "is_late_delivery",
    ]

    missing_columns = [col for col in required_columns if col not in df.columns]

    if missing_columns:
        raise ValueError(f"orders_base missing required columns: {missing_columns}")


def main():
    print("Reading curated Olist tables...")

    orders = read_parquet_table("olist_orders_dataset.parquet")
    customers = read_parquet_table("olist_customers_dataset.parquet")
    order_items = read_parquet_table("olist_order_items_dataset.parquet")
    payments = read_parquet_table("olist_order_payments_dataset.parquet")
    reviews = read_parquet_table("olist_order_reviews_dataset.parquet")
    products = read_parquet_table("olist_products_dataset.parquet")
    category_translation = read_parquet_table("product_category_name_translation.parquet")

    print("Building aggregated tables...")

    item_agg = build_order_items_agg(order_items)
    payment_agg = build_payments_agg(payments)
    review_agg = build_reviews_agg(reviews)
    primary_category = build_primary_product_category(
        order_items,
        products,
        category_translation,
    )

    print("Joining analytics base table...")

    orders_base = (
        orders
        .merge(customers, on="customer_id", how="left")
        .merge(item_agg, on="order_id", how="left")
        .merge(payment_agg, on="order_id", how="left")
        .merge(review_agg, on="order_id", how="left")
        .merge(primary_category, on="order_id", how="left")
    )

    orders_base = add_business_metrics(orders_base)

    validate_orders_base(orders_base)

    output_path = ANALYTICS_DIR / "orders_base.parquet"
    orders_base.to_parquet(output_path, index=False)

    summary = {
        "rows": len(orders_base),
        "columns": len(orders_base.columns),
        "unique_orders": orders_base["order_id"].nunique(),
        "unique_customers": orders_base["customer_unique_id"].nunique(),
        "delivered_orders": int(orders_base["is_delivered"].sum()),
        "total_revenue": float(orders_base["revenue"].sum()),
        "avg_review_score": float(orders_base["avg_review_score"].mean()),
        "late_delivery_rate": float(orders_base["is_late_delivery"].mean()),
    }

    summary_df = pd.DataFrame([summary])
    summary_path = Path("outputs/profiles/orders_base_summary.csv")
    summary_path.parent.mkdir(parents=True, exist_ok=True)
    summary_df.to_csv(summary_path, index=False)

    print("\nOrders Base Build Complete")
    print("=" * 80)
    print(f"Output: {output_path}")
    print(f"Rows: {summary['rows']:,}")
    print(f"Columns: {summary['columns']}")
    print(f"Unique Orders: {summary['unique_orders']:,}")
    print(f"Unique Customers: {summary['unique_customers']:,}")
    print(f"Delivered Orders: {summary['delivered_orders']:,}")
    print(f"Total Revenue: {summary['total_revenue']:,.2f}")
    print(f"Average Review Score: {summary['avg_review_score']:.2f}")
    print(f"Late Delivery Rate: {summary['late_delivery_rate']:.2%}")
    print(f"Summary saved to: {summary_path}")


if __name__ == "__main__":
    main()
