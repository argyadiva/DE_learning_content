{{ config(materialized='table') }}

with source as (
    select * from {{ ref('pegawai_pln') }}
),
cleaned as (
    select 
        pegawai_id,
        upper(nama) as nama,
        jabatan,
        unit,
        gaji,
        cast(tanggal_masuk as date) as tanggal_masuk
    from source
    where pegawai_id is not null
)
select * from cleaned
