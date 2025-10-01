import datetime as dt
from datetime import timedelta

from airflow import DAG
# from airflow.operators.bash_operator import BashOperator
from airflow.operators.bash import BashOperator
from airflow.operators.python_operator import PythonOperator


default_args = {
    'owner': 'terry',
    'start_date': dt.datetime(2025, 1, 8),
    'retries': 1,
    'retry_delay': dt.timedelta(minutes=600),
}


with DAG('Data_Pipeline_3',
         default_args=default_args,
         schedule_interval='*/5 * * * *',
         catchup=False,
         ) as dag:

    install_package = BashOperator(task_id='install_package', bash_command='sudo -u airflow pip install kagglehub')
    extract_crypto_from_API = BashOperator(task_id='extract_crypto_from_API', bash_command='sudo -u airflow python /opt/airflow/scripts/rmt008_extract.py')
    transform_crypto = BashOperator(task_id='transform_crypto', bash_command='sudo -u airflow python /opt/airflow/scripts/rmt008_transform.py')
    load_to_mongo = BashOperator(task_id='load_to_mongo', bash_command='sudo -u airflow python /opt/airflow/scripts/rmt008_load.py')
    
install_package >> extract_crypto_from_API >> transform_crypto >> load_to_mongo