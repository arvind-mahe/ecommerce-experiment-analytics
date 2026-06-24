from pathlib import Path
import numpy as np
import pandas as pd


ANALYTICS_DIR = Path("data/curated/analytics")
OUTPUT_DIR = Path("data/curated/analytics")
PROFILE_DIR = Path("outputs/profiles")
PROFILE_DIR.mkdir(parents=True, exist_ok=True)


RANDOM_SEED = 42
np.random.seed(RANDOM_SEED)


FUNNEL_STEPS = [
    "page_view",
    "product_view",
    "add_to_cart",
    "checkout_initiated",
    "purchase_complete",
]


DEVICE_PROBABILITIES = {
    "mobile": 0.58,
    "desktop": 0.34,
    "tablet": 0.08,
}


ACQUISITION_CHANNEL_PROBABILITIES = {
    "organic_search": 0.32,
    "paid_search": 0.24,
    "social": 0.18,
    "email": 0.14,
    "direct": 0.12,
}


CONTROL_PROBABILITIES = {
    "product_view": 0.74,
    "add_to_cart": 0.42,
    "checkout_initiated": 0.58,
    "purchase_complete": 0.64,
}


TREATMENT_PROBABILITIES = {
    "product_view": 0.76,
    "add_to_cart": 0.45,
    "checkout_initiated": 0.64,
    "purchase_complete": 0.70,
}


def choose_from_probability_dict(probability_dict: dict, size: int) -> np.ndarray:
    values = list(probability_dict.keys())
    probabilities = list(probability_dict.values())
    return np.random.choice(values, size=size, p=probabilities)


def load_orders_base() -> pd.DataFrame:
    input_path = ANALYTICS_DIR / "orders_base.parquet"

    if not input_path.exists():
        raise FileNotFoundError(
            f"Missing {input_path}. Run Day 3 script first: python src/build_orders_base.py"
        )

    orders_base = pd.read_parquet(input_path)

    delivered_orders = orders_base[
        orders_base["is_delivered"].eq(True)
        & orders_base["order_purchase_timestamp"].notna()
        & orders_base["revenue"].notna()
        & orders_base["customer_unique_id"].notna()
    ].copy()

    if delivered_orders.empty:
        raise ValueError("No delivered orders available for funnel simulation.")

    return delivered_orders


def build_user_demographics(orders_base: pd.DataFrame) -> pd.DataFrame:
    users = (
        orders_base
        .sort_values("order_purchase_timestamp")
        .groupby("customer_unique_id", as_index=False)
        .agg(
            first_order_timestamp=("order_purchase_timestamp", "min"),
            last_order_timestamp=("order_purchase_timestamp", "max"),
            total_orders=("order_id", "nunique"),
            signup_state=("customer_state", "first"),
            primary_product_category=("primary_product_category_english", "first"),
            avg_review_score=("avg_review_score", "mean"),
            total_customer_revenue=("revenue", "sum"),
        )
    )

    users = users.rename(columns={"customer_unique_id": "user_id"})

    users["customer_type"] = np.where(
        users["total_orders"] > 1,
        "returning",
        "new",
    )

    users["acquisition_channel"] = choose_from_probability_dict(
        ACQUISITION_CHANNEL_PROBABILITIES,
        len(users),
    )

    users["signup_country"] = "Brazil"

    return users


def build_user_sessions(orders_base: pd.DataFrame) -> pd.DataFrame:
    sessions = orders_base[
        [
            "order_id",
            "customer_unique_id",
            "order_purchase_timestamp",
            "customer_state",
            "primary_product_category_english",
            "revenue",
            "avg_review_score",
            "purchase_to_delivery_days",
            "is_late_delivery",
        ]
    ].copy()

    sessions = sessions.rename(
        columns={
            "customer_unique_id": "user_id",
            "order_purchase_timestamp": "session_start",
            "primary_product_category_english": "product_category",
        }
    )

    sessions["session_id"] = [
        f"session_{i:07d}" for i in range(1, len(sessions) + 1)
    ]

    sessions["device"] = choose_from_probability_dict(
        DEVICE_PROBABILITIES,
        len(sessions),
    )

    sessions["variant"] = np.random.choice(
        ["Control", "Treatment"],
        size=len(sessions),
        p=[0.50, 0.50],
    )

    sessions["is_purchase_session"] = True

    sessions = sessions[
        [
            "session_id",
            "user_id",
            "order_id",
            "session_start",
            "device",
            "variant",
            "customer_state",
            "product_category",
            "revenue",
            "avg_review_score",
            "purchase_to_delivery_days",
            "is_late_delivery",
            "is_purchase_session",
        ]
    ]

    return sessions

