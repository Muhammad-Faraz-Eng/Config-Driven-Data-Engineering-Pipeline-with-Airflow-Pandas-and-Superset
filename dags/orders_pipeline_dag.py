from datetime import datetime
from airflow.decorators import dag, task


from src.run_pipeline import run_pipeline


@dag(
    dag_id="order_staging_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
)
def orders_pipeline_dag():
    @task
    def run_orders_pipeline():
        run_pipeline("/opt/airflow/configs/pipelines/orders_pipeline.yaml")

    run_orders_pipeline()


dag = orders_pipeline_dag()
