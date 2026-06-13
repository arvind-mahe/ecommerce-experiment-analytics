from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


OUTPUT_DIR = Path("outputs")


st.set_page_config(
    page_title="E-Commerce Experiment Analytics",
    page_icon="📊",
    layout="wide",
)


@st.cache_data
def load_csv(file_name: str) -> pd.DataFrame:
    path = OUTPUT_DIR / file_name

    if not path.exists():
        st.error(f"Missing required file: {path}")
        st.stop()

    return pd.read_csv(path)


@st.cache_data
def load_text(file_name: str) -> str:
    path = OUTPUT_DIR / file_name

    if not path.exists():
        return "Summary file not found. Run `python src/run_ab_test.py` first."

    return path.read_text()


def format_percent(value: float) -> str:
    return f"{value:.2%}"


def format_number(value: float) -> str:
    return f"{value:,.0f}"


def format_currency(value: float) -> str:
    return f"${value:,.2f}"


def main():
    st.title("E-Commerce Product Experimentation & Funnel Analytics")
    st.caption(
        "A product analytics dashboard using Olist e-commerce data, simulated checkout sessions, "
        "DuckDB SQL funnel metrics, and A/B testing."
    )

    funnel_summary = load_csv("funnel_summary.csv")
    funnel_steps = load_csv("funnel_step_metrics.csv")
    ab_results = load_csv("ab_test_results.csv")
    ab_counts = load_csv("ab_test_counts.csv")
    segment_analysis = load_csv("segment_analysis.csv")
    segment_type_summary = load_csv("segment_type_summary.csv")
    ab_summary_text = load_text("ab_test_summary.txt")

    ab_result = ab_results.iloc[0]

    st.divider()

    st.header("Executive Summary")

    kpi1, kpi2, kpi3, kpi4 = st.columns(4)

    control_rate = ab_result["control_conversion_rate"]
    treatment_rate = ab_result["treatment_conversion_rate"]
    absolute_lift = ab_result["absolute_lift"]
    relative_lift = ab_result["relative_lift"]
    p_value = ab_result["p_value"]
    decision = ab_result["decision"]

    kpi1.metric(
        label="Control Conversion",
        value=format_percent(control_rate),
    )

    kpi2.metric(
        label="Treatment Conversion",
        value=format_percent(treatment_rate),
        delta=format_percent(absolute_lift),
    )

    kpi3.metric(
        label="Relative Lift",
        value=format_percent(relative_lift),
    )

    kpi4.metric(
        label="P-value",
        value=f"{p_value:.6f}",
    )

    st.subheader("Rollout Decision")

    if decision == "Recommend rollout":
        st.success(f"Decision: {decision}")
    elif decision == "Reject treatment":
        st.error(f"Decision: {decision}")
    else:
        st.warning(f"Decision: {decision}")

    st.code(ab_summary_text)

    st.divider()

    st.header("A/B Test Variant Summary")

    display_counts = ab_counts.copy()
    display_counts["conversion_rate"] = display_counts["conversion_rate"].map(
        lambda x: f"{x:.2%}"
    )
    display_counts["revenue_per_session"] = display_counts["revenue_per_session"].map(
        lambda x: f"${x:,.2f}"
    )
    display_counts["average_order_value"] = display_counts["average_order_value"].map(
        lambda x: f"${x:,.2f}"
    )
    display_counts["revenue"] = display_counts["revenue"].map(lambda x: f"${x:,.2f}")

    st.dataframe(display_counts, use_container_width=True)

    variant_chart = px.bar(
        ab_counts,
        x="variant",
        y="conversion_rate",
        text="conversion_rate",
        title="Purchase Conversion Rate by Variant",
    )
    variant_chart.update_traces(texttemplate="%{text:.2%}", textposition="outside")
    variant_chart.update_layout(yaxis_tickformat=".0%")
    st.plotly_chart(variant_chart, use_container_width=True)

    st.divider()

    st.header("Conversion Funnel Analysis")

    selected_variant = st.selectbox(
        "Select variant for funnel chart",
        sorted(funnel_steps["variant"].unique()),
    )

    selected_funnel = funnel_steps[funnel_steps["variant"] == selected_variant].copy()

    funnel_chart = px.funnel(
        selected_funnel,
        x="sessions_reached",
        y="funnel_step",
        title=f"Funnel Progression — {selected_variant}",
    )

    st.plotly_chart(funnel_chart, use_container_width=True)

    st.subheader("Funnel Summary Table")
    st.dataframe(funnel_summary, use_container_width=True)

    dropoff_cols = [
        "variant",
        "page_to_product_dropoff",
        "product_to_cart_dropoff",
        "cart_to_checkout_dropoff",
        "checkout_to_purchase_dropoff",
    ]

    dropoff_df = funnel_summary[dropoff_cols].melt(
        id_vars="variant",
        var_name="funnel_transition",
        value_name="dropoff_rate",
    )

    dropoff_chart = px.bar(
        dropoff_df,
        x="funnel_transition",
        y="dropoff_rate",
        color="variant",
        barmode="group",
        title="Step-Level Drop-off Rate by Variant",
    )
    st.plotly_chart(dropoff_chart, use_container_width=True)

    st.divider()

    st.header("Segment-Level Treatment Impact")

    segment_types = sorted(segment_analysis["segment_type"].unique())

    selected_segment_type = st.selectbox(
        "Select segment type",
        segment_types,
    )

    filtered_segments = segment_analysis[
        segment_analysis["segment_type"] == selected_segment_type
    ].copy()

    top_n = st.slider(
        "Number of segments to display",
        min_value=5,
        max_value=25,
        value=10,
    )

    positive_segments = (
        filtered_segments
        .sort_values("relative_lift_percent", ascending=False)
        .head(top_n)
    )

    segment_chart = px.bar(
        positive_segments,
        x="segment_value",
        y="relative_lift_percent",
        title=f"Top Treatment Lift Segments — {selected_segment_type}",
        text="relative_lift_percent",
    )

    segment_chart.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
    st.plotly_chart(segment_chart, use_container_width=True)

    st.subheader("Segment Analysis Table")
    st.dataframe(filtered_segments, use_container_width=True)

    st.subheader("Average Lift by Segment Type")
    st.dataframe(segment_type_summary, use_container_width=True)

    segment_type_chart = px.bar(
        segment_type_summary,
        x="segment_type",
        y="avg_relative_lift_percent",
        title="Average Relative Lift by Segment Type",
        text="avg_relative_lift_percent",
    )
    segment_type_chart.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
    st.plotly_chart(segment_type_chart, use_container_width=True)

    st.divider()

    st.header("Business Recommendation")

    if decision == "Recommend rollout":
        recommendation = (
            "The Treatment checkout flow shows a statistically significant positive lift. "
            "Recommend rolling out the Treatment experience, while continuing to monitor "
            "segment-level performance by device, acquisition channel, and product category."
        )
        st.success(recommendation)
    elif decision == "Reject treatment":
        recommendation = (
            "The Treatment checkout flow underperforms the Control experience. "
            "Recommend rejecting the Treatment design and investigating UX friction points "
            "before running another experiment."
        )
        st.error(recommendation)
    else:
        recommendation = (
            "The Treatment checkout flow does not show enough statistical evidence for a full rollout. "
            "Recommend continuing the experiment, increasing sample size, or refining the Treatment design."
        )
        st.warning(recommendation)

    st.markdown(
        """
        ### Notes

        This project uses a hybrid data strategy:

        - Real Olist e-commerce transaction data for orders, customers, products, revenue, reviews, and geography.
        - Simulated session and funnel events to model checkout behavior.
        - Simulated Control/Treatment assignment to demonstrate experimentation methodology.
        """
    )


if __name__ == "__main__":
    main()
