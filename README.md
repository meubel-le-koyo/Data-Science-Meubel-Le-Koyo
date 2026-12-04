# Meubel Le' Koyo - Data Science & Business Analytics

Repositori pengerjaan tim **Data Science (Tim A26-CS019)** pada program **Asah 2026 / Dicoding Capstone** untuk pengembangan solusi analitik bisnis, pengolahan data, penyediaan dataset AI, serta layanan model prediksi bagi mitra UMKM **Meubel Le' Koyo** (Kota Jambi).

- **Dashboard Streamlit (Live):** [https://meuble-lekoyo-analytics.streamlit.app](https://meuble-lekoyo-analytics.streamlit.app)
- **Prediction API (Swagger Docs):** [https://meuble-lekoyo-prediction-api.vercel.app/docs](https://meuble-lekoyo-prediction-api.vercel.app/docs)
- **Health Check API:** [https://meuble-lekoyo-prediction-api.vercel.app/health](https://meuble-lekoyo-prediction-api.vercel.app/health)

> **Catatan Dataset:** Dataset transaksi dan pendukung (`dataset_transaksi_meubel_le_koyo.csv`, `dataset_faq_rag.csv`, dan `dataset_intent_classification.csv`) merupakan **data sintetis (simulasi)** yang dimodelkan untuk keperluan studi kasus, analisis, pelatihan model, dan pengujian sistem pada Capstone Project Meubel Le' Koyo — bukan data transaksi riil perusahaan. Rincian sumber, metode pembuatan, definisi kolom, dan keterbatasannya tersedia pada [Kamus Data (`data/DATA_DICTIONARY.md`)](data/DATA_DICTIONARY.md).

---

## 1. Pemetaan Progres Checklist Wajib (Main Quest) & Side Quest

Seluruh kriteria pada dokumen `docs/[Asah 2026] Checklist Tech Stack.xlsx` dikelola secara terstruktur pada berkas-berkas di dalam repositori ini:

| Kode Kriteria | Butir Checklist | Lokasi Berkas & Bukti Pengerjaan |
| :--- | :--- | :--- |
| **MQ-DS-1** | Mengidentifikasi & menganalisis masalah UMKM serta menjelaskan peran data dalam solusi | - `docs/[Asah 2026] Project Brief - A26-CS019.docx` (Bab 1, 2, 5)<br>- `notebook.ipynb` (Bab 1: Business Understanding)<br>- `README.md` (Deskripsi & Pertanyaan Bisnis) |
| **MQ-DS-2** | Merumuskan pertanyaan bisnis SMART (Specific, Measurable, Actionable, Relevant, Time-bound) | - `notebook.ipynb` (Bab 1.2)<br>- 3 Pertanyaan: Kategori Kontributor Omzet, Adopsi Sistem Tabung, & Preferensi Pembeli Luar Daerah |
| **MQ-DS-3** | Melakukan seluruh tahapan pengolahan data (*Data Wrangling*: Gathering, Assessing, Cleaning) | - `notebook.ipynb` (Penanganan 10 kategori anomali: duplikasi 18 baris, missing values, format tanggal campuran, string mata uang, outlier, durasi negatif, dan rekonsiliasi matematis)<br>- `data/RINCIAN_ANOMALI_DATASET.md` |
| **MQ-DS-4** | Mengolah dan menganalisis data untuk menjawab pertanyaan bisnis disertai proses & visualisasi | - `notebook.ipynb` (EDA univariat & bivariat, grafik kontribusi omzet, proporsi Sistem Tabung vs Tunai, serta perbandingan AOV luar vs dalam kota) |
| **MQ-DS-5** | Menyajikan temuan dan rekomendasi bisnis yang mudah dipahami dan relevan | - `notebook.ipynb` (Kesimpulan & Rekomendasi Aksi)<br>- `docs/[Asah 2026] Project Brief - A26-CS019.docx` (Bab 5.1 & 5.2) |
| **MQ-DS-6** | Menyediakan data/hasil analisis untuk anggota tim lain (Full-Stack & Gen AI) dengan penjelasan | - `data/main_data.csv` (300 baris transaksi bersih)<br>- `data/dataset_faq_rag.csv` & `data/intent_train.csv` / `data/intent_test.csv`<br>- [data/DATA_DICTIONARY.md](data/DATA_DICTIONARY.md)<br>- `README.md` (Bab 6: Panduan Integrasi Lintas Tim) |
| **MQ-DS-7** | Memeriksa ketepatan data (*Data Reconciliation*) sebelum digunakan dalam solusi akhir | - Seluruh metrik agregasi 100% identik di Notebook, Project Brief, dan Dashboard Streamlit: **300 transaksi**, **308 unit**, **Total Omzet Rp 2.493.800.000** |
| **Side Quest 1** | Dasbor interaktif visualisasi bisnis berbasis Streamlit | - `dashboard/dashboard.py` (Multi-filter tanggal, wilayah, metode bayar, kategori; kartu KPI; unggah pembaruan data CSV/XLSX; ekspor CSV)<br>- `.streamlit/config.toml` & `url.txt` |
| **Side Quest 2** | Penyediaan data terstruktur & terdokumentasi untuk Model AI | - `data/dataset_faq_rag.csv` (20 pasangan Q&A RAG)<br>- `data/intent_train.csv` (128 baris) & `data/intent_test.csv` (32 baris) hasil *stratified split* 80/20 dengan 0 duplikasi & 0 *overlap*<br>- [data/DATA_DICTIONARY.md](data/DATA_DICTIONARY.md) & audit di `notebook.ipynb` |
| **Side Quest 3** | Pemodelan prediksi & penyajian REST API untuk integrasi aplikasi | - `models/feature_engineering.py`, `models/train_models.py`, & `models/export_for_vercel.py`<br>- Artefak `models/*.joblib`, `models/model_metadata.json`, & `api/exported_models.json`<br>- REST API FastAPI di `api/main.py` (deployed di Vercel) |

---

## 2. Struktur Repositori

```text
Data-Science-Meubel-Le-Koyo/
├── .streamlit/
│   └── config.toml                            # Konfigurasi tema warna kayu jati Streamlit
├── api/
│   ├── __init__.py
│   ├── exported_models.json                   # Ekspor ringan model Gradient Boosting untuk Vercel
│   ├── main.py                                # REST API FastAPI (estimasi harga & lama produksi)
│   ├── requirements.txt                       # Dependensi minimal khusus deployment Vercel
│   └── vercel.json                            # Konfigurasi routing serverless Vercel
├── dashboard/
│   ├── dashboard.py                           # Aplikasi Streamlit Business Analytics Dashboard
│   └── main_data.csv                          # Data transaksi bersih siap konsumsi dasbor
├── data/
│   ├── DATA_DICTIONARY.md                     # Kamus data lengkap, sumber sintetis, & keterbatasan
│   ├── RINCIAN_ANOMALI_DATASET.md             # Log 10 anomali pembukuan & alur cleaning
│   ├── dataset_faq_rag.csv                    # Dataset basis pengetahuan RAG (20 Q&A)
│   ├── dataset_intent_classification.csv      # Dataset penuh klasifikasi intent (160 sampel)
│   ├── intent_train.csv                       # Split latih stratified 80% (128 sampel, 32/kelas)
│   ├── intent_test.csv                        # Split uji stratified 20% (32 sampel, 8/kelas)
│   ├── dataset_transaksi_meubel_le_koyo.csv   # Data mentah awal (318 baris dengan anomali)
│   ├── dataset_transaksi_meubel_le_koyo.xlsx  # Versi spreadsheet data mentah
│   └── main_data.csv                          # Data bersih (300 transaksi tervalidasi)
├── docs/
│   ├── [Asah 2026] Project Brief - A26-CS019.docx  # Dokumen Project Brief tim A26-CS019
│   └── [Asah 2026] Checklist Tech Stack.xlsx       # Checklist progres tech stack Capstone
├── models/
│   ├── __init__.py
│   ├── export_for_vercel.py                   # Konverter .joblib ke JSON ringan (parity verified)
│   ├── feature_engineering.py                 # Ekstraksi fitur dimensi & spesifikasi produk
│   ├── lead_time_pipeline.joblib              # Pipeline model estimasi lama produksi
│   ├── model_metadata.json                    # Metrik evaluasi, kategori valid, & batasan model
│   ├── price_estimator_pipeline.joblib        # Pipeline model estimasi harga satuan
│   └── train_models.py                        # Audit dataset AI, komparasi 3 model, & ekspor
├── .gitignore
├── notebook.ipynb                             # Notebook utama EDA, audit data AI, & modeling
├── requirements.txt                           # Dependensi pustaka Python (Streamlit & Notebook)
├── url.txt                                    # Tautan deployment Streamlit Community Cloud
└── README.md                                  # Dokumentasi repositori tim
```

---

## 3. Rumusan 3 Pertanyaan Bisnis (Framework SMART)

1. **Pertanyaan 1 (Kategori & Produk Kontributor Omzet):**
   *Kategori produk mebel apa saja yang menyumbangkan nilai omzet terbesar dan produk individual apa yang paling diminati selama periode transaksi Mei 2025 hingga Oktober 2026?*
   - **Hasil:** Kategori **Custom / Nempa** memimpin dengan Rp 631.000.000 (25,3%), diikuti Kursi Tamu (18,6%) dan Lemari Pakaian (15,6%).

2. **Pertanyaan 2 (Adopsi Pembayaran Tunai vs Sistem Tabung):**
   *Berapa proporsi transaksi yang menggunakan skema cicilan tanpa bunga 'Sistem Tabung' dibandingkan Tunai/Transfer, dan bagaimana rekomendasi kuota amannya?*
   - **Hasil:** Sebanyak **28,0% (84 transaksi)** memanfaatkan Sistem Tabung. Direkomendasikan kuota maksimal **5–7 transaksi tabungan aktif per bulan** agar arus kas bahan baku kayu jati tetap aman.

3. **Pertanyaan 3 (Karakteristik Pembeli Luar Kota Jambi):**
   *Bagaimana profil nilai belanja rata-rata (AOV) pembeli dari Luar Kota Jambi dibandingkan pembeli lokal, serta seberapa besar kebutuhan sistem konstruksi Knock-Down?*
   - **Hasil:** Pembeli luar daerah (**19,7% / 59 transaksi**) memiliki rata-rata belanja **Rp 7,99 Juta** (median **Rp 5,90 Juta**) dengan **20,3%** di antaranya menggunakan konstruksi **Knock-Down** untuk kemudahan pengiriman kargo.

---

## 4. Ringkasan Model Prediksi & Evaluasi

Dua model regresi dibangun untuk mendukung kalkulator estimasi pesanan sebelum tahap kesepakatan harga (*price agreement*) pada aplikasi web:

- **Target 1 — Estimasi Harga Satuan (`harga_satuan`):** Memperkirakan harga produk standar maupun pesanan *Custom / Nempa*.
- **Target 2 — Estimasi Lama Produksi (`lama_produksi_hari`):** Memperkirakan durasi pengerjaan hingga *finishing*.

### Metode, Anti-Leakage, dan Dampak Feature Engineering
- Pembagian data menggunakan **stratified split 80/20** (240 latih / 60 uji) berdasarkan `kategori_produk` disertai **5-Fold Cross-Validation**.
- Seluruh transformasi (`OneHotEncoder` dan `StandardScaler`) dibungkus di dalam `sklearn.pipeline.Pipeline` + `ColumnTransformer` agar bebas *data leakage*.
- Fitur tambahan (`dim_max_cm`, `dim_min_cm`, `dim_area_m2`, `is_multi_item_dim`, `is_sultan_or_utuh`, `is_ukir_or_premium`) diekstrak secara deterministik dari teks `dimensi` dan `nama_produk`.
- Pengujian dilakukan pada tiga algoritma (**Ridge Regression**, **Random Forest**, dan **Gradient Boosting**) dengan perbandingan **Baseline (Raw)** vs **Engineered (+Dimensi & Spec)**.
- **Model Terpilih:** **Gradient Boosting** dengan fitur *Engineered* pada kedua target (penurunan MAE harga sekitar 76% dari baseline Rp 3,28 juta / R2 0,46 menjadi sekitar Rp 743 ribu / R2 0,989; estimasi lama produksi mencapai MAE sekitar 1,74 hari / R2 0,961). Rincian metrik lengkap per algoritma tersedia di `models/model_metadata.json` dan `notebook.ipynb`.
- **Guardrail Out-of-Distribution:** Endpoint `POST /api/v1/predict` menolak kategori di luar 9 `kategori_produk` data latih dengan **HTTP 422** agar item katalog baru (misal *Cermin*, *Mimbar*, *Podium*) tidak diberi angka tebakan regresi yang bias.
- **Optimasi Deployment Serverless:** Struktur pohon keputusan dari `.joblib` diekspor melalui `models/export_for_vercel.py` menjadi `api/exported_models.json` (~150 KB) dengan verifikasi selisih prediksi < 0,0001 terhadap `scikit-learn`, sehingga FastAPI berjalan murni dengan Python standar di Vercel.

### Keterbatasan Model
1. Dilatih pada 300 transaksi sintetis; pesanan *Custom / Nempa* dengan detail ukiran khusus tetap memerlukan konfirmasi harga final dari pemilik usaha.
2. Fluktuasi harga bahan baku kayu jati Jepara menuntut *retraining* berkala setelah data transaksi riil terkumpul dari aplikasi web.
3. Estimasi lama produksi belum memasukkan beban antrean bengkel *real-time* (seperti lonjakan permintaan musiman menjelang hari raya).

---

## 5. Panduan Menjalankan Secara Lokal & Deployment

### A. Membuka Notebook & Melatih Ulang Model
1. Pasang dependensi:
   ```bash
   pip install -r requirements.txt scikit-learn joblib
   ```
2. Jalankan pelatihan model, audit dataset AI, dan ekspor JSON untuk API:
   ```bash
   python models/train_models.py
   python models/export_for_vercel.py
   ```
3. Buka `notebook.ipynb` di VS Code, Jupyter Lab, atau Google Colab.

### B. Menjalankan Dashboard Streamlit
```bash
streamlit run dashboard/dashboard.py
```
Akses di peramban: `http://localhost:8501`.

### C. Menjalankan Server API Prediksi (Lokal)
```bash
pip install fastapi uvicorn pydantic
uvicorn api.main:app --reload --port 8000
```
Dokumentasi interaktif Swagger UI tersedia di `http://127.0.0.1:8000/docs` (lokal) atau [https://meuble-lekoyo-prediction-api.vercel.app/docs](https://meuble-lekoyo-prediction-api.vercel.app/docs) (produksi Vercel dengan *Root Directory* diatur ke `api`).

---

## 6. Panduan Penggunaan Data & Integrasi untuk Tim Lain

Seluruh dataset disediakan dalam format **CSV (UTF-8, pemisah koma)**. Definisi lengkap setiap kolom, rentang nilai, dan keterbatasan data dapat dibaca pada [Kamus Data (`data/DATA_DICTIONARY.md`)](data/DATA_DICTIONARY.md).

### A. Untuk Tim Gen AI (Chatbot RAG & Klasifikasi Intent)
1. **Basis Pengetahuan RAG (`data/dataset_faq_rag.csv` — 20 baris)**
   - **Kolom utama:** `id_faq`, `topik`, `pertanyaan`, `jawaban`.
   - **Cara penggunaan:** Gabungkan `topik`, `pertanyaan`, dan `jawaban` sebagai dokumen *chunk* untuk proses *embedding* ke *vector database*.
2. **Dataset Klasifikasi Intent Anti-Leakage (`data/intent_train.csv` & `data/intent_test.csv`)**
   - **Distribusi:** 4 kelas seimbang (`tanya_produk`, `custom_order`, `sistem_tabung`, `out_of_scope`), 0 duplikasi, dan 0 *overlap* teks antara data latih (128 baris, 32/kelas) dan data uji (32 baris, 8/kelas).
   - **Contoh pemuatan (Python):**
     ```python
     import pandas as pd

     df_faq = pd.read_csv("data/dataset_faq_rag.csv")
     train_df = pd.read_csv("data/intent_train.csv")
     test_df = pd.read_csv("data/intent_test.csv")
     ```

### B. Untuk Tim Full-Stack (Web Katalog & Panel Admin)
1. **Integrasi Dashboard Analitik (Streamlit)**
   - Pasang URL embed berikut pada elemen `<iframe>` di halaman analitik panel admin React:
     ```text
     [https://meuble-lekoyo-analytics.streamlit.app/?embed=true](https://meuble-lekoyo-analytics.streamlit.app/?embed=true)
     ```
   - Sertakan tombol tautan langsung menuju [Dashboard Streamlit Meubel Le' Koyo](https://meuble-lekoyo-analytics.streamlit.app) untuk dibuka di tab baru.
2. **Integrasi API Prediksi Harga & Lama Produksi (Vercel FastAPI)**
   - **Base URL Produksi:** `https://meuble-lekoyo-prediction-api.vercel.app`
   - **Endpoint utama:**
     - `GET /health` (cek status layanan)
     - `GET /api/v1/model-info` (daftar kategori valid, metrik model, & batasan)
     - `POST /api/v1/predict` (estimasi harga satuan/total, rentang harga, lama produksi, segmen pelanggan, dan rekomendasi konstruksi)
   - **Contoh Request JSON (`POST /api/v1/predict`):**
     ```json
     {
       "kategori_produk": "Kursi Tamu",
       "nama_produk": "Kursi Tamu Sudut Minimalis Jati",
       "jenis_pesanan": "Standar (Stok Toko)",
       "bahan_kayu": "Kayu Jati Jepara",
       "dimensi": "240 x 180 cm + Meja Tamu",
       "sistem_konstruksi": "Paten (Lem & Baut)",
       "penempatan_ruangan": "Lantai 1",
       "lokasi_pengiriman": "Luar Kota Jambi",
       "jumlah_unit": 1
     }
     ```
3. **Standar Data Transaksi & Acuan KPI Admin (`data/main_data.csv` — 300 baris)**
   - Ekspor CSV dari database admin agar kompatibel dengan fitur **Perbarui Dataset** di Dashboard Streamlit wajib menyertakan minimal 12 kolom: `id_transaksi`, `tanggal` (`YYYY-MM-DD`), `kategori_produk`, `nama_produk`, `bahan_kayu`, `sistem_konstruksi`, `jumlah_unit`, `harga_satuan`, `total_transaksi`, `metode_pembayaran`, `lokasi_pengiriman`, dan `kanal_penjualan`.
   - Terapkan indikator kuota maksimal **5–7 pesanan Sistem Tabung aktif/bulan** dan sorotan opsi konstruksi **Knock-Down** untuk pengiriman luar daerah sesuai rekomendasi analisis.

---

## 7. Rekonsiliasi Data (Data Integrity)

Untuk memastikan kepatuhan kriteria **MQ-DS-7**, berikut hasil pengecekan integritas data:
- **Total Baris Data Bersih:** 300 transaksi
- **Total Kuantitas Terjual:** 308 unit
- **Total Akumulasi Omzet:** **Rp 2.493.800.000**
- Seluruh angka pada dokumen `Project Brief (Bab 5)`, sel agregasi `notebook.ipynb`, dan kartu KPI pada `dashboard.py` memiliki nilai yang **100% konsisten tanpa selisih**.