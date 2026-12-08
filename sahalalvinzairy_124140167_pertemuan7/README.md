# Pertemuan 7 — ProductsAPI

## Identitas
- **Nama:** Sahal alvin zairy
- **NIM:** 124140167
- **Kelas Praktikum:** RA

## Deskripsi
ProductsAPI adalah REST API sederhana untuk mengelola kategori dan produk. Satu kategori dapat memiliki beberapa produk, sementara setiap produk terhubung ke satu kategori. API dibuat dengan Pyramid, SQLAlchemy, Alembic, dan Marshmallow.

## Struktur Proyek
```text
products_api/
  models/       Model Category dan Product serta relasi database
  schemas/      Validasi input dan serialisasi output Marshmallow
  services/     Logika bisnis terpisah dari view
  views/        Controller endpoint Pyramid
  scripts/      Seeding kategori dan produk
  alembic/      Konfigurasi serta revisi migrasi database
  tests/        Pengujian endpoint dengan pytest
```

## Relasi dan Aturan Data
- **Category → Product:** relasi one-to-many melalui `products.category_id`.
- SKU produk dan nama kategori harus unik.
- Harga minimal `0.01`; nama, SKU, dan kategori produk divalidasi oleh Marshmallow.
- Menghapus produk melakukan **soft delete** (`is_active = false`) agar data riwayat tetap tersimpan.
- Kategori yang masih mempunyai produk tidak dapat dihapus.

## Instalasi dan Konfigurasi
Pastikan Python dan PostgreSQL sudah tersedia. Dari folder tugas, buat virtual environment dan pasang dependensi:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[testing]"
Copy-Item .env.example .env
```

Sesuaikan variabel database di `.env` bila perlu. Buat database `products_api_db` di PostgreSQL:

```sql
CREATE DATABASE products_api_db;
```

Lalu jalankan migrasi, seeding, dan server:

```powershell
alembic -c development.ini upgrade head
python -m products_api.scripts.initialize_db development.ini
pserve development.ini --reload
```

Server berjalan di `http://localhost:6543`. Untuk mencoba tanpa server PostgreSQL, konfigurasi SQLite tersedia:

```powershell
alembic -c development-sqlite.ini upgrade head
python -m products_api.scripts.initialize_db development-sqlite.ini
pserve development-sqlite.ini --reload
```

## Endpoint

| Method | Endpoint | Keterangan |
| --- | --- | --- |
| GET | `/api/v1/categories` | Daftar kategori |
| POST | `/api/v1/categories` | Membuat kategori |
| GET | `/api/v1/categories/{id}` | Detail kategori |
| PUT | `/api/v1/categories/{id}` | Memperbarui kategori |
| DELETE | `/api/v1/categories/{id}` | Menghapus kategori kosong |
| GET | `/api/v1/products` | Daftar produk aktif |
| POST | `/api/v1/products` | Membuat produk |
| GET | `/api/v1/products/{id}` | Detail produk aktif |
| PUT | `/api/v1/products/{id}` | Memperbarui produk |
| DELETE | `/api/v1/products/{id}` | Menonaktifkan produk |

Contoh membuat produk (gunakan `category_id` kategori yang sudah ada):

```powershell
curl.exe -X POST http://localhost:6543/api/v1/products -H "Content-Type: application/json" -d '{"name":"Mouse Kabel","description":"Mouse USB sederhana","price":85000,"sku":"ELK-3001","category_id":1}'
```

Contoh mengubah produk dan menghapusnya:

```powershell
curl.exe -X PUT http://localhost:6543/api/v1/products/1 -H "Content-Type: application/json" -d '{"price":95000}'
curl.exe -X DELETE http://localhost:6543/api/v1/products/1
```

Request tidak valid mendapat `400`, SKU atau nama kategori duplikat mendapat `409`, dan data yang tidak ditemukan mendapat `404`. Pembuatan resource merespons `201`; penghapusan merespons `204`.

## Bukti Pengujian cURL

**CRUD produk dan validasi:**

![Pengujian API produk menggunakan cURL](screenshot-api-products.png)

**CRUD kategori dan relasi produk:**

![Pengujian API kategori menggunakan cURL](screenshot-api-categories.png)

## Menjalankan Test

```powershell
pytest
```

Test membuat database SQLite sementara, sehingga tidak mengubah database PostgreSQL. Frontend React pada materi merupakan bonus dan tidak termasuk implementasi tugas ini.
