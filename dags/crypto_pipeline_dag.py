from airflow import DAG
from airflow.operators.bash import BashOperator  # type: ignore[import]
# ...existing code...rs.bash import BashOperator
from datetime import datetime, timedelta

default_args = {
    "owner": "kanak",
    "retries": 1,
    "retry_delay": timedelta(minutes=1),
}

with DAG(
    dag_id="crypto_pipeline",
    default_args=default_args,
    start_date=datetime(2025, 1, 1),
    schedule_interval="*/5 * * * *",
    catchup=False,
) as dag:

    extract_task = BashOperator(
        task_id="extract_api_data",
        bash_command="python /opt/airflow/scripts/extract.py"
    )

    silver_task = BashOperator(
        task_id="transform_silver",
        bash_command="python /opt/airflow/scripts/transform.py"
    )

    gold_task = BashOperator(
        task_id="build_gold",
        bash_command="python /opt/airflow/scripts/gold_transform.py"
    )

    extract_task >> silver_task >> gold_task