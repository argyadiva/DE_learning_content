# 🛠️ Materi 5: Operasionalisasi, Monitoring, dan Observabilitas

Pada materi ini kita akan belajar bagaimana memastikan **data pipeline tidak hanya berjalan**, tetapi juga menghasilkan **data yang benar, terobservasi, dan terpantau**.  
Fokus utama ada pada penggunaan **Great Expectations (GE)** untuk observabilitas data, serta **Airflow Email Alert** untuk monitoring pipeline.  

---

## 📚 Materi yang Dipelajari

### 1. Great Expectations (GE) – Data Observability
- Bedanya monitoring **pipeline** (jalan/gagal) vs monitoring **data** (benar/tidak).
- Pipeline sukses ≠ Data benar → GE membantu validasi otomatis.
- GE digunakan untuk memvalidasi data sebelum dimuat ke **warehouse/datamart**.

### 2. Airflow Email Alert – Pipeline Monitoring
- Digunakan untuk mengirim **notifikasi otomatis** ke email ketika task gagal.
- Membantu engineer/data team segera mengetahui isu di pipeline.

---

## 🧪 Hands-on Step by Step

### 1. Pelajari Great Expectations di Notebook
Buka dan jalankan notebook berikut:

`notebooks/part5_demo_data_validasi.ipynb`

Notebook ini berisi contoh dasar penggunaan Great Expectations untuk validasi data.

### 2. Demo Great Expectations di Data Pipeline (Airflow)
1. Jalankan docker build untuk membuat docker image: `docker build -t airflow-gx .`

2. Kemudian jalankan Docker Compose untuk mengaktifkan airflow: `docker compose -f airflow.yaml up`

3. Akses Airflow Web UI di browser: http://localhost:8080

4. Jalankan data pipeline: `simulasi data observasi`

5. Buka Great Expectations Data Docs untuk melihat hasil validasi:
`python notebooks/part5_activate_gx_docs.py`
6. Pelajari Airflow Email Alert
    * Pahami konsep on_failure_callback pada DAG/task di Airflow.
    * Callback ini bisa dipakai untuk mengirim email otomatis ketika task gagal.

7. Demo Airflow Email Alert
    * Edit pipeline `demo email alert` → ubah alamat email tujuan di dalam script.

    * Jalankan pipeline tersebut di Airflow.

    * Jika task gagal → cek inbox email, notifikasi otomatis akan masuk.

🎯 Learning Outcome
Setelah menyelesaikan materi ini, peserta akan mampu:

* Memahami perbedaan antara monitoring pipeline vs monitoring data.

* Menggunakan Great Expectations untuk validasi data otomatis.

* Menjalankan pipeline observasi data di Airflow dengan Docker.

* Mengaktifkan Airflow Email Alert sebagai sistem monitoring pipeline.

✨ Dengan ini, kita tidak hanya tahu bahwa pipeline berjalan, tapi juga yakin bahwa data yang diproses benar dan terpantau.
