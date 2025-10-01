FROM apache/airflow:2.3.4-python3.10
USER airflow
COPY requirements.txt .
RUN pip install -r requirements.txt