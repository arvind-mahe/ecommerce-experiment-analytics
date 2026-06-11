from pathlib import Path
import duckdb
import pandas as pd


OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


CREATE_VIEWS_SQL = Path("sql/01_create_views.sql")
FUNNEL_ANALYSIS_SQL = Path("sql/02_funnel_analysis.sql")
FUNNEL_STEP_SQL = Path("sql/03_funnel_step_metrics.sql")


def read_sql_file(path: Path) -> str:
    if not path.exists():
        raise FileNotFoundError(f"Missing SQL file: {path}")
    return path.read_text()


def run_query(con: duckdb.DuckDBPyConnection, sql_path: Path) -> pd.DataFrame:
    query = read_sql_file(sql_path)
    return con.execute(query).df()


def main():
    print("Starting DuckDB funnel analysis...")

    con = duckdb.connect(database=":memory:")

    print("Creating DuckDB views...")
    create_views_query = read_sql_file(CREATE_VIEWS_SQL)
    con.execute(create_views_query)

    print("Running funnel summary query...")
    funnel_summary = run_query(con, FUNNEL_ANALYSIS_SQL)

    print("Running funnel step metrics query...")
    funnel_steps = run_query(con, FUNNEL_STEP_SQL)

    funnel_summary_path = OUTPUT_DIR / "funnel_summary.csv"
    funnel_steps_path = OUTPUT_DIR / "funnel_step_metrics.csv"

    funnel_summary.to_csv(funnel_summary_path, index=False)
    funnel_steps.to_csv(funnel_steps_path, index=False)

    print("\nFunnel Summary")
    print("=" * 100)
    print(funnel_summary.to_string(index=False))

    print("\nFunnel Step Metrics")
    print("=" * 100)
    print(funnel_steps.to_string(index=False))

    print("\nSaved outputs:")
    print(f"- {funnel_summary_path}")
    print(f"- {funnel_steps_path}")


if __name__ == "__main__":
    main()
