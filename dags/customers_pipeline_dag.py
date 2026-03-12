from datetime import datetime
from airflow.decorators import task, dag


from src.run_pipeline import run_pipeline


@dag(
    dag_id="staging_customers_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
)
def customers_dag_pipeline():
    @task
    def run_customers_pipeline():
        run_pipeline("/opt/airflow/configs/pipelines/customers_pipeline.yaml")

    run_customers_pipeline()


dag = customers_dag_pipeline()
