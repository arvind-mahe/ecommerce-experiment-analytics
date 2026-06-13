from pathlib import Path
import pandas as pd


OUTPUT_DIR = Path("outputs")
ANALYTICS_DIR = Path("data/curated/analytics")
DOCS_DIR = Path("docs")
DOCS_DIR.mkdir(parents=True, exist_ok=True)


def pct(value: float) -> str:
    return f"{value:.2%}"


def money(value: float) -> str:
    return f"${value:,.2f}"


def main():
    sessions = pd.read_parquet(ANALYTICS_DIR / "user_sessions.parquet")
    events = pd.read_parquet(ANALYTICS_DIR / "funnel_events.parquet")
    users = pd.read_parquet(ANALYTICS_DIR / "user_demographics.parquet")
    orders = pd.read_parquet(ANALYTICS_DIR / "orders_base.parquet")

    ab = pd.read_csv(OUTPUT_DIR / "ab_test_results.csv").iloc[0]
    funnel = pd.read_csv(OUTPUT_DIR / "funnel_summary.csv")
    segments = pd.read_csv(OUTPUT_DIR / "segment_analysis.csv")

    control = funnel[funnel["variant"] == "Control"].iloc[0]
    treatment = funnel[funnel["variant"] == "Treatment"].iloc[0]

    top_segment = (
        segments.sort_values("relative_lift_percent", ascending=False)
        .head(1)
        .iloc[0]
    )

    summary = f"""# Final Project Metrics

## Dataset Scale

| Metric | Value |
|---|---:|
| Real Olist orders modeled | {len(orders):,} |
| Simulated user sessions | {sessions["session_id"].nunique():,} |
| Simulated funnel events | {len(events):,} |
| Unique users | {users["user_id"].nunique():,} |

## A/B Test Result

| Metric | Value |
|---|---:|
| Control sessions | {int(control["total_sessions"]):,} |
| Treatment sessions | {int(treatment["total_sessions"]):,} |
| Control conversion rate | {pct(ab["control_conversion_rate"])} |
| Treatment conversion rate | {pct(ab["treatment_conversion_rate"])} |
| Absolute lift | {pct(ab["absolute_lift"])} |
| Relative lift | {pct(ab["relative_lift"])} |
| P-value | {ab["p_value"]:.6f} |
| 95% confidence interval for lift | [{pct(ab["confidence_interval_low"])}, {pct(ab["confidence_interval_high"])}] |
| Decision | {ab["decision"]} |

## Revenue Impact

| Metric | Value |
|---|---:|
| Control revenue per session | {money(ab["control_revenue_per_session"])} |
| Treatment revenue per session | {money(ab["treatment_revenue_per_session"])} |
| Revenue per session lift | {money(ab["revenue_per_session_lift"])} |

## Segment Highlight

The strongest observed Treatment lift was in:

```text
{top_segment["segment_type"]} = {top_segment["segment_value"]}
```

with relative lift of:

```text
{top_segment["relative_lift_percent"]:.2f}%
```
"""

    output_path = DOCS_DIR / "final_project_metrics.md"
    output_path.write_text(summary)

    print(summary)
    print(f"\nSaved to: {output_path}")


if __name__ == "__main__":
    main()

