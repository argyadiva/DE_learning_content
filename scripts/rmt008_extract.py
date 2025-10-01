import kagglehub
import os
import pandas as pd
from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()

DATASET_ROOT_DIR = "/opt/airflow/data"
path = kagglehub.dataset_download("bappekim/air-pollution-in-seoul")
print("Path to dataset files:", path)
if not os.path.exists(DATASET_ROOT_DIR):
    os.makedirs(DATASET_ROOT_DIR)
os.system("cp -r {}/* {}".format(path, DATASET_ROOT_DIR))
print("Path to dataset files:", path)

df = spark.read.csv('/opt/airflow/data/AirPollutionSeoul/Measurement_summary.csv', header=True, inferSchema=True)
df.write.csv('/opt/airflow/data/raw/', header=True, mode='overwrite')