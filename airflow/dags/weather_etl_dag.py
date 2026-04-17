from datetime import datetime
import os
import subprocess
import sys

from airflow import DAG
from airflow.operators.python import PythonOperator

ETL_DIR = "/opt/airflow/etl"
DBT_DIR = "/opt/airflow/dbt/weather_etl"
sys.path.append(ETL_DIR)

from extract_weather import extract_weather
from transform_weather import transform_weather
from load_weather import main as load_weather_main


def run_dbt(command: str) -> None:
    env = os.environ.copy()
    subprocess.run(command, shell=True, check=True, cwd=DBT_DIR, env=env)


with DAG(
    dag_id="weather_etl_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule_interval=None,
    catchup=False,
    tags=["etl", "weather", "portfolio"],
) as dag:
    extract_task = PythonOperator(task_id="extract_weather", python_callable=extract_weather)
    transform_task = PythonOperator(task_id="transform_weather", python_callable=transform_weather)
    load_task = PythonOperator(task_id="load_weather", python_callable=load_weather_main)
    dbt_run_task = PythonOperator(task_id="dbt_run", python_callable=lambda: run_dbt("dbt run --profiles-dir ."))
    dbt_test_task = PythonOperator(task_id="dbt_test", python_callable=lambda: run_dbt("dbt test --profiles-dir ."))

    extract_task >> transform_task >> load_task >> dbt_run_task >> dbt_test_task
