# Rincian Anomali Dataset Transaksi Meubel Le' Koyo

**Berkas**: `dataset/dataset_transaksi_meubel_le_koyo.csv` & `dataset/dataset_transaksi_meubel_le_koyo.xlsx`
**Total Record**: 318 baris (300 transaksi dasar + 18 entri duplikat)
**Tujuan**: Menyimulasikan kondisi nyata pembukuan UMKM manual dan chat WhatsApp untuk evaluasi tahapan *Data Wrangling* & *Exploratory Data Analysis* (EDA) Data Science Specialist.

## Ringkasan Distribusi Anomali
| No | Kategori Anomali | Kolom Terdampak | Estimasi Jumlah Terinfeksi | Rationale Bisnis UMKM |
|---|---|---|---|---|
| 1 | Duplikasi Data | Seluruh baris (`id_transaksi`) | 18 baris | Pencatatan berulang (double input) saat rekap nota fisik ke spreadsheet. |
| 2 | Missing Value | `detail_wilayah` | 18 baris | Pembeli luar kota/dalam kota hanya menyebut 'Jambi' tanpa kecamatan/kabupaten. |
| 3 | Missing Value | `penempatan_ruangan` | 15 baris | Pembeli tidak menginformasikan lantai rumah saat pemesanan. |
| 4 | Missing Value | `lama_produksi_hari` | 14 baris | Barang stok toko yang langsung diambil pembeli tanpa dicatat durasinya. |
| 5 | Missing Value | `metode_pembayaran` | 10 baris | Pembeli belum mengonfirmasi metode bayar (tunai/transfer/tabungan). |
| 6 | Missing Value | `sistem_konstruksi` | 9 baris | Pesanan custom yang jenis rakitannya belum diputuskan tukang. |
| 7 | Missing Value | `dimensi` | 6 baris | Pesanan nempa custom ukuran kamar yang belum disurvei. |
| 8 | Inkonsistensi Kategori | `bahan_kayu`, `sistem_konstruksi`, `metode_pembayaran`, `lokasi_pengiriman`, `kanal_penjualan` | ~50+ baris | Variasi penulisan bebas oleh admin ('WA', 'Jati', 'Cash', 'Tabung', 'Luar Jambi', trailing spaces). |
| 9 | Outlier & Human Error Numerik | `harga_satuan`, `total_transaksi`, `jumlah_unit`, `lama_produksi_hari` | 15 baris | Typo kurang/lebih nol (Rp 180rb vs 1,8jt, Rp 58jt vs 5,8jt), format string 'Rp'/'koma', unit 0 dan -1, durasi negatif/999/teks. |
| 10 | Inkonsistensi Format Tanggal | `tanggal` | 5 baris | Campuran format `DD/MM/YYYY`, `DD-MM-YYYY`, `YYYY/MM/DD`, dan typo tahun 2029. |

## Log Rinci Anomali yang Disuntikkan

