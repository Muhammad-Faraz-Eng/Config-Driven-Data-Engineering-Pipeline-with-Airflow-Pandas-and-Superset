from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

from src.run_pipeline import run_pipeline


with DAG(
    dag_id="dim_products_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule_interval=None,
    catchup=False,
) as dag:

    task = PythonOperator(
        task_id="run_dim_products_pipeline",
        python_callable=run_pipeline,
        op_kwargs={
            "config_path": "/opt/airflow/configs/pipelines/dim_products_pipeline.yaml"
        },
    )
