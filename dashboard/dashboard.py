import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

# 1. Konfigurasi Halaman Streamlit
st.set_page_config(
    page_title="Meubel Le' Koyo - Business Analytics Dashboard",
    page_icon="🪵",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Styling matplotlib
plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['axes.spines.top'] = False
plt.rcParams['axes.spines.right'] = False

# 2. Load Data dengan Caching
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "main_data.csv")

@st.cache_data(ttl=3600)
def load_data():
    df = pd.read_csv(DATA_PATH)
    df["tanggal"] = pd.to_datetime(df["tanggal"])
    df["bulan_tahun"] = df["tanggal"].dt.to_period("M").astype(str)
    return df

try:
    df_raw = load_data()
except Exception as e:
    st.error(f"Gagal memuat dataset: {e}")
    st.stop()

# 3. Sidebar Filters
st.sidebar.image("https://img.icons8.com/color/96/wood.png", width=70)
st.sidebar.title("Filter Analisis")
st.sidebar.caption("Sesuaikan parameter data untuk memperbarui metrik secara dinamis.")

# Filter Rentang Tanggal
min_date = df_raw["tanggal"].min().date()
max_date = df_raw["tanggal"].max().date()

date_range = st.sidebar.date_input(
    "Rentang Tanggal Transaksi",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date

# Filter Wilayah Pengiriman
all_locations = df_raw["lokasi_pengiriman"].dropna().unique().tolist()
selected_locations = st.sidebar.multiselect(
    "Wilayah Pengiriman",
    options=all_locations,
    default=all_locations
)

# Filter Metode Pembayaran
all_payments = df_raw["metode_pembayaran"].dropna().unique().tolist()
selected_payments = st.sidebar.multiselect(
    "Metode Pembayaran",
    options=all_payments,
    default=all_payments
)

# Filter Kategori Produk
all_categories = sorted(df_raw["kategori_produk"].dropna().unique().tolist())
selected_categories = st.sidebar.multiselect(
    "Kategori Produk",
    options=all_categories,
    default=all_categories
)

# Filter Dataset
filtered_df = df_raw[
    (df_raw["tanggal"].dt.date >= start_date) &
    (df_raw["tanggal"].dt.date <= end_date) &
    (df_raw["lokasi_pengiriman"].isin(selected_locations)) &
    (df_raw["metode_pembayaran"].isin(selected_payments)) &
    (df_raw["kategori_produk"].isin(selected_categories))
]

# 4. Header & Deskripsi
st.title("🪵 Meubel Le' Koyo - Business & Sales Analytics Dashboard")
st.markdown(
    "Dasbor analitik interaktif ini menyajikan evaluasi kinerja penjualan, adopsi skema cicilan **Sistem Tabung**, "
    "serta karakteristik pembeli **Luar Kota Jambi** dari usaha manufaktur furnitur kayu jati Jepara **Meubel Le' Koyo** (Kota Jambi)."
)

if filtered_df.empty:
    st.warning("⚠️ Tidak ada transaksi yang sesuai dengan kombinasi filter yang dipilih. Silakan ubah filter pada sidebar.")
    st.stop()

# 5. Key Performance Indicators (KPIs)
total_omzet = filtered_df["total_transaksi"].sum()
total_unit = filtered_df["jumlah_unit"].sum()
total_trx = len(filtered_df)
avg_aov = filtered_df["total_transaksi"].mean()

total_luar = len(filtered_df[filtered_df["lokasi_pengiriman"] == "Luar Kota Jambi"])
pct_luar = (total_luar / total_trx * 100) if total_trx > 0 else 0

total_tabung = len(filtered_df[filtered_df["metode_pembayaran"] == "Sistem Tabung"])
pct_tabung = (total_tabung / total_trx * 100) if total_trx > 0 else 0

kpi1, kpi2, kpi3, kpi4 = st.columns(4)
kpi1.metric("Total Nilai Omzet", f"Rp {total_omzet:,.0f}".replace(",", "."))
kpi2.metric("Total Unit Terjual", f"{total_unit:,} unit", f"{total_trx} transaksi")
kpi3.metric("Rata-rata Order (AOV)", f"Rp {avg_aov:,.0f}".replace(",", "."))
kpi4.metric("Pelanggan Luar Jambi", f"{pct_luar:.1f}%", f"{total_luar} pesanan")

st.divider()

# 6. Tab Visualisasi & Eksplorasi
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 1. Kategori & Produk Terlaris",
    "💳 2. Tunai vs Sistem Tabung",
    "🚚 3. Karakteristik Luar Daerah",
    "📋 4. Tabel Data Transaksi"
])

