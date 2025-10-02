import datetime as dt
from datetime import timedelta

from airflow import DAG
from airflow.operators.bash_operator import BashOperator
from airflow.operators.python_operator import PythonOperator

default_args = {
    'owner': 'data scientist departement',
    'start_date': dt.datetime(2025, 9, 27),
    'retries': 1,
    'retry_delay': dt.timedelta(minutes=1),
}

with DAG('harga_rumah_yogyakarta_etl',
         default_args=default_args,
         schedule_interval='*/20 * * * *',
         catchup=False,
         ) as dag:

    python_extract = BashOperator(task_id='python_extract', bash_command="python /opt/airflow/scripts/part6_extract.py")
    python_transform = BashOperator(task_id='python_transform', bash_command='python /opt/airflow/scripts/part6_transform.py')
    python_load = BashOperator(task_id='python_load', bash_command='python /opt/airflow/scripts/part6_load.py')

python_extract >> python_transform >> python_load
