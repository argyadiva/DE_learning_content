import pandas as pd
from pymongo import MongoClient

df = pd.read_csv('/opt/airflow/data/transform_result_crypto_pipeline.csv')
client = MongoClient("mongodb+srv://mongodb:mongodb@terry-playground.aoawhv4.mongodb.net/")
document_list = df.to_dict(orient='records')
client['crypto']['crypto_price'].insert_many(document_list)