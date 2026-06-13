from pathlib import Path
import duckdb
import pandas as pd


OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

CREATE_VIEWS_SQL = Path("sql/01_create_views.sql")
SEGMENT_ANALYSIS_SQL = Path("sql/04_segment_analysis.sql")


def read_sql(path: Path) -> str:
    if not path.exists():
        raise FileNotFoundError(f"Missing SQL file: {path}")
    return path.read_text()


def main():
    print("Starting segment analysis with DuckDB...")

    con = duckdb.connect(database=":memory:")

    print("Creating views...")
    con.execute(read_sql(CREATE_VIEWS_SQL))

    print("Running segment analysis query...")
    segment_df = con.execute(read_sql(SEGMENT_ANALYSIS_SQL)).df()

    output_path = OUTPUT_DIR / "segment_analysis.csv"
    segment_df.to_csv(output_path, index=False)

    print("\nSegment Analysis Complete")
    print("=" * 100)
    print(f"Rows: {len(segment_df):,}")
    print(f"Output: {output_path}")

    print("\nTop 15 Positive Treatment Lift Segments")
    print("=" * 100)
    print(
        segment_df
        .sort_values("relative_lift_percent", ascending=False)
        .head(15)
        .to_string(index=False)
    )

    print("\nTop 15 Negative Treatment Lift Segments")
    print("=" * 100)
    print(
        segment_df
        .sort_values("relative_lift_percent", ascending=True)
        .head(15)
        .to_string(index=False)
    )

    print("\nAverage Lift by Segment Type")
    print("=" * 100)
    segment_type_summary = (
        segment_df
        .groupby("segment_type", as_index=False)
        .agg(
            segments=("segment_value", "count"),
            avg_absolute_lift_pp=("absolute_lift_percentage_points", "mean"),
            avg_relative_lift_percent=("relative_lift_percent", "mean"),
            avg_revenue_per_session_lift=("revenue_per_session_lift", "mean"),
        )
        .sort_values("avg_relative_lift_percent", ascending=False)
    )

    print(segment_type_summary.to_string(index=False))

    summary_path = OUTPUT_DIR / "segment_type_summary.csv"
    segment_type_summary.to_csv(summary_path, index=False)

    print("\nSaved outputs:")
    print(f"- {output_path}")
    print(f"- {summary_path}")


if __name__ == "__main__":
    main()
