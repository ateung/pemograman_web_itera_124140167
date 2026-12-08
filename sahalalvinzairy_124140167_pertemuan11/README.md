# Pertemuan 11 — Bagian 1: Mengenal FastAPI dan Server Pertama

## Menjalankan server

Dari folder ini, instal dependensi lalu jalankan server:

```bash
python -m pip install -r requirements.txt
fastapi dev main.py
```

Buka `http://127.0.0.1:8000/` untuk melihat respons beranda dan `http://127.0.0.1:8000/docs` untuk dokumentasi interaktif Swagger UI.

## Uji endpoint beranda

Pada `/docs`, pilih `GET /`, tekan **Try it out**, lalu **Execute**. Respons yang diharapkan:

```json
{
  "pesan": "API KRS berjalan"
}
```

Status respons yang diharapkan adalah `200 OK`. FastAPI membentuk dokumentasi `/docs` otomatis dari path operation yang dideklarasikan pada aplikasi.
