from datetime import datetime
from airflow.decorators import task, dag


from src.run_pipeline import run_pipeline


@dag(
    dag_id="staging_geolocation_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
)
def geolocation_dag_pipeline():
    @task
    def run_geolocation_pipeline():
        run_pipeline("/opt/airflow/configs/pipelines/geolocation_pipeline.yaml")

    run_geolocation_pipeline()


dag = geolocation_dag_pipeline()
