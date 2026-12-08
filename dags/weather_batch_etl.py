"""Airflow DAG for the weather medallion pipeline.

Runs locally without Airflow via `python -m pipeline.run`.
"""

from datetime import datetime, timedelta

try:
    from airflow import DAG
    from airflow.operators.bash import BashOperator
except ImportError:  # local runs without Airflow installed
    DAG = None
    BashOperator = None


if DAG is not None:
    default_args = {
        "owner": "alexliu",
        "retries": 1,
        "retry_delay": timedelta(minutes=5),
    }

    with DAG(
        dag_id="weather_batch_etl",
        default_args=default_args,
        start_date=datetime(2026, 1, 1),
        schedule="@daily",
        catchup=False,
        tags=["weather", "batch", "medallion"],
    ) as dag:
        run_etl = BashOperator(
            task_id="ingest_transform_load",
            bash_command="python -m pipeline.run",
        )
        run_etl
