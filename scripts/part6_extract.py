import kagglehub
import os
import pandas as pd

# Extract data dari sumbernya
path = kagglehub.dataset_download("pramudyadika/yogyakarta-housing-price-ndonesia")

# Tentukan folder tujuan yang diinginkan
DATASET_ROOT_DIR = "/opt/airflow/data/"
# if not os.path.exists(DATASET_ROOT_DIR):
#     os.makedirs(DATASET_ROOT_DIR)

# Download data ke dalam folder yang kita tuju
os.system("cp -r {}/* {}".format(path, DATASET_ROOT_DIR))

# Print jika berhasil
print("Dataset berhasil didownload")