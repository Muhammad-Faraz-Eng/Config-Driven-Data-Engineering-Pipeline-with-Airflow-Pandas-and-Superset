from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

from src.run_pipeline import run_pipeline


with DAG(
    dag_id="fact_orders_pipeline",
    start_date=datetime(2024,1,1),
    schedule_interval=None,
    catchup=False
) as dag:

    task = PythonOperator(
        task_id="run_fact_orders_pipeline",
        python_callable=run_pipeline,
        op_kwargs={
            "config_path": "/opt/airflow/configs/pipelines/fact_orders_pipeline.yaml"
        }
    )