# Meubel Le' Koyo - Data Science & Business Analytics

Repositori pengerjaan tim **Data Science (Tim A26-CS019)** pada program **Asah 2026 / Dicoding Capstone** untuk pengembangan solusi analitik bisnis, pengolahan data, dan penyediaan dataset pendukung bagi mitra UMKM **Meubel Le' Koyo** (Kota Jambi).

> **Catatan Dataset:** Dataset transaksi dan pendukung (`dataset_transaksi_meubel_le_koyo.csv`, `dataset_faq_rag.csv`, dan `dataset_intent_classification.csv`) merupakan **data sintetis (simulasi)** yang dimodelkan untuk keperluan studi kasus, analisis, dan pengujian sistem pada Capstone Project Meubel Le' Koyo — bukan data transaksi riil perusahaan. Rincian sumber, metode pembuatan, definisi kolom, dan keterbatasannya tersedia pada [Kamus Data (`data/DATA_DICTIONARY.md`)](data/DATA_DICTIONARY.md).

---

## 1. Pemetaan Progres Checklist Wajib (Main Quest) & Side Quest

Seluruh kriteria pada dokumen `[Asah 2026] Checklist Tech Stack.xlsx` dikelola secara terstruktur pada berkas-berkas di dalam repositori ini:

| Kode Kriteria | Butir Checklist | Lokasi Berkas & Bukti Pengerjaan |
| :--- | :--- | :--- |
| **MQ-DS-1** | Mengidentifikasi & menganalisis masalah UMKM serta menjelaskan peran data dalam solusi | • `docs/[Asah 2026] Project Brief - A26-CS019.docx` (Bab 1, 2, 5)<br>• `notebook.ipynb` (Bab 1: Business Understanding)<br>• `README.md` (Deskripsi & Pertanyaan Bisnis) |
| **MQ-DS-2** | Merumuskan pertanyaan bisnis SMART (Specific, Measurable, Actionable, Relevant, Time-bound) | • `notebook.ipynb` (Sel Markdown Bab 1.2)<br>• 3 Pertanyaan: Kategori Kontributor Omzet, Adopsi Sistem Tabung, & Preferensi Pembeli Luar Daerah |
| **MQ-DS-3** | Melakukan seluruh tahapan pengolahan data (*Data Wrangling*: Gathering, Assessing, Cleaning) | • `notebook.ipynb` (Sel 5–18): Menangani 10 kategori anomali (duplikasi 18 baris, missing values, string currency, outlier, durasi negatif, relasi matematika total transaksi)<br>• `data/RINCIAN_ANOMALI_DATASET.md` |
| **MQ-DS-4** | Mengolah dan menganalisis data untuk menjawab pertanyaan bisnis disertai proses & visualisasi | • `notebook.ipynb` (Sel 19–30): EDA univariat & bivariat, visualisasi bar horizontal omzet, donut chart proporsi tabung vs tunai, grouped bar AOV luar vs dalam kota |
| **MQ-DS-5** | Menyajikan temuan dan rekomendasi bisnis yang mudah dipahami dan relevan | • `notebook.ipynb` (Sel 31–33: Kesimpulan & Rekomendasi Aksi)<br>• `docs/[Asah 2026] Project Brief - A26-CS019.docx` (Bab 5.1 & 5.2) |
| **MQ-DS-6** | Menyediakan data/hasil analisis untuk anggota tim lain (Full-Stack & Gen-AI) dengan penjelasan | • `data/main_data.csv`: Data transaksi bersih (300 baris) untuk dasbor dan katalog<br>• `data/dataset_intent_classification.csv`: Dataset latih klasifikasi intent untuk tim Gen-AI<br>• `data/dataset_faq_rag.csv`: Pasangan Q&A untuk sistem RAG Gen-AI<br>• [data/DATA_DICTIONARY.md](data/DATA_DICTIONARY.md): Kamus data lengkap seluruh dataset<br>• `README.md` (Bab 5: Panduan Penggunaan Data untuk Tim Lain) |
| **MQ-DS-7** | Memeriksa ketepatan data (*Data Reconciliation*) sebelum digunakan dalam solusi akhir | • Seluruh metrik agregasi terbukti 100% identik di Notebook, Project Brief, dan Dashboard Streamlit: **300 transaksi**, **308 unit**, **Total Omzet Rp 2.460.600.000** |
| **Side Quest 1** | Dasbor interaktif visualisasi bisnis berbasis Streamlit | • `dashboard/dashboard.py` (Multi-filter tanggal, wilayah, metode bayar, kategori; kartu KPI; unggah pembaruan data CSV/XLSX; ekspor CSV)<br>• `.streamlit/config.toml`: Konfigurasi tema kayu jati<br>• `url.txt`: Tautan deployment live Streamlit |
| **Side Quest 2** | Penyediaan data terstruktur & terdokumentasi untuk Model AI | • `data/dataset_faq_rag.csv` (20 pasangan Q&A RAG)<br>• `data/dataset_intent_classification.csv` (160 sampel, 4 kelas seimbang, 0 duplikasi, split train/test bebas leakage)<br>• [data/DATA_DICTIONARY.md](data/DATA_DICTIONARY.md) (Kamus data, label sintetis, & keterbatasan) |

