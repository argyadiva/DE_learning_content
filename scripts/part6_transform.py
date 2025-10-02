import pandas as pd
import os
from datetime import datetime

# Import data yang sudah didownload
df = pd.read_csv('/opt/airflow/data/rumah123_yogya_unfiltered.csv',
                encoding="latin1")

# Cleansing data yang dibutuhkan
# Cleansing harga
df['price-clean'] = df['price'].str.replace("Miliar", "").str.replace("Rp", "").str.replace("Juta", "").str.replace(",", ".").str.strip()
df['price-clean'] = df['price-clean'].astype(float)

# Menambahkan angka di belakang
df.loc[df['price'].str.contains('Miliar', na=False), 'price-clean'] = df['price-clean'] * 1000000000
df.loc[df['price'].str.contains('Juta', na=False), 'price-clean'] = df['price-clean'] * 1000000


# Summary sesuai yang dibutuhkan
## Pada contoh ini kita akan merata-rata harga rumah berdasarkan lokasi
## Summary rata-rata, median, maksimum, dan minimum harga dari setiap lokasi
df_summary = (
    df[['listing-location', 'price-clean']]
    .groupby('listing-location', as_index=False, dropna=False)
    .agg({
        "price-clean": ["mean", "median", "max", "min"]
    })
)
df_summary.columns = ["Lokasi", "Rata-rata Harga Rumah", "Median harga Rumah", "Harga Rumah Termahal", "Harga Rumah Termurah"]


# Menambahkan waktu terakhir update untuk monitoring
df_summary['Last Update'] = datetime.now()

# Save data akhir
df_summary.to_excel("/opt/airflow/data/Laporan Harga Rumah per Lokasi di sekitar Yogyakarta.xlsx",
                   index = False)