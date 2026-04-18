from datetime import datetime
import sys

from airflow import DAG
from airflow.operators.python import PythonOperator

ETL_DIR = "/opt/airflow/etl"
sys.path.append(ETL_DIR)

from extract_weather import extract_weather
from transform_weather import transform_weather
from load_weather import main as load_weather_main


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

    extract_task >> transform_task >> load_task