| No | Kategori | Kolom | Nilai / Kondisi Anomali | Dampak & Deskripsi Kesalahan | Panduan Penanganan Data Wrangling |
|---|---|---|---|---|---|
| 1 | Duplikasi Data | `Seluruh Baris / id_transaksi` | Duplikat transaksi TRX-2026-0190 | Baris transaksi tercatat dua kali akibat kesalahan pencatatan berulang (double input) di pembukuan manual. | Deduplikasi menggunakan df.drop_duplicates(subset=['id_transaksi']) atau verifikasi transaksi ganda. |
| 2 | Duplikasi Data | `Seluruh Baris / id_transaksi` | Duplikat transaksi TRX-2026-0119 | Baris transaksi tercatat dua kali akibat kesalahan pencatatan berulang (double input) di pembukuan manual. | Deduplikasi menggunakan df.drop_duplicates(subset=['id_transaksi']) atau verifikasi transaksi ganda. |
| 3 | Duplikasi Data | `Seluruh Baris / id_transaksi` | Duplikat transaksi TRX-2025-0033 | Baris transaksi tercatat dua kali akibat kesalahan pencatatan berulang (double input) di pembukuan manual. | Deduplikasi menggunakan df.drop_duplicates(subset=['id_transaksi']) atau verifikasi transaksi ganda. |
| 4 | Duplikasi Data | `Seluruh Baris / id_transaksi` | Duplikat transaksi TRX-2026-0179 | Baris transaksi tercatat dua kali akibat kesalahan pencatatan berulang (double input) di pembukuan manual. | Deduplikasi menggunakan df.drop_duplicates(subset=['id_transaksi']) atau verifikasi transaksi ganda. |
| 5 | Duplikasi Data | `Seluruh Baris / id_transaksi` | Duplikat transaksi TRX-2026-0268 | Baris transaksi tercatat dua kali akibat kesalahan pencatatan berulang (double input) di pembukuan manual. | Deduplikasi menggunakan df.drop_duplicates(subset=['id_transaksi']) atau verifikasi transaksi ganda. |
| 6 | Duplikasi Data | `Seluruh Baris / id_transaksi` | Duplikat transaksi TRX-2026-0276 | Baris transaksi tercatat dua kali akibat kesalahan pencatatan berulang (double input) di pembukuan manual. | Deduplikasi menggunakan df.drop_duplicates(subset=['id_transaksi']) atau verifikasi transaksi ganda. |
| 7 | Duplikasi Data | `Seluruh Baris / id_transaksi` | Duplikat transaksi TRX-2026-0251 | Baris transaksi tercatat dua kali akibat kesalahan pencatatan berulang (double input) di pembukuan manual. | Deduplikasi menggunakan df.drop_duplicates(subset=['id_transaksi']) atau verifikasi transaksi ganda. |
| 8 | Duplikasi Data | `Seluruh Baris / id_transaksi` | Duplikat transaksi TRX-2026-0235 | Baris transaksi tercatat dua kali akibat kesalahan pencatatan berulang (double input) di pembukuan manual. | Deduplikasi menggunakan df.drop_duplicates(subset=['id_transaksi']) atau verifikasi transaksi ganda. |
| 9 | Duplikasi Data | `Seluruh Baris / id_transaksi` | Duplikat transaksi TRX-2026-0287 | Baris transaksi tercatat dua kali akibat kesalahan pencatatan berulang (double input) di pembukuan manual. | Deduplikasi menggunakan df.drop_duplicates(subset=['id_transaksi']) atau verifikasi transaksi ganda. |
| 10 | Duplikasi Data | `Seluruh Baris / id_transaksi` | Duplikat transaksi TRX-2025-0004 | Baris transaksi tercatat dua kali akibat kesalahan pencatatan berulang (double input) di pembukuan manual. | Deduplikasi menggunakan df.drop_duplicates(subset=['id_transaksi']) atau verifikasi transaksi ganda. |
| 11 | Duplikasi Data | `Seluruh Baris / id_transaksi` | Duplikat transaksi TRX-2026-0150 | Baris transaksi tercatat dua kali akibat kesalahan pencatatan berulang (double input) di pembukuan manual. | Deduplikasi menggunakan df.drop_duplicates(subset=['id_transaksi']) atau verifikasi transaksi ganda. |
| 12 | Duplikasi Data | `Seluruh Baris / id_transaksi` | Duplikat transaksi TRX-2025-0080 | Baris transaksi tercatat dua kali akibat kesalahan pencatatan berulang (double input) di pembukuan manual. | Deduplikasi menggunakan df.drop_duplicates(subset=['id_transaksi']) atau verifikasi transaksi ganda. |
| 13 | Duplikasi Data | `Seluruh Baris / id_transaksi` | Duplikat transaksi TRX-2025-0016 | Baris transaksi tercatat dua kali akibat kesalahan pencatatan berulang (double input) di pembukuan manual. | Deduplikasi menggunakan df.drop_duplicates(subset=['id_transaksi']) atau verifikasi transaksi ganda. |
| 14 | Duplikasi Data | `Seluruh Baris / id_transaksi` | Duplikat transaksi TRX-2026-0137 | Baris transaksi tercatat dua kali akibat kesalahan pencatatan berulang (double input) di pembukuan manual. | Deduplikasi menggunakan df.drop_duplicates(subset=['id_transaksi']) atau verifikasi transaksi ganda. |
| 15 | Duplikasi Data | `Seluruh Baris / id_transaksi` | Duplikat transaksi TRX-2026-0172 | Baris transaksi tercatat dua kali akibat kesalahan pencatatan berulang (double input) di pembukuan manual. | Deduplikasi menggunakan df.drop_duplicates(subset=['id_transaksi']) atau verifikasi transaksi ganda. |
| 16 | Duplikasi Data | `Seluruh Baris / id_transaksi` | Duplikat transaksi TRX-2025-0013 | Baris transaksi tercatat dua kali akibat kesalahan pencatatan berulang (double input) di pembukuan manual. | Deduplikasi menggunakan df.drop_duplicates(subset=['id_transaksi']) atau verifikasi transaksi ganda. |
| 17 | Duplikasi Data | `Seluruh Baris / id_transaksi` | Duplikat transaksi TRX-2026-0244 | Baris transaksi tercatat dua kali akibat kesalahan pencatatan berulang (double input) di pembukuan manual. | Deduplikasi menggunakan df.drop_duplicates(subset=['id_transaksi']) atau verifikasi transaksi ganda. |
| 18 | Duplikasi Data | `Seluruh Baris / id_transaksi` | Duplikat transaksi TRX-2026-0142 | Baris transaksi tercatat dua kali akibat kesalahan pencatatan berulang (double input) di pembukuan manual. | Deduplikasi menggunakan df.drop_duplicates(subset=['id_transaksi']) atau verifikasi transaksi ganda. |
| 19 | Missing Value (Nilai Hilang) | `detail_wilayah` | 18 baris bernilai NaN / Kosong | Petugas toko tidak mencatat nilai detail_wilayah karena pelanggan tidak memberikan informasi lengkap saat pemesanan. | Imputasi berbasis konteks: modus untuk kategorikal, median untuk numerik, atau inferensi relasional (misal dimensi/sistem konstruksi dari nama produk). |
| 20 | Missing Value (Nilai Hilang) | `penempatan_ruangan` | 15 baris bernilai NaN / Kosong | Petugas toko tidak mencatat nilai penempatan_ruangan karena pelanggan tidak memberikan informasi lengkap saat pemesanan. | Imputasi berbasis konteks: modus untuk kategorikal, median untuk numerik, atau inferensi relasional (misal dimensi/sistem konstruksi dari nama produk). |
| 21 | Missing Value (Nilai Hilang) | `lama_produksi_hari` | 14 baris bernilai NaN / Kosong | Petugas toko tidak mencatat nilai lama_produksi_hari karena pelanggan tidak memberikan informasi lengkap saat pemesanan. | Imputasi berbasis konteks: modus untuk kategorikal, median untuk numerik, atau inferensi relasional (misal dimensi/sistem konstruksi dari nama produk). |
| 22 | Missing Value (Nilai Hilang) | `metode_pembayaran` | 10 baris bernilai NaN / Kosong | Petugas toko tidak mencatat nilai metode_pembayaran karena pelanggan tidak memberikan informasi lengkap saat pemesanan. | Imputasi berbasis konteks: modus untuk kategorikal, median untuk numerik, atau inferensi relasional (misal dimensi/sistem konstruksi dari nama produk). |
| 23 | Missing Value (Nilai Hilang) | `sistem_konstruksi` | 9 baris bernilai NaN / Kosong | Petugas toko tidak mencatat nilai sistem_konstruksi karena pelanggan tidak memberikan informasi lengkap saat pemesanan. | Imputasi berbasis konteks: modus untuk kategorikal, median untuk numerik, atau inferensi relasional (misal dimensi/sistem konstruksi dari nama produk). |
| 24 | Missing Value (Nilai Hilang) | `dimensi` | 6 baris bernilai NaN / Kosong | Petugas toko tidak mencatat nilai dimensi karena pelanggan tidak memberikan informasi lengkap saat pemesanan. | Imputasi berbasis konteks: modus untuk kategorikal, median untuk numerik, atau inferensi relasional (misal dimensi/sistem konstruksi dari nama produk). |
| 25 | Inkonsistensi Teks & Typo | `bahan_kayu` | Variasi ejaan non-standar & trailing spaces (73 baris) | Penginputan teks dengan huruf kecil, singkatan, variasi istilah ('WA', 'Jati', 'Cash', dsb), dan spasi di ujung string. | Pembersihan teks: .str.strip(), .str.title() / .str.upper(), serta mapping dictionary sinonim ke kategori kanonikal. |
| 26 | Inkonsistensi Teks & Typo | `sistem_konstruksi` | Variasi ejaan non-standar & trailing spaces (79 baris) | Penginputan teks dengan huruf kecil, singkatan, variasi istilah ('WA', 'Jati', 'Cash', dsb), dan spasi di ujung string. | Pembersihan teks: .str.strip(), .str.title() / .str.upper(), serta mapping dictionary sinonim ke kategori kanonikal. |
| 27 | Inkonsistensi Teks & Typo | `metode_pembayaran` | Variasi ejaan non-standar & trailing spaces (66 baris) | Penginputan teks dengan huruf kecil, singkatan, variasi istilah ('WA', 'Jati', 'Cash', dsb), dan spasi di ujung string. | Pembersihan teks: .str.strip(), .str.title() / .str.upper(), serta mapping dictionary sinonim ke kategori kanonikal. |
| 28 | Inkonsistensi Teks & Typo | `lokasi_pengiriman` | Variasi ejaan non-standar & trailing spaces (48 baris) | Penginputan teks dengan huruf kecil, singkatan, variasi istilah ('WA', 'Jati', 'Cash', dsb), dan spasi di ujung string. | Pembersihan teks: .str.strip(), .str.title() / .str.upper(), serta mapping dictionary sinonim ke kategori kanonikal. |
| 29 | Inkonsistensi Teks & Typo | `kanal_penjualan` | Variasi ejaan non-standar & trailing spaces (51 baris) | Penginputan teks dengan huruf kecil, singkatan, variasi istilah ('WA', 'Jati', 'Cash', dsb), dan spasi di ujung string. | Pembersihan teks: .str.strip(), .str.title() / .str.upper(), serta mapping dictionary sinonim ke kategori kanonikal. |
| 30 | Human Error Numerik & Outlier | `harga_satuan` | Baris 14: 180000 | Harga Rp 180.000 (kurang angka 0, seharusnya Rp 1.800.000 untuk meja kerja biro). | Pembersihan string regex (buang 'Rp', titik, koma), konversi tipe data ke int64/float64, penanganan nilai <= 0, pemfilteran IQR/domain outlier, dan rekonsiliasi total = harga_satuan * jumlah_unit. |
| 31 | Human Error Numerik & Outlier | `total_transaksi` | Baris 14: 180000 | Total Rp 180.000 (mengikuti harga satuan yang salah ketik). | Pembersihan string regex (buang 'Rp', titik, koma), konversi tipe data ke int64/float64, penanganan nilai <= 0, pemfilteran IQR/domain outlier, dan rekonsiliasi total = harga_satuan * jumlah_unit. |
| 32 | Human Error Numerik & Outlier | `harga_satuan` | Baris 78: 150000 | Harga Rp 150.000 (kurang angka 0, seharusnya Rp 1.500.000 untuk kursi teras). | Pembersihan string regex (buang 'Rp', titik, koma), konversi tipe data ke int64/float64, penanganan nilai <= 0, pemfilteran IQR/domain outlier, dan rekonsiliasi total = harga_satuan * jumlah_unit. |
| 33 | Human Error Numerik & Outlier | `total_transaksi` | Baris 78: 150000 | Total Rp 150.000. | Pembersihan string regex (buang 'Rp', titik, koma), konversi tipe data ke int64/float64, penanganan nilai <= 0, pemfilteran IQR/domain outlier, dan rekonsiliasi total = harga_satuan * jumlah_unit. |
| 34 | Human Error Numerik & Outlier | `harga_satuan` | Baris 42: 58000000 | Harga Rp 58.000.000 (kelebihan angka 0, seharusnya Rp 5.800.000 untuk lemari 3 pintu). | Pembersihan string regex (buang 'Rp', titik, koma), konversi tipe data ke int64/float64, penanganan nilai <= 0, pemfilteran IQR/domain outlier, dan rekonsiliasi total = harga_satuan * jumlah_unit. |
| 35 | Human Error Numerik & Outlier | `total_transaksi` | Baris 42: 58000000 | Total Rp 58.000.000. | Pembersihan string regex (buang 'Rp', titik, koma), konversi tipe data ke int64/float64, penanganan nilai <= 0, pemfilteran IQR/domain outlier, dan rekonsiliasi total = harga_satuan * jumlah_unit. |
| 36 | Human Error Numerik & Outlier | `harga_satuan` | Baris 27: Rp 5.700.000 | Format teks 'Rp 5.700.000' tercampur dalam kolom numerik. | Pembersihan string regex (buang 'Rp', titik, koma), konversi tipe data ke int64/float64, penanganan nilai <= 0, pemfilteran IQR/domain outlier, dan rekonsiliasi total = harga_satuan * jumlah_unit. |
| 37 | Human Error Numerik & Outlier | `total_transaksi` | Baris 27: Rp 5.700.000 | Format teks 'Rp 5.700.000'. | Pembersihan string regex (buang 'Rp', titik, koma), konversi tipe data ke int64/float64, penanganan nilai <= 0, pemfilteran IQR/domain outlier, dan rekonsiliasi total = harga_satuan * jumlah_unit. |
| 38 | Human Error Numerik & Outlier | `harga_satuan` | Baris 93: 4,800,000 | Format teks '4,800,000' dengan koma pemisah ribuan gaya US. | Pembersihan string regex (buang 'Rp', titik, koma), konversi tipe data ke int64/float64, penanganan nilai <= 0, pemfilteran IQR/domain outlier, dan rekonsiliasi total = harga_satuan * jumlah_unit. |
| 39 | Human Error Numerik & Outlier | `total_transaksi` | Baris 93: 4,800,000 | Format teks '4,800,000'. | Pembersihan string regex (buang 'Rp', titik, koma), konversi tipe data ke int64/float64, penanganan nilai <= 0, pemfilteran IQR/domain outlier, dan rekonsiliasi total = harga_satuan * jumlah_unit. |
| 40 | Human Error Numerik & Outlier | `harga_satuan` | Baris 140: Rp 11.200.000 | Format teks 'Rp 11.200.000'. | Pembersihan string regex (buang 'Rp', titik, koma), konversi tipe data ke int64/float64, penanganan nilai <= 0, pemfilteran IQR/domain outlier, dan rekonsiliasi total = harga_satuan * jumlah_unit. |
| 41 | Human Error Numerik & Outlier | `total_transaksi` | Baris 140: Rp 11.200.000 | Format teks 'Rp 11.200.000'. | Pembersihan string regex (buang 'Rp', titik, koma), konversi tipe data ke int64/float64, penanganan nilai <= 0, pemfilteran IQR/domain outlier, dan rekonsiliasi total = harga_satuan * jumlah_unit. |
| 42 | Human Error Numerik & Outlier | `jumlah_unit` | Baris 115: 0 | Jumlah unit bernilai 0 (kesalahan transaksi batal/retur yang tidak dihapus). | Pembersihan string regex (buang 'Rp', titik, koma), konversi tipe data ke int64/float64, penanganan nilai <= 0, pemfilteran IQR/domain outlier, dan rekonsiliasi total = harga_satuan * jumlah_unit. |
| 43 | Human Error Numerik & Outlier | `jumlah_unit` | Baris 185: -1 | Jumlah unit bernilai -1 (kesalahan pencatatan retur fisik barang). | Pembersihan string regex (buang 'Rp', titik, koma), konversi tipe data ke int64/float64, penanganan nilai <= 0, pemfilteran IQR/domain outlier, dan rekonsiliasi total = harga_satuan * jumlah_unit. |
| 44 | Human Error Numerik & Outlier | `lama_produksi_hari` | Baris 55: -5 | Hari produksi bernilai negatif -5. | Pembersihan string regex (buang 'Rp', titik, koma), konversi tipe data ke int64/float64, penanganan nilai <= 0, pemfilteran IQR/domain outlier, dan rekonsiliasi total = harga_satuan * jumlah_unit. |
| 45 | Human Error Numerik & Outlier | `lama_produksi_hari` | Baris 162: 999 | Hari produksi bernilai 999 (placeholder default form atau salah ketik ekstrem). | Pembersihan string regex (buang 'Rp', titik, koma), konversi tipe data ke int64/float64, penanganan nilai <= 0, pemfilteran IQR/domain outlier, dan rekonsiliasi total = harga_satuan * jumlah_unit. |
| 46 | Human Error Numerik & Outlier | `lama_produksi_hari` | Baris 230: 3 hari | Teks string '3 hari' tercampur dalam kolom durasi hari numerik. | Pembersihan string regex (buang 'Rp', titik, koma), konversi tipe data ke int64/float64, penanganan nilai <= 0, pemfilteran IQR/domain outlier, dan rekonsiliasi total = harga_satuan * jumlah_unit. |
| 47 | Human Error Numerik & Outlier | `lama_produksi_hari` | Baris 280: 2 minggu | Teks string '2 minggu' tercampur dalam kolom durasi hari numerik. | Pembersihan string regex (buang 'Rp', titik, koma), konversi tipe data ke int64/float64, penanganan nilai <= 0, pemfilteran IQR/domain outlier, dan rekonsiliasi total = harga_satuan * jumlah_unit. |
| 48 | Human Error Numerik & Outlier | `jumlah_unit` | Baris 105: 2 | Kuantitas 2 unit. | Pembersihan string regex (buang 'Rp', titik, koma), konversi tipe data ke int64/float64, penanganan nilai <= 0, pemfilteran IQR/domain outlier, dan rekonsiliasi total = harga_satuan * jumlah_unit. |
| 49 | Human Error Numerik & Outlier | `harga_satuan` | Baris 105: 2400000 | Harga satuan Rp 2.400.000. | Pembersihan string regex (buang 'Rp', titik, koma), konversi tipe data ke int64/float64, penanganan nilai <= 0, pemfilteran IQR/domain outlier, dan rekonsiliasi total = harga_satuan * jumlah_unit. |
| 50 | Human Error Numerik & Outlier | `total_transaksi` | Baris 105: 2400000 | Total transaksi Rp 2.400.000 (seharusnya Rp 4.800.000, operator lupa mengalikan kuantitas). | Pembersihan string regex (buang 'Rp', titik, koma), konversi tipe data ke int64/float64, penanganan nilai <= 0, pemfilteran IQR/domain outlier, dan rekonsiliasi total = harga_satuan * jumlah_unit. |
| 51 | Inkonsistensi Format Tanggal | `tanggal` | Baris 18: 15/07/2025 | Format tanggal DD/MM/YYYY. | Standardisasi datetime menggunakan pd.to_datetime(col, format='mixed') dan pembersihan filter tahun wajar (2025-2026). |
| 52 | Inkonsistensi Format Tanggal | `tanggal` | Baris 63: 20-08-2025 | Format tanggal DD-MM-YYYY. | Standardisasi datetime menggunakan pd.to_datetime(col, format='mixed') dan pembersihan filter tahun wajar (2025-2026). |
| 53 | Inkonsistensi Format Tanggal | `tanggal` | Baris 132: 2025/11/04 | Format tanggal YYYY/MM/DD dengan garis miring. | Standardisasi datetime menggunakan pd.to_datetime(col, format='mixed') dan pembersihan filter tahun wajar (2025-2026). |
| 54 | Inkonsistensi Format Tanggal | `tanggal` | Baris 195: 2029-05-15 | Typo tahun masa depan 2029 (seharusnya tahun 2025/2026). | Standardisasi datetime menggunakan pd.to_datetime(col, format='mixed') dan pembersihan filter tahun wajar (2025-2026). |
| 55 | Inkonsistensi Format Tanggal | `tanggal` | Baris 255: 05/12/2025 | Format tanggal DD/MM/YYYY. | Standardisasi datetime menggunakan pd.to_datetime(col, format='mixed') dan pembersihan filter tahun wajar (2025-2026). |

