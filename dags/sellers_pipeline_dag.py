from datetime import datetime
from airflow.decorators import task, dag


from src.run_pipeline import run_pipeline


@dag(
    dag_id="staging_sellers_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
)
def sellers_dag_pipeline():
    @task
    def run_sellers_pipeline():
        run_pipeline("/opt/airflow/configs/pipelines/sellers_pipeline.yaml")

    run_sellers_pipeline()


dag = sellers_dag_pipeline()
