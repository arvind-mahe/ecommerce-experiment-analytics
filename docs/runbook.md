# Project Runbook

## Purpose

This runbook explains how to reproduce the full analytics workflow from raw data to dashboard.

## Prerequisites

- Python 3.10+
- pip
- virtual environment support
- Olist dataset CSV files placed in `data/raw/olist/`

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
Full Pipeline

Run the scripts in this order:

python src/profile_raw_data.py
python src/build_curated_layer.py
python src/build_orders_base.py
python src/simulate_funnel_events.py
python src/run_funnel_analysis.py
python src/run_ab_test.py
python src/run_segment_analysis.py
python src/generate_project_metrics.py
Dashboard
streamlit run src/dashboard.py
Expected Outputs
outputs/funnel_summary.csv
outputs/funnel_step_metrics.csv
outputs/ab_test_results.csv
outputs/ab_test_counts.csv
outputs/ab_test_summary.txt
outputs/segment_analysis.csv
outputs/segment_type_summary.csv
docs/final_project_metrics.md
Troubleshooting

If a script fails because a file is missing, rerun the previous script in the pipeline.

If Parquet files are missing, run:

python src/build_curated_layer.py
python src/build_orders_base.py
python src/simulate_funnel_events.py

If dashboard files are missing, run:

python src/run_funnel_analysis.py
python src/run_ab_test.py
python src/run_segment_analysis.py
