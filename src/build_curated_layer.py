from pathlib import Path
import pandas as pd


RAW_DIR = Path("data/raw/olist")
CURATED_DIR = Path("data/curated/olist")
CURATED_DIR.mkdir(parents=True, exist_ok=True)


DATE_COLUMNS = {
    "olist_orders_dataset.csv": [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date",
    ],
    "olist_order_reviews_dataset.csv": [
        "review_creation_date",
        "review_answer_timestamp",
    ],
    "olist_order_items_dataset.csv": [
        "shipping_limit_date",
    ],
}


EXPECTED_FILES = [
    "olist_customers_dataset.csv",
    "olist_geolocation_dataset.csv",
    "olist_order_items_dataset.csv",
    "olist_order_payments_dataset.csv",
    "olist_order_reviews_dataset.csv",
    "olist_orders_dataset.csv",
    "olist_products_dataset.csv",
    "olist_sellers_dataset.csv",
    "product_category_name_translation.csv",
]


def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """
    Standardizes column names for easier SQL querying.
    """
    df = df.copy()
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_", regex=False)
    )
    return df


def convert_date_columns(df: pd.DataFrame, file_name: str) -> pd.DataFrame:
    """
    Converts known date/timestamp columns into pandas datetime format.
    """
    df = df.copy()

    for col in DATE_COLUMNS.get(file_name, []):
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")

    return df


def validate_required_files() -> None:
    """
    Ensures all expected raw CSV files exist before building curated data.
    """
    missing_files = []

    for file_name in EXPECTED_FILES:
        file_path = RAW_DIR / file_name
        if not file_path.exists():
            missing_files.append(file_name)

    if missing_files:
        raise FileNotFoundError(
            "Missing expected raw files:\n" + "\n".join(missing_files)
        )


def validate_dataframe(df: pd.DataFrame, file_name: str) -> None:
    """
    Basic validation to catch completely broken inputs.
    """
    if df.empty:
        raise ValueError(f"{file_name} is empty.")

    if df.columns.duplicated().any():
        duplicated_cols = df.columns[df.columns.duplicated()].tolist()
        raise ValueError(f"{file_name} has duplicated columns: {duplicated_cols}")


def build_curated_file(file_name: str) -> dict:
    """
    Reads one raw CSV file, cleans it, validates it, and writes it as Parquet.
    """
    input_path = RAW_DIR / file_name
    output_name = file_name.replace(".csv", ".parquet")
    output_path = CURATED_DIR / output_name

    print(f"Processing: {file_name}")

    df = pd.read_csv(input_path)

    original_rows = len(df)
    original_cols = len(df.columns)

    df = clean_column_names(df)
    df = convert_date_columns(df, file_name)
    validate_dataframe(df, file_name)

    df.to_parquet(output_path, index=False)

    result = {
        "source_file": file_name,
        "output_file": output_name,
        "rows": original_rows,
        "columns": original_cols,
        "missing_values": int(df.isna().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum()),
        "output_path": str(output_path),
    }

    print(f"  Rows: {original_rows:,}")
    print(f"  Columns: {original_cols}")
    print(f"  Saved: {output_path}")
    print("-" * 80)

    return result


def main():
    validate_required_files()

    build_results = []

    for file_name in EXPECTED_FILES:
        result = build_curated_file(file_name)
        build_results.append(result)

    summary_df = pd.DataFrame(build_results)

    summary_path = Path("outputs/profiles/curated_build_summary.csv")
    summary_path.parent.mkdir(parents=True, exist_ok=True)
    summary_df.to_csv(summary_path, index=False)

    print("\nCurated Layer Build Complete")
    print("=" * 80)
    print(summary_df.to_string(index=False))
    print(f"\nSaved build summary to: {summary_path}")


if __name__ == "__main__":
    main()
