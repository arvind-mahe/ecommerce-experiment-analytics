from pathlib import Path
import pandas as pd

RAW_DIR = Path("data/raw/olist")
OUTPUT_DIR = Path("outputs/profiles")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def profile_csv(file_path: Path) -> dict:
    df = pd.read_csv(file_path)

    profile = {
        "file_name": file_path.name,
        "rows": len(df),
        "columns": len(df.columns),
        "column_names": ", ".join(df.columns),
        "missing_values_total": int(df.isna().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum()),
    }

    return profile


def main():
    csv_files = sorted(RAW_DIR.glob("*.csv"))

    if not csv_files:
        raise FileNotFoundError(
            f"No CSV files found in {RAW_DIR}. Download and unzip the Olist dataset first."
        )

    profiles = []

    print("\nRaw Dataset Profile")
    print("=" * 80)

    for file_path in csv_files:
        df = pd.read_csv(file_path)
        profile = profile_csv(file_path)
        profiles.append(profile)

        print(f"\nFile: {file_path.name}")
        print(f"Rows: {profile['rows']:,}")
        print(f"Columns: {profile['columns']}")
        print("Column Names:")
        for col in df.columns:
            print(f"  - {col}")

        print("\nSample Rows:")
        print(df.head(3).to_string(index=False))

    profile_df = pd.DataFrame(profiles)
    output_path = OUTPUT_DIR / "raw_dataset_profile.csv"
    profile_df.to_csv(output_path, index=False)

    print("\n" + "=" * 80)
    print(f"Saved profile summary to: {output_path}")


if __name__ == "__main__":
    main()