def create_non_purchase_sessions(
    purchase_sessions: pd.DataFrame,
    user_demographics: pd.DataFrame,
    non_purchase_multiplier: float = 5.67,
) -> pd.DataFrame:
    number_of_non_purchase_sessions = int(len(purchase_sessions) * non_purchase_multiplier)

    sampled_users = user_demographics.sample(
        n=number_of_non_purchase_sessions,
        replace=True,
        random_state=RANDOM_SEED,
    ).reset_index(drop=True)

    min_date = purchase_sessions["session_start"].min()
    max_date = purchase_sessions["session_start"].max()

    random_dates = pd.to_datetime(
        np.random.randint(
            min_date.value // 10**9,
            max_date.value // 10**9,
            number_of_non_purchase_sessions,
        ),
        unit="s",
    )

    non_purchase_sessions = pd.DataFrame(
        {
            "session_id": [
                f"session_np_{i:07d}" for i in range(1, number_of_non_purchase_sessions + 1)
            ],
            "user_id": sampled_users["user_id"].values,
            "order_id": None,
            "session_start": random_dates,
            "device": choose_from_probability_dict(
                DEVICE_PROBABILITIES,
                number_of_non_purchase_sessions,
            ),
            "variant": np.random.choice(
                ["Control", "Treatment"],
                size=number_of_non_purchase_sessions,
                p=[0.50, 0.50],
            ),
            "customer_state": sampled_users["signup_state"].values,
            "product_category": sampled_users["primary_product_category"].values,
            "revenue": (
                sampled_users["total_customer_revenue"] / sampled_users["total_orders"]
                ).fillna(0).values,
            "avg_review_score": np.nan,
            "purchase_to_delivery_days": np.nan,
            "is_late_delivery": False,
            "is_purchase_session": False,
        }
    )

    return non_purchase_sessions


def get_variant_probabilities(variant: str) -> dict:
    if variant == "Treatment":
        return TREATMENT_PROBABILITIES
    return CONTROL_PROBABILITIES


def apply_segment_adjustment(base_probability: float, device: str, acquisition_channel: str) -> float:
    adjusted_probability = base_probability

    if device == "mobile":
        adjusted_probability *= 0.94
    elif device == "desktop":
        adjusted_probability *= 1.05

    if acquisition_channel == "email":
        adjusted_probability *= 1.08
    elif acquisition_channel == "paid_search":
        adjusted_probability *= 1.03
    elif acquisition_channel == "social":
        adjusted_probability *= 0.96

    return min(max(adjusted_probability, 0.01), 0.99)


def build_funnel_events(
    sessions: pd.DataFrame,
    user_demographics: pd.DataFrame,
) -> pd.DataFrame:
    sessions_with_channel = sessions.merge(
        user_demographics[["user_id", "acquisition_channel", "customer_type"]],
        on="user_id",
        how="left",
    )

    events = []
    event_id_counter = 1

    for row in sessions_with_channel.itertuples(index=False):
        current_time = row.session_start

        events.append(
            {
                "event_id": f"event_{event_id_counter:09d}",
                "session_id": row.session_id,
                "user_id": row.user_id,
                "event_timestamp": current_time,
                "event_name": "page_view",
                "variant": row.variant,
                "device": row.device,
                "acquisition_channel": row.acquisition_channel,
                "customer_type": row.customer_type,
                "product_category": row.product_category,
                "revenue": 0.0,
            }
        )
        event_id_counter += 1

        if row.is_purchase_session:
            completed_steps = [
                "product_view",
                "add_to_cart",
                "checkout_initiated",
                "purchase_complete",
            ]
        else:
            completed_steps = []
            probabilities = get_variant_probabilities(row.variant)

            for step in [
                "product_view",
                "add_to_cart",
                "checkout_initiated",
                "purchase_complete",
            ]:
                probability = apply_segment_adjustment(
                    probabilities[step],
                    row.device,
                    row.acquisition_channel,
                )

                if np.random.rand() <= probability:
                    completed_steps.append(step)
                else:
                    break

        for step in completed_steps:
            current_time = current_time + pd.Timedelta(
                seconds=int(np.random.randint(15, 360))
            )

            events.append(
                {
                    "event_id": f"event_{event_id_counter:09d}",
                    "session_id": row.session_id,
                    "user_id": row.user_id,
                    "event_timestamp": current_time,
                    "event_name": step,
                    "variant": row.variant,
                    "device": row.device,
                    "acquisition_channel": row.acquisition_channel,
                    "customer_type": row.customer_type,
                    "product_category": row.product_category,
                    "revenue": row.revenue if step == "purchase_complete" else 0.0,
                }
            )
            event_id_counter += 1

    events_df = pd.DataFrame(events)

    return events_df


