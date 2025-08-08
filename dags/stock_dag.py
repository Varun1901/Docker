from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import sys
sys.path.append('/opt/airflow/scripts')
from fetch_and_update import fetch_and_store_stock

default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': datetime(2025, 8, 8),
    'retries': 1,
    'retry_delay': timedelta(minutes=5)
}

with DAG(
    'stock_pipeline',
    default_args=default_args,
    schedule_interval='@hourly',
    catchup=False
) as dag:
    task1 = PythonOperator(
        task_id='fetch_stock',
        python_callable=fetch_and_store_stock,
        op_args=['AAPL']
    )
