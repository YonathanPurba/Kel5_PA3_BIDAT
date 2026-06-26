# Panduan Instalasi & Menjalankan Project Big Data (BIDAT)

Dokumen ini berisi panduan lengkap untuk melakukan instalasi dan menjalankan project analisis Big Data E-Commerce ini di komputer lokal Anda. Project ini menggunakan **PySpark** untuk pemrosesan data, **MySQL** dan **MongoDB** untuk penyimpanan data, serta **Streamlit** untuk dashboard interaktif.

---

## 1. Prasyarat (Prerequisites)
Pastikan perangkat lunak berikut sudah terinstall di komputer/laptop Anda:
1. **Python 3.8+**: Dapat diunduh melalui [python.org](https://www.python.org/) atau menggunakan [Anaconda](https://www.anaconda.com/).
2. **Java (JRE/JDK 8 atau 11)**: Diperlukan untuk menjalankan Apache Spark (PySpark). Pastikan `JAVA_HOME` sudah diatur di System Variables.
3. **XAMPP / MySQL Server**: Untuk database relasional.
4. **MongoDB**: MongoDB Server (Community Server) berjalan di komputer lokal. Anda juga bisa menginstall MongoDB Compass untuk melihat datanya.

---

## 2. Setup Database

### A. MySQL (via XAMPP)
1. Buka **XAMPP Control Panel**.
2. Klik **Start** pada modul **Apache** dan **MySQL**.
3. Buka browser dan akses [http://localhost/phpmyadmin](http://localhost/phpmyadmin).
4. Buat database baru dengan nama: **`ecommerce_db`**.
5. *Catatan*: Tabel `sales`, `returns`, dan `data_sync_log` akan dibuat secara otomatis ketika Anda menjalankan Jupyter Notebook nantinya.
6. Pastikan konfigurasi default MySQL Anda adalah:
   - Host: `localhost`
   - Port: `3306`
   - User: `root`
   - Password: *(kosong)*

### B. MongoDB
1. Pastikan service MongoDB berjalan di komputer Anda (default host: `localhost`, port: `27017`).
2. Database dengan nama **`ecommerce_db`** dan collection (`sales`, `returns`) akan dibuat dan diisi secara otomatis oleh Jupyter Notebook, sehingga Anda tidak perlu membuat database secara manual di awal.

---

## 3. Instalasi Dependencies Python

1. Buka **Terminal** atau **Command Prompt (CMD)**.
2. Arahkan direktori (cd) ke dalam folder `Source Code` project ini:
   ```bash
   cd "C:\path\to\your\project\Source Code"
   ```
3. *(Opsional namun disarankan)* Buat dan aktifkan Virtual Environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
4. Install semua library yang dibutuhkan dengan menjalankan perintah berikut:
   ```bash
   pip install -r requirements.txt
   ```

---

## 4. Cara Menjalankan Project

Project ini terbagi menjadi 2 tahap utama: **Data Processing & Integrasi Database**, dan **Visualisasi Dashboard**.

### Tahap 1: Data Processing & Integrasi Database (Jupyter Notebook)
1. Pastikan file dataset mentah (`data.csv`) sudah berada di dalam folder `Dataset/`.
2. Buka terminal di folder `Source Code` dan jalankan Jupyter Notebook:
   ```bash
   jupyter notebook
   ```
3. Buka file **`bidat.ipynb`**.
4. Jalankan setiap cell secara berurutan (Run All).
   - Notebook ini akan melakukan proses *data cleaning* menggunakan **PySpark**.
   - Hasil pembersihan data akan diekspor sebagai file CSV ke dalam folder `Output/` (`sales_cleaned.csv` dan `returns_cleaned.csv`).
   - Notebook juga akan otomatis melakukan sinkronisasi data yang sudah bersih ke dalam **MySQL** dan **MongoDB**.

### Tahap 2: Menjalankan Dashboard Interaktif (Streamlit)
1. Buka kembali terminal/CMD (pastikan virtual environment aktif jika Anda menggunakannya).
2. Arahkan direktori (cd) ke dalam folder `Source Code`.
3. Jalankan perintah berikut untuk membuka dashboard:
   ```bash
   streamlit run streamlit_dashboard.py
   ```
4. Browser akan otomatis terbuka dan menampilkan dashboard E-Commerce Analytics pada URL `http://localhost:8501`. Dashboard ini akan memuat data hasil pembersihan untuk divisualisasikan secara interaktif.

---

## Troubleshooting Umum
- **Error saat import pyspark**: Pastikan Java (JRE/JDK) sudah terinstall dan variabel `JAVA_HOME` sudah diatur di Environment Variables Windows Anda.
- **Error koneksi MySQL**: Pastikan modul MySQL di XAMPP sudah berstatus "Running" dan database `ecommerce_db` sudah dibuat sebelumnya melalui phpMyAdmin.
- **Error koneksi MongoDB**: Pastikan service MongoDB lokal berjalan. Jika Anda menggunakan port yang berbeda, Anda perlu menyesuaikan `MONGO_URI` di dalam file `bidat.ipynb`.
