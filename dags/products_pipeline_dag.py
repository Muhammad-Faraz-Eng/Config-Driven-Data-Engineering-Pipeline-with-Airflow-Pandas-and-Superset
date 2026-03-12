from datetime import datetime
from airflow.decorators import task, dag


from src.run_pipeline import run_pipeline


@dag(
    dag_id="staging_products_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
)
def products_dag_pipeline():
    @task
    def run_products_pipeline():
        run_pipeline("/opt/airflow/configs/pipelines/products_pipeline.yaml")

    run_products_pipeline()


dag = products_dag_pipeline()
