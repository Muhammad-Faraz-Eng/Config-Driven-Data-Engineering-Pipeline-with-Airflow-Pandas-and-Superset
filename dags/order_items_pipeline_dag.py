from datetime import datetime
from airflow.decorators import task, dag


from src.run_pipeline import run_pipeline


@dag(
    dag_id="staging_orders_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
)
def orders_dag_pipeline():
    @task
    def run_orders_pipeline():
        run_pipeline("/opt/airflow/configs/pipelines/order_items_pipeline.yaml")

    run_orders_pipeline()


dag = orders_dag_pipeline()