def validate_simulated_outputs(
    sessions: pd.DataFrame,
    funnel_events: pd.DataFrame,
    user_demographics: pd.DataFrame,
) -> None:
    if sessions.empty:
        raise ValueError("user_sessions is empty.")

    if funnel_events.empty:
        raise ValueError("funnel_events is empty.")

    if user_demographics.empty:
        raise ValueError("user_demographics is empty.")

    if not sessions["session_id"].is_unique:
        raise ValueError("session_id is not unique in user_sessions.")

    if not funnel_events["event_id"].is_unique:
        raise ValueError("event_id is not unique in funnel_events.")

    invalid_variants = set(sessions["variant"].dropna().unique()) - {"Control", "Treatment"}
    if invalid_variants:
        raise ValueError(f"Invalid variants found: {invalid_variants}")

    missing_page_views = set(sessions["session_id"]) - set(
        funnel_events.loc[funnel_events["event_name"].eq("page_view"), "session_id"]
    )

    if missing_page_views:
        raise ValueError("Some sessions do not have page_view events.")


def create_summary(
    sessions: pd.DataFrame,
    funnel_events: pd.DataFrame,
    user_demographics: pd.DataFrame,
) -> pd.DataFrame:
    session_summary = (
        sessions
        .groupby("variant", as_index=False)
        .agg(
            sessions=("session_id", "nunique"),
            purchase_sessions=("is_purchase_session", "sum"),
            revenue=("revenue", "sum"),
        )
    )

    session_summary["purchase_conversion_rate"] = (
        session_summary["purchase_sessions"] / session_summary["sessions"]
    )

    event_counts = (
        funnel_events
        .groupby(["variant", "event_name"], as_index=False)
        .agg(event_sessions=("session_id", "nunique"))
    )

    print("\nVariant Session Summary")
    print("=" * 80)
    print(session_summary.to_string(index=False))

    print("\nEvent Counts by Variant")
    print("=" * 80)
    print(event_counts.to_string(index=False))

    overall_summary = pd.DataFrame(
        [
            {
                "total_sessions": sessions["session_id"].nunique(),
                "total_users": user_demographics["user_id"].nunique(),
                "total_events": len(funnel_events),
                "purchase_sessions": int(sessions["is_purchase_session"].sum()),
                "overall_purchase_conversion_rate": float(
                    sessions["is_purchase_session"].mean()
                ),
                "total_revenue": float(sessions["revenue"].sum()),
            }
        ]
    )

    return overall_summary


def main():
    print("Loading orders_base...")
    orders_base = load_orders_base()

    print("Building user demographics...")
    user_demographics = build_user_demographics(orders_base)

    print("Building purchase sessions from real Olist orders...")
    purchase_sessions = build_user_sessions(orders_base)

    print("Building non-purchase sessions...")
    non_purchase_sessions = create_non_purchase_sessions(
        purchase_sessions,
        user_demographics,
        non_purchase_multiplier=5.67,
    )

    print("Combining sessions...")
    sessions = pd.concat(
        [purchase_sessions, non_purchase_sessions],
        ignore_index=True,
    )

    sessions = sessions.sample(frac=1, random_state=RANDOM_SEED).reset_index(drop=True)

    print("Building funnel events...")
    funnel_events = build_funnel_events(sessions, user_demographics)
    # Use actual funnel completion as the source of truth for purchase conversion

    purchase_session_ids = set(
    funnel_events.loc[
        funnel_events["event_name"] == "purchase_complete",
        "session_id"
    ]
    )
    sessions["is_purchase_session"] = sessions["session_id"].isin(purchase_session_ids)
    # Revenue should only count for sessions that actually converted
    sessions.loc[~sessions["is_purchase_session"], "revenue"] = 0.0
    

    print("Validating outputs...")
    validate_simulated_outputs(sessions, funnel_events, user_demographics)

    sessions_path = OUTPUT_DIR / "user_sessions.parquet"
    events_path = OUTPUT_DIR / "funnel_events.parquet"
    demographics_path = OUTPUT_DIR / "user_demographics.parquet"

    sessions.to_parquet(sessions_path, index=False)
    funnel_events.to_parquet(events_path, index=False)
    user_demographics.to_parquet(demographics_path, index=False)

    summary = create_summary(sessions, funnel_events, user_demographics)
    summary_path = PROFILE_DIR / "funnel_simulation_summary.csv"
    summary.to_csv(summary_path, index=False)

    print("\nFunnel Simulation Complete")
    print("=" * 80)
    print(f"Sessions saved to: {sessions_path}")
    print(f"Events saved to: {events_path}")
    print(f"User demographics saved to: {demographics_path}")
    print(f"Summary saved to: {summary_path}")
    print("\nOverall Summary")
    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()