## Alur Pipeline Pembersihan Data (Panduan Data Scientist)

Berikut adalah tahapan yang wajib dijalankan pada Jupyter Notebook Data Science (`data_cleaning.ipynb`):
1. **Deduplikasi**:
   ```python
   df = df.drop_duplicates(subset=['id_transaksi'], keep='first')
   ```
2. **Standardisasi Format Tanggal**:
   ```python
   df['tanggal'] = pd.to_datetime(df['tanggal'], format='mixed')
   # Perbaiki typo tahun > 2026
   df.loc[df['tanggal'].dt.year > 2026, 'tanggal'] -= pd.DateOffset(years=4)
   ```
3. **Pembersihan Inkonsistensi Teks**:
   - Lakukan `.str.strip()` pada seluruh kolom objek/kategorikal.
   - Gunakan pemetaan dictionary untuk standarisasi:
     - `bahan_kayu` -> `{'kayu jati': 'Kayu Jati Jepara', 'Jati': 'Kayu Jati Jepara', 'Mahoni': 'Kayu Mahoni Jepara', ...}`
     - `sistem_konstruksi` -> `{'Knock Down': 'Knock-Down (Bongkar Pasang Baut Penuh)', 'knockdown': 'Knock-Down (Bongkar Pasang Baut Penuh)', 'Paten': 'Paten (Lem & Baut)', ...}`
     - `metode_pembayaran` -> `{'Cash': 'Tunai / Transfer Bank', 'Tunai': 'Tunai / Transfer Bank', 'Transfer': 'Tunai / Transfer Bank', 'Tabungan': 'Sistem Tabung', ...}`
     - `lokasi_pengiriman` -> `{'Luar Jambi': 'Luar Kota Jambi', 'luar kota jambi': 'Luar Kota Jambi', ...}`
     - `kanal_penjualan` -> `{'WA': 'WhatsApp Toko', 'whatsapp': 'WhatsApp Toko', 'Offline': 'Toko Offline', ...}`
