from datetime import datetime
from airflow.decorators import task, dag


from src.run_pipeline import run_pipeline


@dag(
    dag_id="staging_order_payments_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
)
def order_payments_dag_pipeline():
    @task
    def run_order_payments_pipeline():
        run_pipeline("/opt/airflow/configs/pipelines/order_payments_pipeline.yaml")

    run_order_payments_pipeline()


dag = order_payments_dag_pipeline()