# === TAB 1: KATEGORI & PRODUK TERLARIS ===
with tab1:
    st.subheader("Pertanyaan Bisnis 1: Kontribusi Omzet per Kategori & Produk")
    col1, col2 = st.columns([3, 2])

    with col1:
        cat_summary = filtered_df.groupby("kategori_produk").agg(
            omzet=("total_transaksi", "sum"),
            unit=("jumlah_unit", "sum")
        ).reset_index().sort_values(by="omzet", ascending=True)

        fig, ax = plt.subplots(figsize=(8, 5))
        omzet_m = cat_summary["omzet"] / 1e6
        bars = ax.barh(cat_summary["kategori_produk"], omzet_m, color="#1e3a8a", height=0.6)
        ax.set_xlabel("Omzet Penjualan (Juta Rupiah)", fontweight="bold")
        ax.set_title("Total Omzet per Kategori Produk", pad=12)
        ax.set_xlim(0, max(omzet_m.max() * 1.2, 10))

        for bar, val in zip(bars, omzet_m):
            ax.text(val + 3, bar.get_y() + bar.get_height()/2, f"Rp {val:,.1f}M",
                    va="center", ha="left", fontsize=8.5, fontweight="bold", color="#0f172a")

        st.pyplot(fig)
        plt.close(fig)

    with col2:
        st.markdown("**Top 5 Produk Nilai Penjualan Tertinggi**")
        top_prod = filtered_df.groupby(["nama_produk", "kategori_produk"]).agg(
            total_omzet=("total_transaksi", "sum"),
            total_unit=("jumlah_unit", "sum")
        ).reset_index().sort_values(by="total_omzet", ascending=False).head(5)

        for _, row in top_prod.iterrows():
            st.markdown(
                f"- **{row['nama_produk']}** ({row['kategori_produk']})  \n"
                f"  Omzet: **Rp {row['total_omzet']:,.0f}** | Terjual: **{row['total_unit']} unit**".replace(",", ".")
            )

        st.info(
            "💡 **Insight Bisnis**: Kategori **Custom / Nempa** dan **Kursi Tamu** merupakan tulang punggung omzet UMKM. "
            "Pemesanan furnitur kayu utuh solid (seperti Meja Kayu Sultan) menyumbang kontribusi margin tinggi meskipun volume pesanannya tidak sebanyak produk standar."
        )

# === TAB 2: POLA PEMBAYARAN TUNAI VS SISTEM TABUNG ===
with tab2:
    st.subheader("Pertanyaan Bisnis 2: Adopsi Pembayaran Tunai vs Sistem Tabung")
    col_p1, col_p2 = st.columns(2)

    with col_p1:
        pay_counts = filtered_df["metode_pembayaran"].value_counts()
        fig, ax = plt.subplots(figsize=(6, 4.5))
        colors = ["#3b82f6", "#10b981"] if len(pay_counts) == 2 else None
        wedges, texts, autotexts = ax.pie(
            pay_counts.values,
            labels=pay_counts.index,
            autopct="%1.1f%%",
            startangle=140,
            colors=colors,
            wedgeprops=dict(width=0.45, edgecolor="white", linewidth=2),
            textprops=dict(fontsize=10, fontweight="bold")
        )
        for at in autotexts:
            at.set_color("white")
        ax.set_title("Proporsi Metode Pembayaran", pad=12)
        st.pyplot(fig)
        plt.close(fig)

    with col_p2:
        monthly_trend = filtered_df.groupby(["bulan_tahun", "metode_pembayaran"]).size().unstack(fill_value=0)
        fig, ax = plt.subplots(figsize=(7, 4.5))
        if "Tunai / Transfer Bank" in monthly_trend.columns:
            ax.plot(monthly_trend.index, monthly_trend["Tunai / Transfer Bank"], marker="o", color="#3b82f6", label="Tunai / Transfer", linewidth=2)
        if "Sistem Tabung" in monthly_trend.columns:
            ax.plot(monthly_trend.index, monthly_trend["Sistem Tabung"], marker="s", color="#10b981", label="Sistem Tabung", linewidth=2.5)

        ax.set_title("Tren Jumlah Transaksi per Bulan", pad=12)
        ax.set_xlabel("Periode Bulan")
        ax.set_ylabel("Jumlah Pesanan")
        ax.tick_params(axis="x", rotation=45)
        ax.legend(frameon=True)
        st.pyplot(fig)
        plt.close(fig)

    st.success(
        f"💡 **Rekomendasi Manajemen Kas**: Sebanyak **{pct_tabung:.1f}% ({total_tabung} transaksi)** pelanggan pada filter aktif "
        "memanfaatkan Sistem Tabung tanpa bunga. Untuk menjaga stabilitas arus kas bengkel kerja dan mencegah antrean kayu setengah jadi, "
        "Pak Nanang disarankan membatasi maksimal **5–7 pesanan tabungan aktif bersamaan per bulan**."
    )

