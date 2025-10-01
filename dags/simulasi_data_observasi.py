## Import python package yang dibutuhkan ##

from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.utils.email import send_email
from datetime import datetime
import smtplib
import pandas as pd
import random
import great_expectations as gx

## definisikan function yang akan digunakan di airflow##
def data_extraction():
    #Function untuk membuat data
    # Nama pelanggan sederhana
    nama_list = [
        "Andi", "Budi", "Citra", "Dewi", "Eka", "Fajar", "Gita", "Hadi",
        "Indah", "Joko", "Kartika", "Lukman", "Maya", "Nanda", "Oka",
        "Putri", "Rizal", "Sinta", "Tono", "Utami"
    ]

    data = []
    for i in range(20):
        # ID pelanggan (duplikat untuk i=5)
        customer_id = f"CUST-{1000+i}" if i != 5 else "CUST-1005"
        # Nama (missing untuk i=8)
        nama = nama_list[i] if i != 8 else None
        # Nomor KTP (salah format untuk i=12)
        nomor_ktp = str(random.randint(10**15, 10**16-1)) if i != 12 else "12345"
        # Email (salah format untuk i=15)
        email = f"user{i}@pln.co.id" if i != 15 else "invalid_email"
        # Tanggal tagihan (missing untuk i=3)
        tanggal_tagihan = f"2025-0{random.randint(1,9)}-{random.randint(10,28)}" if i != 3 else None
        # Konsumsi listrik kWh (error negatif untuk i=10)
        kWh = random.randint(100, 5000) if i != 10 else -50
        # Total tagihan (error jika negatif)
        total_tagihan = kWh * 1500 if kWh >= 0 else -1000
        data.append([customer_id, nama, nomor_ktp, email, tanggal_tagihan, kWh, total_tagihan])

    # Simpan ke CSV
    df = pd.DataFrame(data, columns=[
        "customer_id", "nama", "nomor_ktp", "email", "tanggal_tagihan", "kWh", "total_tagihan"
    ])

    df.to_csv("/opt/airflow/data/pln_pelanggan.csv", index=False)
    print("Dummy dataset PLN berhasil dibuat: pln_pelanggan.csv")

def data_validation():
    current_datetime = datetime.now()
    context = gx.get_context(context_root_dir='/opt/airflow/data/gx/')
    datasource_name = f'csv-data-pln_{current_datetime}'
    datasource = context.sources.add_pandas(datasource_name)

    asset_name = f'data-pln_{current_datetime}'
    path_to_data = '/opt/airflow/data/pln_pelanggan.csv'
    asset = datasource.add_csv_asset(asset_name, filepath_or_buffer=path_to_data)
    # Build batch request
    batch_request_feb = asset.build_batch_request()
    checkpoint_name = f'checkpoint_{current_datetime}'
    # Create a checkpoint
    checkpoint = context.add_or_update_checkpoint(
        name = checkpoint_name,
        batch_request = batch_request_feb,
        expectation_suite_name = 'pln_suite'
    )

    checkpoint_result = checkpoint.run()
    context.build_data_docs()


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
    dag_id="simulasi_data_observasi",
    start_date=datetime(2025, 1, 1),
    schedule_interval=None,
    catchup=False,
) as dag:

    extract_data = PythonOperator(
        task_id="extract_data",
        # memanggil function "data_pipeline" yang akan dijalankan #
        python_callable=data_extraction,
        # memanggil function "failure_callback" ketika pipeline gagal #
        on_failure_callback=failure_callback,
    )

    extract_data = PythonOperator(
        task_id="validasi_data",
        # memanggil function "data_pipeline" yang akan dijalankan #
        python_callable=data_validation,
        # memanggil function "failure_callback" ketika pipeline gagal #
        on_failure_callback=failure_callback,
    )
