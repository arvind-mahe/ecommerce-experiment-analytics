from pathlib import Path
import numpy as np
import pandas as pd
from statsmodels.stats.proportion import proportions_ztest, confint_proportions_2indep


ANALYTICS_DIR = Path("data/curated/analytics")
OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

ALPHA = 0.05
MIN_ABSOLUTE_LIFT = 0.005   # 0.50 percentage points
MIN_RELATIVE_LIFT = 0.02    # 2%
MIN_RPS_LIFT = 0.00         # revenue/session must be positive

def load_sessions() -> pd.DataFrame:
    path = ANALYTICS_DIR / "user_sessions.parquet"

    if not path.exists():
        raise FileNotFoundError(
            f"Missing {path}. Run Day 4 first: python src/simulate_funnel_events.py"
        )

    sessions = pd.read_parquet(path)

    required_columns = [
        "session_id",
        "variant",
        "is_purchase_session",
        "revenue",
    ]

    missing_columns = [col for col in required_columns if col not in sessions.columns]

    if missing_columns:
        raise ValueError(f"user_sessions missing required columns: {missing_columns}")

    return sessions


def build_ab_counts(sessions: pd.DataFrame) -> pd.DataFrame:
    ab_counts = (
        sessions
        .groupby("variant", as_index=False)
        .agg(
            sessions=("session_id", "nunique"),
            purchases=("is_purchase_session", "sum"),
            revenue=("revenue", "sum"),
        )
    )

    ab_counts["conversion_rate"] = ab_counts["purchases"] / ab_counts["sessions"]
    ab_counts["revenue_per_session"] = ab_counts["revenue"] / ab_counts["sessions"]
    ab_counts["average_order_value"] = ab_counts["revenue"] / ab_counts["purchases"]

    return ab_counts


def run_two_proportion_ztest(ab_counts: pd.DataFrame) -> dict:
    control = ab_counts.loc[ab_counts["variant"] == "Control"].iloc[0]
    treatment = ab_counts.loc[ab_counts["variant"] == "Treatment"].iloc[0]

    control_sessions = int(control["sessions"])
    control_purchases = int(control["purchases"])
    treatment_sessions = int(treatment["sessions"])
    treatment_purchases = int(treatment["purchases"])

    control_rate = control_purchases / control_sessions
    treatment_rate = treatment_purchases / treatment_sessions

    count = np.array([treatment_purchases, control_purchases])
    nobs = np.array([treatment_sessions, control_sessions])

    z_stat, p_value = proportions_ztest(
        count=count,
        nobs=nobs,
        alternative="two-sided",
    )

    ci_low, ci_high = confint_proportions_2indep(
        count1=treatment_purchases,
        nobs1=treatment_sessions,
        count2=control_purchases,
        nobs2=control_sessions,
        method="wald",
        compare="diff",
        alpha=ALPHA,
    )

    absolute_lift = treatment_rate - control_rate
    relative_lift = absolute_lift / control_rate if control_rate != 0 else np.nan

    rps_lift = float(treatment["revenue_per_session"] - control["revenue_per_session"])
    if (
    p_value < ALPHA
    and absolute_lift >= MIN_ABSOLUTE_LIFT
    and relative_lift >= MIN_RELATIVE_LIFT
    and rps_lift > MIN_RPS_LIFT
    and ci_low > 0
    ):
        decision = "Recommend rollout"
    elif p_value < ALPHA and absolute_lift < 0:
        decision = "Reject treatment"
    elif absolute_lift > 0 and rps_lift > 0:
        decision = "Continue experiment / targeted rollout candidate"
    else:
        decision = "Do not roll out broadly; continue experiment"

    return {
        "control_sessions": control_sessions,
        "control_purchases": control_purchases,
        "control_conversion_rate": control_rate,
        "treatment_sessions": treatment_sessions,
        "treatment_purchases": treatment_purchases,
        "treatment_conversion_rate": treatment_rate,
        "absolute_lift": absolute_lift,
        "relative_lift": relative_lift,
        "z_statistic": z_stat,
        "p_value": p_value,
        "alpha": ALPHA,
        "confidence_interval_low": ci_low,
        "confidence_interval_high": ci_high,
        "control_revenue_per_session": float(control["revenue_per_session"]),
        "treatment_revenue_per_session": float(treatment["revenue_per_session"]),
        "revenue_per_session_lift": float(
            treatment["revenue_per_session"] - control["revenue_per_session"]
        ),
        "decision": decision,
    }


def create_human_readable_summary(result: dict) -> str:
    return f"""
Business Summary

Control conversion rate: {result['control_conversion_rate']:.2%}
Treatment conversion rate: {result['treatment_conversion_rate']:.2%}

Absolute lift: {result['absolute_lift']:.2%}
Relative lift: {result['relative_lift']:.2%}

Z-statistic: {result['z_statistic']:.4f}
P-value: {result['p_value']:.6f}

95% confidence interval for lift:
[{result['confidence_interval_low']:.2%}, {result['confidence_interval_high']:.2%}]

Control revenue per session: {result['control_revenue_per_session']:.2f}
Treatment revenue per session: {result['treatment_revenue_per_session']:.2f}
Revenue per session lift: {result['revenue_per_session_lift']:.2f}

Decision: {result['decision']}
""".strip()


def main():
    print("Loading user sessions...")
    sessions = load_sessions()

    print("Building A/B test counts...")
    ab_counts = build_ab_counts(sessions)

    variants = set(ab_counts["variant"].dropna().unique())

    if variants != {"Control", "Treatment"}:
        raise ValueError(f"Expected Control and Treatment variants. Found: {variants}")

    result = run_two_proportion_ztest(ab_counts)

    result_df = pd.DataFrame([result])

    result_path = OUTPUT_DIR / "ab_test_results.csv"
    counts_path = OUTPUT_DIR / "ab_test_counts.csv"
    summary_path = OUTPUT_DIR / "ab_test_summary.txt"

    result_df.to_csv(result_path, index=False)
    ab_counts.to_csv(counts_path, index=False)

    summary_text = create_human_readable_summary(result)
    summary_path.write_text(summary_text)

    print("\nA/B Test Counts")
    print("=" * 80)
    print(ab_counts.to_string(index=False))

    print("\nA/B Test Results")
    print("=" * 80)
    print(result_df.to_string(index=False))

    print("\n" + summary_text)

    print("\nSaved outputs:")
    print(f"- {result_path}")
    print(f"- {counts_path}")
    print(f"- {summary_path}")


if __name__ == "__main__":
    main()