# === TAB 3: KARAKTERISTIK PEMBELI LUAR DAERAH ===
with tab3:
    st.subheader("Pertanyaan Bisnis 3: Perilaku Pembeli Luar Kota Jambi & Preferensi Konstruksi")
    col_l1, col_l2 = st.columns(2)

    with col_l1:
        aov_df = filtered_df.groupby("lokasi_pengiriman")["total_transaksi"].mean().reset_index()
        fig, ax = plt.subplots(figsize=(6, 4.5))
        bars = ax.bar(aov_df["lokasi_pengiriman"], aov_df["total_transaksi"] / 1e6, color=["#0284c7", "#f59e0b"], width=0.45)
        ax.set_title("Rata-rata Nilai Order (AOV) per Wilayah", pad=12)
        ax.set_ylabel("AOV (Juta Rupiah)", fontweight="bold")
        ax.set_ylim(0, max((aov_df["total_transaksi"] / 1e6).max() * 1.25, 5))

        for bar in bars:
            val = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2, val + 0.3, f"Rp {val:,.2f}M",
                    ha="center", va="bottom", fontsize=9.5, fontweight="bold")

        st.pyplot(fig)
        plt.close(fig)

    with col_l2:
        cross_sk = pd.crosstab(filtered_df["lokasi_pengiriman"], filtered_df["sistem_konstruksi"], normalize="index") * 100
        fig, ax = plt.subplots(figsize=(6, 4.5))
        cross_sk.plot(kind="bar", stacked=True, ax=ax, color=["#f59e0b", "#0284c7"], width=0.45, edgecolor="white")
        ax.set_title("Preferensi Sistem Konstruksi per Wilayah (%)", pad=12)
        ax.set_ylabel("Persentase (%)", fontweight="bold")
        ax.set_ylim(0, 115)
        ax.tick_params(axis="x", rotation=0)
        ax.legend(title="Konstruksi", loc="upper right")
        st.pyplot(fig)
        plt.close(fig)

    luar_df = filtered_df[filtered_df["lokasi_pengiriman"] == "Luar Kota Jambi"]
    aov_luar_m = (luar_df["total_transaksi"].mean() / 1e6) if not luar_df.empty else 0
    kd_luar_pct = (
        luar_df["sistem_konstruksi"].str.contains("Knock-Down", case=False, na=False).mean() * 100
        if not luar_df.empty else 0
    )
    st.info(
        f"💡 **Karakteristik Pembeli Luar Daerah**: Pembeli dari Luar Kota Jambi menyumbang **{pct_luar:.1f}% ({total_luar} pesanan)** "
        f"dengan rata-rata nilai belanja **Rp {aov_luar_m:,.2f} Juta** dan **{kd_luar_pct:.1f}%** di antaranya menggunakan konstruksi "
        "**Knock-Down (Bongkar Pasang Baut Penuh)** agar paket muat di bak ekspedisi dan mudah dimasukkan ke pintu rumah."
    )

# === TAB 4: TABEL DATA TRANSAKSI ===
with tab4:
    st.subheader("Data Transaksi Terfilter")
    st.dataframe(
        filtered_df[[
            "id_transaksi", "tanggal", "kategori_produk", "nama_produk",
            "bahan_kayu", "sistem_konstruksi", "jumlah_unit", "harga_satuan",
            "total_transaksi", "metode_pembayaran", "lokasi_pengiriman", "kanal_penjualan"
        ]],
        use_container_width=True,
        hide_index=True
    )

    csv_data = filtered_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="📥 Unduh Data Transaksi Terfilter (CSV)",
        data=csv_data,
        file_name="transaksi_meubel_lekoyo_filtered.csv",
        mime="text/csv"
    )

# 7. Footer
st.markdown("---")
st.caption(
    "© 2026 Tim A26-CS019 - Asah 2026 led by Dicoding supported by GoTo | "
    "Data Science Specialist: Muhamad Farhan & Adil Daysuke | UMKM Mitra: Meubel Le' Koyo Jambi"
)