---

## 2. Struktur Repositori

```text
Data-Science-Meubel-Le-Koyo/
├── .streamlit/
│   └── config.toml                            # Konfigurasi tema warna kayu jati Streamlit
├── dashboard/
│   ├── dashboard.py                           # Aplikasi Streamlit Business Analytics Dashboard
│   └── main_data.csv                          # Data transaksi bersih siap konsumsi dasbor
├── data/
│   ├── DATA_DICTIONARY.md                     # Kamus data lengkap, sumber sintetis, & keterbatasan
│   ├── RINCIAN_ANOMALI_DATASET.md             # Log 10 anomali pembukuan & alur cleaning
│   ├── dataset_faq_rag.csv                    # Dataset basis pengetahuan RAG untuk tim Gen-AI
│   ├── dataset_intent_classification.csv      # Dataset klasifikasi intent untuk tim Gen-AI
│   ├── dataset_transaksi_meubel_le_koyo.csv   # Data mentah awal (318 baris dengan anomali)
│   ├── dataset_transaksi_meubel_le_koyo.xlsx  # Versi spreadsheet data mentah
│   └── main_data.csv                          # Data bersih (300 transaksi tervalidasi)
├── docs/
│   ├── [Asah 2026] Project Brief - A26-CS019.docx  # Dokumen Project Brief tim A26-CS019
│   └── [Asah 2026] Checklist Tech Stack.xlsx       # Checklist progres tech stack Capstone
├── notebook.ipynb                             # Notebook utama analisis & pengolahan data
├── requirements.txt                           # Dependensi pustaka Python
├── url.txt                                    # Tautan deployment Streamlit Community Cloud
└── README.md                                  # Dokumentasi repositori tim
```

---

## 3. Rumusan 3 Pertanyaan Bisnis (Framework SMART)

1. **Pertanyaan 1 (Kategori & Produk Kontributor Omzet):**  
   *Kategori produk mebel apa saja yang menyumbangkan nilai omzet terbesar dan produk individual apa yang paling diminati selama periode transaksi Mei 2025 hingga Oktober 2026?*
   - **Hasil:** Kategori **Custom / Nempa** memimpin dengan Rp 610.600.000 (24,8%), diikuti Kursi Tamu (18,4%) dan Lemari Pakaian (15,8%).

2. **Pertanyaan 2 (Adopsi Pembayaran Tunai vs Sistem Tabung):**  
   *Berapa proporsi transaksi yang menggunakan skema cicilan tanpa bunga 'Sistem Tabung' dibandingkan Tunai/Transfer, dan bagaimana rekomendasi kuota amannya?*
   - **Hasil:** Sebanyak **28,0% (84 transaksi)** memanfaatkan Sistem Tabung. Direkomendasikan kuota maksimal **5–7 transaksi tabungan aktif per bulan** agar arus kas bahan baku kayu jati tetap aman.

3. **Pertanyaan 3 (Karakteristik Pembeli Luar Kota Jambi):**  
   *Bagaimana profil nilai belanja rata-rata (AOV) pembeli dari Luar Kota Jambi dibandingkan pembeli lokal, serta seberapa besar kebutuhan sistem konstruksi Knock-Down?*
   - **Hasil:** Pembeli luar daerah (**19,7% / 59 transaksi**) memiliki rata-rata belanja **Rp 7,99 Juta** (median **Rp 5,90 Juta**) dengan **20,3%** di antaranya menggunakan konstruksi **Knock-Down** untuk kemudahan pengiriman kargo.

---

## 4. Panduan Menjalankan Secara Lokal

### A. Membuka & Menjalankan Notebook (Lokal / Google Colab)
1. **Lokal:** Clone repositori ini lalu buka `notebook.ipynb` di VS Code atau Jupyter Lab (seluruh sel sudah dieksekusi dengan output & grafik tertanam).
2. **Google Colab:** Clone repositori ini lalu jalankan `%cd Data-Science-Meubel-Le-Koyo`, atau unggah `notebook.ipynb` dan `data/dataset_transaksi_meubel_le_koyo.csv` langsung ke `/content/` — notebook otomatis mendeteksi sumber data dan membuat folder output `dashboard/`.

