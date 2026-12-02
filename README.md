# Submission Capstone - Data Science Specialist
## Proyek: Meubel Le' Koyo Sales Analytics & Dashboard

Berkas ini merupakan satu bundel repositori penyerahan (*submission*) resmi spesialisasi **Data Science** untuk program **Asah 2026 / Dicoding Capstone** pada mitra UMKM **Meubel Le' Koyo** (Kota Jambi).

> **Catatan Dataset:** Dataset transaksi dan pendukung (`dataset_transaksi_meubel_le_koyo.csv`, `dataset_faq_rag.csv`, dan `dataset_intent_classification.csv`) merupakan **data sintetis (simulasi)** yang dibuat khusus untuk keperluan studi kasus, analisis, dan pengujian sistem pada Capstone Project Meuble Le'Koyo — bukan data transaksi riil perusahaan.
---

## 📌 1. Pemetaan Pemenuhan Checklist Wajib (Main Quest) & Side Quest

Seluruh kriteria penilaian pada dokumen `[Asah 2026] Checklist Tech Stack.xlsx` telah dipenuhi secara terstruktur melalui berkas-berkas di dalam folder ini:

| Kode Kriteria | Butir Checklist Wajib (Main Quest) | Lokasi Berkas & Bukti Pengerjaan |
|:---|:---|:---|
| **MQ-DS-1** | Mengidentifikasi & menganalisis masalah UMKM serta menjelaskan peran data dalam solusi | • `docs/[Asah 2026] Project Brief - A26-CS019.docx` (Bab 1, 2, 5)<br>• `notebook.ipynb` (Bab 1: Business Understanding)<br>• `README.md` (Bagian Latar Belakang) |
| **MQ-DS-2** | Merumuskan pertanyaan bisnis SMART (Specific, Measurable, Actionable, Relevant, Time-bound) | • `notebook.ipynb` (Sel Markdown Bab 1.2)<br>• 3 Pertanyaan: Kategori Kontributor Omzet, Adopsi Sistem Tabung, & Preferensi Pembeli Luar Daerah |
| **MQ-DS-3** | Melakukan seluruh tahapan pengolahan data (*Data Wrangling*: Gathering, Assessing, Cleaning) | • `notebook.ipynb` (Sel 5–18): Menangani 10 kategori anomali (duplikasi 18 baris, missing values, string currency, outlier, durasi negatif, relasi matematika total transaksi)<br>• `data/RINCIAN_ANOMALI_DATASET.md` |
| **MQ-DS-4** | Mengolah dan menganalisis data untuk menjawab pertanyaan bisnis disertai proses & visualisasi | • `notebook.ipynb` (Sel 19–30): EDA univariat & bivariat, visualisasi bar horizontal omzet, donut chart proporsi tabung vs tunai, grouped bar AOV luar vs dalam kota |
| **MQ-DS-5** | Menyajikan temuan dan rekomendasi bisnis yang mudah dipahami dan relevan | • `notebook.ipynb` (Sel 31–33: Kesimpulan & Rekomendasi Aksi)<br>• `docs/[Asah 2026] Project Brief - A26-CS019.docx` (Bab 5.1 & 5.2) |
| **MQ-DS-6** | Menyediakan data/hasil analisis untuk anggota tim lain (Full-Stack & Gen-AI) dengan penjelasan | • `data/main_data.csv`: Data transaksi bersih (300 baris) untuk dasbor dan katalog<br>• `data/dataset_intent_classification.csv`: Dataset latih klasifikasi intent untuk tim Gen-AI<br>• `data/dataset_faq_rag.csv`: Pasangan Q&A untuk sistem RAG Gen-AI<br>• `data/RINCIAN_ANOMALI_DATASET.md`: Panduan anomali & kamus data |
| **MQ-DS-7** | Memeriksa ketepatan data (*Data Reconciliation*) sebelum digunakan dalam solusi akhir | • Seluruh metrik agregasi terbukti 100% identik di Notebook, Project Brief, dan Dashboard Streamlit: **300 transaksi**, **308 unit**, **Total Omzet Rp 2.460.600.000** |
| **Side Quest** | Dasbor interaktif visualisasi bisnis berbasis Streamlit | • `dashboard/dashboard.py` (Multi-filter tanggal, kota, metode bayar, kategori; metrik KPI; tab analisis interaktif; ekspor CSV)<br>• `url.txt`: Tautan deployment live Streamlit |

---

## 📁 2. Struktur Direktori Berkas