4. **Pembersihan & Rekonsiliasi Numerik**:
   - Bersihkan teks `Rp`, titik, koma pada `harga_satuan`, `total_transaksi`, dan `lama_produksi_hari`.
   - Ubah tipe data ke `float64` / `int64`.
   - Filter atau perbaiki kuantitas non-positif (`jumlah_unit <= 0` di-drop atau diimputasi `1`).
   - Perbaiki typo harga satuan ekstrem (misal meja biro < 500.000 dikalikan 10; lemari > 50.000.000 dibagi 10).
   - Rekonsiliasi perkalian: `df['total_transaksi'] = df['harga_satuan'] * df['jumlah_unit']`.
   - Durasi hari produksi negatif atau 999 diimputasi dengan median durasi per kategori produk.
5. **Imputasi Nilai Hilang (Missing Values)**:
   - `detail_wilayah`: Imputasi dengan `'Wilayah Belum Teridentifikasi'` atau modus wilayah per lokasi pengiriman.
   - `penempatan_ruangan`: Imputasi dengan modus `'Lantai 1'`.
   - `sistem_konstruksi`: Inferensi dari aturan produk (Lemari 4 Pintu & Furniture Custom besar = Knock-Down; barang standar lantai 1 = Paten).
   - `metode_pembayaran`: Imputasi modus `'Tunai / Transfer Bank'`.
   - `lama_produksi_hari`: Imputasi median berdasarkan `kategori_produk` atau `jenis_pesanan`.
