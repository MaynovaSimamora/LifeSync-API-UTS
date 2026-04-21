# LifeSync: RESTful API Inventaris Alat Medis & Donor Darah

LifeSync adalah sistem manajemen inventaris alat medis dan stok donor darah berbasis web API. Proyek ini dibangun untuk memenuhi tugas UTS mata kuliah Pemrograman Web Lanjutan.

# Fitur Utama
- **Autentikasi JWT**: Registrasi dan Login pengguna untuk keamanan data.
- **Manajemen Inventaris (CRUD)**: Menambah, melihat, memperbarui, dan menghapus data stok medis.
- **Relasi Database**: Menggunakan SQLAlchemy ORM dengan relasi antara User dan Resource.
- **Validasi Data**: Menggunakan Pydantic untuk memastikan input data sesuai standar.
- **Dokumentasi Otomatis**: Terintegrasi dengan Swagger UI (/docs).

# Struktur Proyek
- `main.py`: Entry point aplikasi FastAPI.
- `models.py`: Definisi tabel database (SQLAlchemy).
- `schemas.py`: Skema validasi data (Pydantic).
- `database.py`: Konfigurasi koneksi database SQLite.
- `lifesync.db`: File database lokal.
- `requirements.txt`: Daftar dependensi library Python.

# Cara Menjalankan Aplikasi

1. **Persiapan Lingkungan**
   Pastikan Python sudah terinstal di laptop Anda.

2. **Instalasi Dependensi**
   Buka terminal di folder proyek dan jalankan:
   ```bash
   pip install -r requirements.txt

3. **Menjalankan Server**
    Jalankan perintah berikut untuk mengaktifkan server lokal:
    uvicorn main:app --reload
4. Akses Dokumentasi (Swagger UI)
    Setelah server berjalan, buka browser dan akses:
    http://127.0.0.1:8000/docs