```text
submission/
├── dashboard/
│   ├── dashboard.py                   # [Side Quest] Kode aplikasi Streamlit interaktif
│   └── main_data.csv                  # Data transaksi bersih siap konsumsi dasbor
├── data/
│   ├── dataset_transaksi_meubel_le_koyo.csv   # Data kotor awal (318 baris anomali)
│   ├── dataset_transaksi_meubel_le_koyo.xlsx  # Versi spreadsheet data awal
│   ├── main_data.csv                          # Data bersih (300 transaksi tervalidasi)
│   ├── dataset_intent_classification.csv      # Data penunjang untuk tim Gen-AI
│   ├── dataset_faq_rag.csv                    # Data basis pengetahuan RAG untuk tim Gen-AI
│   └── RINCIAN_ANOMALI_DATASET.md             # Kamus data & log 10 anomali pembukuan
├── docs/
│   ├── [Asah 2026] Project Brief - A26-CS019.docx  # Dokumen Project Brief resmi Capstone
│   └── [Asah 2026] Checklist Tech Stack.xlsx        # Rubrik penilaian tech stack Capstone
├── notebook.ipynb                     # [Master] Notebook utama standar Dicoding (pre-executed)
├── requirements.txt                   # Dependensi pustaka Python
├── url.txt                            # Tautan deployment Streamlit Community Cloud
└── README.md                          # Panduan dan dokumentasi resmi
```

---

## 🎯 3. Rumusan 3 Pertanyaan Bisnis (Framework SMART)

1. **Pertanyaan 1 (Kategori & Produk Kontributor Omzet):**  
   *Kategori produk mebel apa saja yang menyumbangkan nilai omzet terbesar dan produk individual apa yang paling diminati selama periode transaksi Mei 2025 hingga Oktober 2026?*
   - **Hasil**: Kategori **Custom / Nempa** memimpin dengan Rp 610.600.000 (24,8%), diikuti Kursi Tamu (18,4%) dan Lemari Pakaian (15,8%).

2. **Pertanyaan 2 (Adopsi Pembayaran Tunai vs Sistem Tabung):**  
   *Berapa proporsi transaksi yang menggunakan skema cicilan tanpa bunga 'Sistem Tabung' dibandingkan Tunai/Transfer, dan bagaimana rekomendasi kuota amannya?*
   - **Hasil**: Sebanyak **28,0% (84 transaksi)** memanfaatkan Sistem Tabung. Direkomendasikan kuota maksimal **5–7 transaksi tabungan aktif per bulan** agar arus kas bahan baku kayu jati tetap aman.

3. **Pertanyaan 3 (Karakteristik Pembeli Luar Kota Jambi):**  
   *Bagaimana profil nilai belanja rata-rata (AOV) pembeli dari Luar Kota Jambi dibandingkan pembeli lokal, serta seberapa besar kebutuhan sistem konstruksi Knock-Down?*
   - **Hasil**: Pembeli luar daerah (**19,7% / 59 transaksi**) memiliki rata-rata belanja **Rp 7,99 Juta** (median **Rp 5,90 Juta**) dengan **20,3%** di antaranya menggunakan konstruksi **Knock-Down** untuk kemudahan pengiriman kargo.

---

## 🚀 4. Panduan Menjalankan Secara Lokal

### A. Membuka & Menjalankan Master Notebook (Lokal / Google Colab)
1. **Lokal**: Buka `notebook.ipynb` di VS Code atau Jupyter Lab (seluruh sel sudah dieksekusi dengan output & grafik tertanam).
2. **Google Colab**: Clone repositori ini lalu `%cd <nama-repo>`, atau unggah `notebook.ipynb` dan `data/dataset_transaksi_meubel_le_koyo.csv` langsung ke `/content/` — notebook otomatis mendeteksi sumber data dan membuat folder output `dashboard/`.

### B. Menjalankan Dashboard Streamlit
1. Buka terminal pada folder `submission/`.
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

## 📈 5. Rekonsiliasi Data (Data Integrity)
Untuk memastikan kepatuhan kriteria **MQ-DS-7**, berikut hasil pengecekan integritas data:
- **Total Baris Data Bersih**: 300 transaksi
- **Total Kuantitas Terjual**: 308 unit
- **Total Akumulasi Omzet**: **Rp 2.460.600.000**
- Seluruh angka pada dokumen `Project Brief (Bab 5)`, sel agregasi `notebook.ipynb`, dan KPI tile pada `dashboard.py` memiliki nilai yang **100% konsisten tanpa selisih**.
