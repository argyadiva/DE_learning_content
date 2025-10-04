{{ config(materialized='table') }}

select 
    unit,
    jabatan,
    avg(gaji) as avg_gaji,
    min(gaji) as min_gaji,
    max(gaji) as max_gaji,
    count(*) as jumlah_pegawai
from {{ ref('pegawai_clean') }}
group by unit, jabatan
