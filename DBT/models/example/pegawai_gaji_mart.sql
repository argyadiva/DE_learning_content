{{ config(materialized='table') }}

select 
    p.pegawai_id,
    p.nama,
    p.jabatan,
    p.unit,
    p.gaji,
    g.avg_gaji,
    g.min_gaji,
    g.max_gaji,
    g.jumlah_pegawai,
    case when p.gaji > g.avg_gaji then 'Di atas rata-rata' else 'Di bawah rata-rata' end as kategori_gaji
from {{ ref('pegawai_clean') }} p
left join {{ ref('gaji_summary') }} g
    on p.unit = g.unit and p.jabatan = g.jabatan
