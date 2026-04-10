from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
from main import ejecutar_pipeline


with DAG(
    dag_id="weather_pipeline",
    start_date=datetime(2026, 4, 10),
    schedule="0 8 * * *",
    catchup=False
) as dag:

    tarea_ejecutar_pipeline = PythonOperator(
        task_id="ejecutar_pipeline",
        python_callable=ejecutar_pipeline,
        dag=dag
    )