### B. Menjalankan Dashboard Streamlit
1. Clone repositori dan buka terminal pada direktori root proyek (`Data-Science-Meubel-Le-Koyo/`).
2. Pasang dependensi:
   ```bash
   pip install -r requirements.txt
   ```
3. Jalankan aplikasi Streamlit:
   ```bash
   streamlit run dashboard/dashboard.py
   ```
   *Jika `streamlit` belum terdaftar di PATH:*
   ```bash
   python -m streamlit run dashboard/dashboard.py
   ```
4. Buka URL lokal di peramban: `http://localhost:8501`.

---

## 5. Panduan Penggunaan Data & Hasil Analisis untuk Tim Lain

Seluruh dataset disediakan dalam format **CSV (UTF-8, pemisah koma)** agar dapat langsung dikonsumsi tanpa praproses ulang yang rumit. Definisi lengkap setiap kolom, rentang nilai, dan keterbatasan data dapat dibaca pada [Kamus Data (`data/DATA_DICTIONARY.md`)](data/DATA_DICTIONARY.md).

### A. Untuk Tim Gen AI (Chatbot RAG & Klasifikasi Intent)
1. **Basis Pengetahuan RAG (`data/dataset_faq_rag.csv` — 20 baris)**
   - **Kolom utama:** `id_faq`, `topik`, `pertanyaan`, `jawaban`.
   - **Cara penggunaan:** Gunakan gabungan `topik`, `pertanyaan`, dan `jawaban` sebagai dokumen *chunk* untuk proses *embedding* ke *vector database* (ChromaDB/FAISS).
2. **Dataset Klasifikasi Intent (`data/dataset_intent_classification.csv` — 160 baris)**
   - **Kolom utama:** `text` (input pesan pengguna), `intent` (4 kelas seimbang: `tanya_produk`, `custom_order`, `sistem_tabung`, `out_of_scope`), dan `split` (`train` / `test`).
   - **Cara penggunaan:** Filter baris dengan `split == "train"` (128 baris) khusus untuk pelatihan model dan `split == "test"` (32 baris) khusus untuk evaluasi akhir agar tidak terjadi *data leakage*.
   - **Contoh pemuatan (Python):**
     ```python
     import pandas as pd

     df_faq = pd.read_csv("data/dataset_faq_rag.csv")
     df_intent = pd.read_csv("data/dataset_intent_classification.csv")
     train_df = df_intent[df_intent["split"] == "train"]
     test_df = df_intent[df_intent["split"] == "test"]
     ```

### B. Untuk Tim Full-Stack (Web Katalog & Panel Admin)
1. **Integrasi Dashboard Analitik (Streamlit)**
   - Pasang URL embed berikut pada elemen `<iframe>` di halaman analitik panel admin React:
     ```text
     [https://meuble-lekoyo-analytics.streamlit.app/?embed=true](https://meuble-lekoyo-analytics.streamlit.app/?embed=true)
     ```
   - Sertakan tombol tautan langsung menuju [Dashboard Streamlit Meubel Le' Koyo](https://meuble-lekoyo-analytics.streamlit.app) untuk dibuka di tab baru.
2. **Standar Data Transaksi & Ekspor Admin (`data/main_data.csv` — 300 baris)**
   - Jika panel admin mengekspor data transaksi dari database Neon agar bisa diunggah ke fitur **Perbarui Dataset** di Dashboard Streamlit, sertakan minimal 12 kolom wajib berikut: `id_transaksi`, `tanggal` (`YYYY-MM-DD`), `kategori_produk`, `nama_produk`, `bahan_kayu`, `sistem_konstruksi`, `jumlah_unit`, `harga_satuan`, `total_transaksi`, `metode_pembayaran`, `lokasi_pengiriman`, dan `kanal_penjualan`.
3. **Acuan Logika Bisnis & KPI dari Hasil Analisis**
   - Gunakan rumus KPI yang seragam pada kartu ringkasan admin (`Total Omzet`, `Unit Terjual`, `AOV`, `% Sistem Tabung`, dan `% Luar Kota Jambi`).
   - Terapkan indikator peringatan kuota maksimal **5–7 pesanan Sistem Tabung aktif/bulan** dan sorotan opsi konstruksi **Knock-Down** untuk pengiriman luar daerah sesuai rekomendasi analisis.

---

## 6. Rekonsiliasi Data (Data Integrity)

Untuk memastikan kepatuhan kriteria **MQ-DS-7**, berikut hasil pengecekan integritas data:
- **Total Baris Data Bersih:** 300 transaksi
- **Total Kuantitas Terjual:** 308 unit
- **Total Akumulasi Omzet:** **Rp 2.460.600.000**
- Seluruh angka pada dokumen `Project Brief (Bab 5)`, sel agregasi `notebook.ipynb`, dan kartu KPI pada `dashboard.py` memiliki nilai yang **100% konsisten tanpa selisih**.