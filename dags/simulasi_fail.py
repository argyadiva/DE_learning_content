## Import python package yang dibutuhkan ##

from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.utils.email import send_email
from datetime import datetime
import smtplib

## definisikan function yang akan digunakan di airflow##
def data_pipeline():
    # ini akan error karena integer tidak bisa ditambah dengan string
    variable = 2 + 'a' 
    return variable

## definisikan function yang akan dipanggil ketika pipeline gagal ##
def failure_callback(context):
    server = smtplib.SMTP("smtp.gmail.com", 587, timeout=10)
    server.starttls()
    print("TLS OK")
    server.login("terryargyadiva@gmail.com", "hmkg jlpf jood fzrh")

    dag_id = context.get("dag").dag_id
    task_id = context.get("task_instance").task_id
    exec_date = context.get("execution_date")
    exception = context.get("exception")

    sender = 'terryargyadiva@gmail.com'
    receiver = 'argyadiva@gmail.com'
    subject = f"[ALERT] Airflow Task Failed - {dag_id}.{task_id}"
    body = f"""
    Airflow Alert
    DAG: {dag_id}
    Task: {task_id}
    Execution Date: {exec_date}
    Error: {exception}
    """
    server.sendmail(
        from_addr='terryargyadiva@gmail.com', 
        to_addrs='argyadiva@gmail.com', 
        msg=body)
    server.quit()

## Dibawah merupakan DAG Pipeline Airflow ##
with DAG(
    dag_id="Demo_Email_Alert",
    start_date=datetime(2025, 1, 1),
    schedule_interval=None,
    catchup=False,
) as dag:

    extract_data = PythonOperator(
        task_id="extract_data",
        # memanggil function "data_pipeline" yang akan dijalankan #
        python_callable=data_pipeline,
        # memanggil function "failure_callback" ketika pipeline gagal #
        on_failure_callback=failure_callback,
    )
