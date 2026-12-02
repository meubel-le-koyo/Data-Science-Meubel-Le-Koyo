from pathlib import Path
import html
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

# 1. Konfigurasi Halaman
st.set_page_config(
    page_title="Meubel Le' Koyo | Business Analytics",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Palet Warna Grafik Kayu Jati
PALETTE = {
    "primary": "#7C4D2B",      # Jati tua
    "primary_soft": "#B08968", # Jati muda
    "secondary": "#2D6A4F",    # Hijau sage (Sistem Tabung)
    "accent": "#C58940",       # Amber hangat
    "slate": "#4A5568",        # Netral gelap
    "text": "#241911",
    "muted": "#6B5B4F",
    "grid": "#ECE5DD",
    "bg_card": "#FFFFFF",
}

# Custom CSS Adaptif (Kontras di Light/Dark Mode + Sidebar Modern)
st.markdown(
    """
    <style>
        /* Ruang aman atas agar tidak tertutup toolbar Deploy Streamlit */
        .block-container {
            padding-top: 3rem;
            padding-bottom: 2.5rem;
            max-width: 1380px;
        }

        /* === SIDEBAR STYLING === */
        section[data-testid="stSidebar"] > div:first-child {
            padding-top: 1.4rem;
        }

        .sidebar-brand {
            padding-bottom: 0.9rem;
            margin-bottom: 1rem;
            border-bottom: 1px solid rgba(128, 128, 128, 0.2);
        }
        .sidebar-brand-title {
            font-size: 1.15rem;
            font-weight: 700;
            color: var(--text-color);
            letter-spacing: -0.015em;
            margin: 0;
        }
        .sidebar-brand-sub {
            font-size: 0.72rem;
            color: var(--text-color);
            opacity: 0.65;
            margin: 0.2rem 0 0 0;
            text-transform: uppercase;
            letter-spacing: 0.08em;
        }

        .sidebar-section-label {
            font-size: 0.7rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: var(--text-color);
            opacity: 0.6;
            margin: 1.1rem 0 0.5rem 0;
        }

        /* Ringkasan Sumber Data Aktif (ringkas 1 baris) */
        .source-pill {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 0.5rem 0.75rem;
            border-radius: 10px;
            background-color: var(--background-color);
            border: 1px solid rgba(128, 128, 128, 0.2);
            margin-bottom: 0.55rem;
            font-size: 0.8rem;
            color: var(--text-color);
        }
        .source-pill-tag {
            font-size: 0.68rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.04em;
            padding: 0.15rem 0.45rem;
            border-radius: 6px;
            color: #FFFFFF;
        }

        /* Input Sidebar (Date, Selectbox, Multiselect) */
        section[data-testid="stSidebar"] [data-baseweb="select"] > div,
        section[data-testid="stSidebar"] [data-baseweb="input"] > div {
            border-radius: 10px !important;
            border: 1px solid rgba(128, 128, 128, 0.24) !important;
            background-color: var(--background-color) !important;
            transition: border-color 0.15s ease, box-shadow 0.15s ease;
        }
        section[data-testid="stSidebar"] [data-baseweb="select"] > div:hover,
        section[data-testid="stSidebar"] [data-baseweb="input"] > div:hover {
            border-color: rgba(124, 77, 43, 0.55) !important;
        }
        section[data-testid="stSidebar"] [data-baseweb="select"] > div:focus-within,
        section[data-testid="stSidebar"] [data-baseweb="input"] > div:focus-within {
            border-color: #7C4D2B !important;
            box-shadow: 0 0 0 2px rgba(124, 77, 43, 0.18) !important;
        }

        /* Label tiap widget filter di Sidebar */
        section[data-testid="stSidebar"] label[data-testid="stWidgetLabel"] p {
            font-size: 0.82rem !important;
            font-weight: 600 !important;
            color: var(--text-color) !important;
            opacity: 0.88;
        }

        /* Ganti Tag Merah Multiselect jadi Kayu Jati */
        section[data-testid="stSidebar"] span[data-baseweb="tag"] {
            background-color: #7C4D2B !important;
            color: #FFFFFF !important;
            border-radius: 6px !important;
            font-size: 0.75rem !important;
            font-weight: 500 !important;
            padding: 0.1rem 0.35rem !important;
        }
        section[data-testid="stSidebar"] span[data-baseweb="tag"] svg {
            fill: #FFFFFF !important;
        }

        /* Expander & Dropzone Upload di Sidebar */
        section[data-testid="stSidebar"] [data-testid="stExpander"] {
            border: 1px solid rgba(128, 128, 128, 0.2) !important;
            border-radius: 10px !important;
            background-color: var(--background-color) !important;
            overflow: hidden;
        }
        section[data-testid="stSidebar"] [data-testid="stExpander"] summary {
            font-size: 0.82rem !important;
            font-weight: 600 !important;
            color: var(--text-color) !important;
            padding: 0.5rem 0.75rem !important;
        }
        section[data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] {
            border: 1.5px dashed rgba(124, 77, 43, 0.45) !important;
            border-radius: 10px !important;
            padding: 0.7rem !important;
            background-color: rgba(124, 77, 43, 0.04) !important;
        }
        section[data-testid="stSidebar"] [data-testid="stFileUploaderDropzoneInstructions"] {
            font-size: 0.76rem !important;
        }

        /* Tombol Reset di Sidebar */
        section[data-testid="stSidebar"] button[kind="secondary"] {
            border-radius: 10px !important;
            border: 1px solid rgba(128, 128, 128, 0.28) !important;
            background-color: var(--background-color) !important;
            color: var(--text-color) !important;
            font-size: 0.82rem !important;
            font-weight: 600 !important;
            padding: 0.4rem 0.75rem !important;
            transition: all 0.15s ease;
        }
        section[data-testid="stSidebar"] button[kind="secondary"]:hover {
            border-color: #7C4D2B !important;
            color: #7C4D2B !important;
        }

        /* Catatan Minimalis Sidebar (tanpa kotak berat) */
        .sidebar-note {
            border-left: 3px solid #7C4D2B;
            padding: 0.15rem 0 0.15rem 0.75rem;
            margin-top: 1.1rem;
            font-size: 0.75rem;
            color: var(--text-color);
            opacity: 0.75;
            line-height: 1.5;
        }

        /* === HEADER & KONTEN UTAMA === */
        .page-header {
            margin-bottom: 1.25rem;
        }
        .page-title {
            font-size: 1.85rem;
            font-weight: 700;
            color: var(--text-color);
            letter-spacing: -0.02em;
            margin: 0;
            line-height: 1.25;
        }
        .page-subtitle {
            font-size: 0.95rem;
            color: var(--text-color);
            opacity: 0.78;
            margin: 0.4rem 0 0.75rem 0;
            max-width: 820px;
            line-height: 1.5;
        }

        .meta-bar {
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            gap: 0.6rem;
        }
        .status-badge {
            display: inline-flex;
            align-items: center;
            padding: 0.3rem 0.8rem;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 600;
            letter-spacing: 0.01em;
        }
        .status-sim {
            background-color: #7C4D2B;
            color: #FFFFFF;
        }
        .status-live {
            background-color: #2D6A4F;
            color: #FFFFFF;
        }
        .meta-pill {
            display: inline-flex;
            align-items: center;
            padding: 0.28rem 0.75rem;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 500;
            background-color: var(--secondary-background-color);
            color: var(--text-color);
            border: 1px solid rgba(128, 128, 128, 0.25);
        }

        /* Kartu KPI Adaptif */
        [data-testid="stMetric"] {
            background-color: var(--secondary-background-color);
            border: 1px solid rgba(128, 128, 128, 0.22);
            border-radius: 12px;
            padding: 1rem 1.15rem;
        }
        [data-testid="stMetricLabel"] p {
            font-size: 0.78rem !important;
            font-weight: 600 !important;
            color: var(--text-color) !important;
            opacity: 0.75;
            text-transform: uppercase;
            letter-spacing: 0.04em;
        }
        [data-testid="stMetricValue"] {
            font-size: 1.45rem !important;
            font-weight: 700 !important;
            color: var(--text-color) !important;
            letter-spacing: -0.02em;
        }
        [data-testid="stMetricDelta"] {
            background-color: transparent !important;
            padding: 0 !important;
            margin-top: 0.2rem;
        }
        [data-testid="stMetricDelta"] > div {
            font-size: 0.8rem !important;
            color: var(--text-color) !important;
            opacity: 0.78;
        }

        /* Kontainer Border */
        [data-testid="stVerticalBlockBorderWrapper"] {
            border-color: rgba(128, 128, 128, 0.25) !important;
            border-radius: 12px !important;
        }

        /* Navigasi Tab */
        .stTabs [data-baseweb="tab-list"] {
            gap: 0.5rem;
            border-bottom: 1px solid rgba(128, 128, 128, 0.25);
            margin-bottom: 1rem;
        }
        .stTabs [data-baseweb="tab"] {
            padding: 0.6rem 1rem;
            font-size: 0.9rem;
            font-weight: 600;
            color: var(--text-color);
            opacity: 0.7;
        }
        .stTabs [aria-selected="true"] {
            opacity: 1 !important;
            color: var(--text-color) !important;
        }

        .card-title {
            font-size: 1rem;
            font-weight: 700;
            color: var(--text-color);
            margin: 0 0 0.2rem 0;
        }
        .card-caption {
            font-size: 0.82rem;
            color: var(--text-color);
            opacity: 0.72;
            margin: 0 0 0.85rem 0;
        }

        /* Kotak Insight Kustom */
        .insight-card {
            background-color: var(--secondary-background-color);
            border: 1px solid rgba(128, 128, 128, 0.22);
            border-left: 4px solid #7C4D2B;
            border-radius: 8px;
            padding: 0.95rem 1.15rem;
            margin-top: 0.85rem;
        }
        .insight-card.green {
            border-left-color: #2D6A4F;
        }
        .insight-title {
            font-size: 0.78rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: var(--text-color);
            opacity: 0.85;
            margin: 0 0 0.35rem 0;
        }
        .insight-body {
            font-size: 0.9rem;
            color: var(--text-color);
            margin: 0;
            line-height: 1.55;
        }

        /* Footer */
        .footer-text {
            font-size: 0.8rem;
            color: var(--text-color);
            opacity: 0.68;
            text-align: center;
            padding-top: 0.85rem;
            border-top: 1px solid rgba(128, 128, 128, 0.22);
            margin-top: 2rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# Konfigurasi Global Matplotlib
plt.rcParams["font.sans-serif"] = "DejaVu Sans"
plt.rcParams["axes.edgecolor"] = PALETTE["grid"]
plt.rcParams["axes.linewidth"] = 0.8
plt.rcParams["axes.spines.top"] = False
plt.rcParams["axes.spines.right"] = False
plt.rcParams["figure.facecolor"] = PALETTE["bg_card"]
plt.rcParams["axes.facecolor"] = PALETTE["bg_card"]
plt.rcParams["text.color"] = PALETTE["text"]
plt.rcParams["axes.labelcolor"] = PALETTE["muted"]
plt.rcParams["xtick.color"] = PALETTE["muted"]
plt.rcParams["ytick.color"] = PALETTE["text"]

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "main_data.csv"

REQUIRED_COLUMNS = [
    "id_transaksi",
    "tanggal",
    "kategori_produk",
    "nama_produk",
    "bahan_kayu",
    "sistem_konstruksi",
    "jumlah_unit",
    "harga_satuan",
    "total_transaksi",
    "metode_pembayaran",
    "lokasi_pengiriman",
    "kanal_penjualan",
]


def format_rp(value: float) -> str:
    return f"Rp {value:,.0f}".replace(",", ".")


def format_jt(value_in_millions: float, decimals: int = 1) -> str:
    formatted = f"{value_in_millions:,.{decimals}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"Rp {formatted} Jt"


def render_insight(title: str, body_html: str, variant: str = "default") -> None:
    css_class = "insight-card green" if variant == "green" else "insight-card"
    st.markdown(
        f"""
        <div class="{css_class}">
            <div class="insight-title">{html.escape(title)}</div>
            <p class="insight-body">{body_html}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def prepare_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = [str(col).strip() for col in df.columns]

    missing_cols = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing_cols:
        raise ValueError(f"Kolom wajib tidak ditemukan: {', '.join(missing_cols)}")

    df["tanggal"] = pd.to_datetime(df["tanggal"], errors="coerce")
    df = df.dropna(subset=["tanggal"])

    for num_col in ["jumlah_unit", "harga_satuan", "total_transaksi"]:
        df[num_col] = pd.to_numeric(df[num_col], errors="coerce").fillna(0)

    df["bulan_tahun"] = df["tanggal"].dt.to_period("M").astype(str)
    return df


@st.cache_data(ttl=3600)
def load_default_data() -> pd.DataFrame:
    return prepare_dataframe(pd.read_csv(DATA_PATH))


def load_uploaded_data(uploaded_file) -> pd.DataFrame:
    if uploaded_file.name.lower().endswith(".xlsx"):
        raw_df = pd.read_excel(uploaded_file)
    else:
        raw_df = pd.read_csv(uploaded_file)
    return prepare_dataframe(raw_df)


# 2. Sidebar: Brand, Sumber Data Ringkas, & Filter Modern
st.sidebar.markdown(
    """
    <div class="sidebar-brand">
        <p class="sidebar-brand-title">Meubel Le' Koyo</p>
        <p class="sidebar-brand-sub">Business Analytics Panel</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.sidebar.markdown('<div class="sidebar-section-label">Sumber Data</div>', unsafe_allow_html=True)

with st.sidebar.expander("Perbarui Dataset (CSV / XLSX)", expanded=False):
    uploaded_file = st.file_uploader(
        "Pilih file transaksi baru",
        type=["csv", "xlsx"],
        label_visibility="collapsed",
    )
    st.caption("Kolom wajib: " + ", ".join(REQUIRED_COLUMNS))

try:
    if uploaded_file is not None:
        df_raw = load_uploaded_data(uploaded_file)
        source_name = uploaded_file.name
        is_synthetic_default = False
    else:
        df_raw = load_default_data()
        source_name = "main_data.csv"
        is_synthetic_default = True
except Exception as e:
    st.error(f"Gagal memuat dataset: {e}")
    st.stop()

pill_bg = "#7C4D2B" if is_synthetic_default else "#2D6A4F"
pill_lbl = "Simulasi" if is_synthetic_default else "Unggahan"
short_name = source_name if len(source_name) <= 18 else source_name[:15] + "..."

st.sidebar.markdown(
    f"""
    <div class="source-pill">
        <span><strong>{html.escape(short_name)}</strong> &middot; {len(df_raw)} baris</span>
        <span class="source-pill-tag" style="background:{pill_bg};">{pill_lbl}</span>
    </div>
    """,
    unsafe_allow_html=True,
)

# Persiapan opsi & state filter
min_date = df_raw["tanggal"].min().date()
max_date = df_raw["tanggal"].max().date()
all_locations = sorted(df_raw["lokasi_pengiriman"].dropna().unique().tolist())
all_payments = sorted(df_raw["metode_pembayaran"].dropna().unique().tolist())
all_categories = sorted(df_raw["kategori_produk"].dropna().unique().tolist())

source_sig = f"{source_name}|{len(df_raw)}|{min_date}|{max_date}"
if st.session_state.get("_source_sig") != source_sig:
    st.session_state["_source_sig"] = source_sig
    st.session_state["filter_date"] = (min_date, max_date)
    st.session_state["filter_loc"] = "Semua Wilayah"
    st.session_state["filter_pay"] = "Semua Metode"
    st.session_state["filter_cat"] = all_categories


def reset_filters() -> None:
    st.session_state["filter_date"] = (min_date, max_date)
    st.session_state["filter_loc"] = "Semua Wilayah"
    st.session_state["filter_pay"] = "Semua Metode"
    st.session_state["filter_cat"] = all_categories


st.sidebar.markdown('<div class="sidebar-section-label">Filter Analisis</div>', unsafe_allow_html=True)

date_range = st.sidebar.date_input(
    "Rentang Tanggal",
    min_value=min_date,
    max_value=max_date,
    key="filter_date",
)

if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date

selected_loc = st.sidebar.selectbox(
    "Wilayah Pengiriman",
    options=["Semua Wilayah"] + all_locations,
    key="filter_loc",
)

selected_pay = st.sidebar.selectbox(
    "Metode Pembayaran",
    options=["Semua Metode"] + all_payments,
    key="filter_pay",
)

selected_categories = st.sidebar.multiselect(
    "Kategori Produk",
    options=all_categories,
    key="filter_cat",
    placeholder="Pilih kategori produk...",
)

st.sidebar.button("Reset Filter", on_click=reset_filters, use_container_width=True)

if is_synthetic_default:
    st.sidebar.markdown(
        """
        <div class="sidebar-note">
            Visualisasi bawaan memakai dataset sintetis yang dimodelkan sesuai transaksi
            Meubel Le' Koyo. Buka <strong>Perbarui Dataset</strong> di atas untuk mengunggah data riil.
        </div>
        """,
        unsafe_allow_html=True,
    )

# Terapkan Filter
active_locations = all_locations if selected_loc == "Semua Wilayah" else [selected_loc]
active_payments = all_payments if selected_pay == "Semua Metode" else [selected_pay]

filtered_df = df_raw[
    (df_raw["tanggal"].dt.date >= start_date)
    & (df_raw["tanggal"].dt.date <= end_date)
    & (df_raw["lokasi_pengiriman"].isin(active_locations))
    & (df_raw["metode_pembayaran"].isin(active_payments))
    & (df_raw["kategori_produk"].isin(selected_categories))
]

# 3. Header Utama & Bar Status
if is_synthetic_default:
    badge_html = '<span class="status-badge status-sim">Dataset Simulasi</span>'
else:
    badge_html = f'<span class="status-badge status-live">Data Unggahan: {html.escape(source_name)}</span>'

st.markdown(
    f"""
    <div class="page-header">
        <h1 class="page-title">Dasbor Analitik Bisnis &amp; Penjualan</h1>
        <p class="page-subtitle">
            Evaluasi kinerja penjualan, adopsi skema cicilan Sistem Tabung, serta profil pembeli
            Luar Kota Jambi pada usaha furnitur kayu jati Meubel Le' Koyo.
        </p>
        <div class="meta-bar">
            {badge_html}
            <span class="meta-pill">Periode: {start_date:%d %b %Y} – {end_date:%d %b %Y}</span>
            <span class="meta-pill">Menampilkan {len(filtered_df)} dari {len(df_raw)} transaksi</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

if filtered_df.empty:
    st.warning("Tidak ada transaksi yang sesuai dengan kombinasi filter saat ini. Klik Reset Filter di panel kiri.")
    st.stop()

# 4. Key Performance Indicators (KPIs)
total_omzet = filtered_df["total_transaksi"].sum()
total_unit = int(filtered_df["jumlah_unit"].sum())
total_trx = len(filtered_df)
avg_aov = filtered_df["total_transaksi"].mean()

total_luar = len(filtered_df[filtered_df["lokasi_pengiriman"] == "Luar Kota Jambi"])
pct_luar = (total_luar / total_trx * 100) if total_trx > 0 else 0.0

total_tabung = len(filtered_df[filtered_df["metode_pembayaran"] == "Sistem Tabung"])
pct_tabung = (total_tabung / total_trx * 100) if total_trx > 0 else 0.0

kpi1, kpi2, kpi3, kpi4 = st.columns(4)
kpi1.metric("Total Omzet", format_rp(total_omzet), f"{len(selected_categories)} kategori aktif", delta_color="off")
kpi2.metric("Unit Terjual", f"{total_unit:,} unit".replace(",", "."), f"{total_trx} transaksi", delta_color="off")
kpi3.metric("Rata-rata Order (AOV)", format_rp(avg_aov), f"Sistem Tabung {pct_tabung:.1f}%", delta_color="off")
kpi4.metric("Pembeli Luar Jambi", f"{pct_luar:.1f}%", f"{total_luar} pesanan", delta_color="off")

st.markdown("<div style='height: 0.75rem;'></div>", unsafe_allow_html=True)

# 5. Navigasi Tab Analitik
tab1, tab2, tab3, tab4 = st.tabs([
    "Kategori & Produk",
    "Tunai vs Sistem Tabung",
    "Pembeli Luar Daerah",
    "Data Transaksi",
])

# === TAB 1: KATEGORI & PRODUK TERLARIS ===
with tab1:
    col1, col2 = st.columns([3, 2], gap="medium")

    cat_summary = (
        filtered_df.groupby("kategori_produk", as_index=False)
        .agg(omzet=("total_transaksi", "sum"), unit=("jumlah_unit", "sum"))
        .sort_values(by="omzet", ascending=True)
    )

    with col1:
        with st.container(border=True):
            st.markdown('<p class="card-title">Kontribusi Omzet per Kategori Produk</p>', unsafe_allow_html=True)
            st.markdown(
                '<p class="card-caption">Perbandingan total nilai transaksi (dalam jutaan rupiah) berdasarkan filter aktif.</p>',
                unsafe_allow_html=True,
            )

            fig, ax = plt.subplots(figsize=(7.8, 4.6), dpi=150)
            omzet_jt = cat_summary["omzet"] / 1e6
            max_omzet_jt = max(omzet_jt.max(), 1.0)

            bar_colors = [PALETTE["primary_soft"]] * len(cat_summary)
            if len(bar_colors) > 0:
                bar_colors[-1] = PALETTE["primary"]

            bars = ax.barh(cat_summary["kategori_produk"], omzet_jt, color=bar_colors, height=0.58)
            ax.xaxis.grid(True, linestyle="--", alpha=0.6, color=PALETTE["grid"])
            ax.set_axisbelow(True)
            ax.spines["left"].set_color(PALETTE["grid"])
            ax.spines["bottom"].set_color(PALETTE["grid"])
            ax.set_xlabel("Omzet Penjualan (Juta Rupiah)", fontsize=9, labelpad=8)
            ax.set_xlim(0, max_omzet_jt * 1.28)
            ax.tick_params(axis="both", labelsize=9)

            for bar, val in zip(bars, omzet_jt):
                ax.text(
                    val + (max_omzet_jt * 0.02),
                    bar.get_y() + bar.get_height() / 2,
                    format_jt(val, decimals=1),
                    va="center",
                    ha="left",
                    fontsize=8.5,
                    fontweight="bold",
                    color=PALETTE["text"],
                )

            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

    with col2:
        with st.container(border=True):
            st.markdown('<p class="card-title">Top 5 Produk Berdasarkan Omzet</p>', unsafe_allow_html=True)
            st.markdown(
                '<p class="card-caption">Produk dengan kontribusi pendapatan tertinggi pada periode terpilih.</p>',
                unsafe_allow_html=True,
            )

            top_prod = (
                filtered_df.groupby(["nama_produk", "kategori_produk"], as_index=False)
                .agg(total_omzet=("total_transaksi", "sum"), total_unit=("jumlah_unit", "sum"))
                .sort_values(by="total_omzet", ascending=False)
                .head(5)
            )
            max_prod_omzet = float(top_prod["total_omzet"].max()) if not top_prod.empty else 1.0

            st.dataframe(
                top_prod,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "nama_produk": st.column_config.TextColumn("Produk", width="medium"),
                    "kategori_produk": st.column_config.TextColumn("Kategori", width="small"),
                    "total_unit": st.column_config.NumberColumn("Unit", format="%d"),
                    "total_omzet": st.column_config.ProgressColumn(
                        "Omzet (Rp)",
                        format="Rp %d",
                        min_value=0,
                        max_value=max_prod_omzet,
                    ),
                },
            )

            cat_desc = cat_summary.sort_values(by="omzet", ascending=False).reset_index(drop=True)
            top_cat = cat_desc.iloc[0]
            top_cat_share = (top_cat["omzet"] / total_omzet * 100) if total_omzet > 0 else 0.0
            top_product_name = html.escape(str(top_prod.iloc[0]["nama_produk"]))

            if len(cat_desc) >= 2:
                second_cat = cat_desc.iloc[1]
                second_share = (second_cat["omzet"] / total_omzet * 100) if total_omzet > 0 else 0.0
                insight_html = (
                    f"Kategori <strong>{html.escape(str(top_cat['kategori_produk']))}</strong> "
                    f"({top_cat_share:.1f}% omzet) dan <strong>{html.escape(str(second_cat['kategori_produk']))}</strong> "
                    f"({second_share:.1f}% omzet) menjadi penggerak utama pendapatan, dengan produk penyumbang "
                    f"tertinggi <strong>{top_product_name}</strong>."
                )
            else:
                insight_html = (
                    f"Kategori <strong>{html.escape(str(top_cat['kategori_produk']))}</strong> mencatatkan "
                    f"omzet sebesar <strong>{format_rp(top_cat['omzet'])}</strong> ({int(top_cat['unit'])} unit) "
                    f"dengan produk unggulan <strong>{top_product_name}</strong>."
                )

            render_insight("Ringkasan Kategori", insight_html)

# === TAB 2: TUNAI VS SISTEM TABUNG ===
with tab2:
    col_p1, col_p2 = st.columns([2, 3], gap="medium")

    payment_colors = {
        "Tunai / Transfer Bank": PALETTE["primary"],
        "Sistem Tabung": PALETTE["secondary"],
    }
    fallback_palette = [PALETTE["accent"], PALETTE["slate"], PALETTE["primary_soft"]]

    with col_p1:
        with st.container(border=True):
            st.markdown('<p class="card-title">Proporsi Metode Pembayaran</p>', unsafe_allow_html=True)
            st.markdown(
                '<p class="card-caption">Perbandingan jumlah transaksi tunai dan cicilan Sistem Tabung.</p>',
                unsafe_allow_html=True,
            )

            pay_counts = filtered_df["metode_pembayaran"].value_counts()
            pie_colors = [
                payment_colors.get(label, fallback_palette[i % len(fallback_palette)])
                for i, label in enumerate(pay_counts.index)
            ]

            fig, ax = plt.subplots(figsize=(5.5, 4.4), dpi=150)
            wedges, _, _ = ax.pie(
                pay_counts.values,
                autopct="%1.1f%%",
                startangle=130,
                pctdistance=0.76,
                colors=pie_colors,
                wedgeprops=dict(width=0.42, edgecolor="white", linewidth=2.5),
                textprops=dict(fontsize=9.5, fontweight="bold", color="white"),
            )
            ax.text(0, 0.06, f"{total_trx}", ha="center", va="center", fontsize=18, fontweight="bold", color=PALETTE["text"])
            ax.text(0, -0.14, "Transaksi", ha="center", va="center", fontsize=9, color=PALETTE["muted"])
            ax.legend(
                wedges,
                [f"{lbl} ({cnt})" for lbl, cnt in zip(pay_counts.index, pay_counts.values)],
                loc="lower center",
                bbox_to_anchor=(0.5, -0.12),
                ncol=1,
                frameon=False,
                fontsize=9,
            )
            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

    with col_p2:
        with st.container(border=True):
            st.markdown('<p class="card-title">Tren Bulanan Metode Pembayaran</p>', unsafe_allow_html=True)
            st.markdown(
                '<p class="card-caption">Pergerakan volume pesanan per bulan untuk memantau beban antrean tabungan.</p>',
                unsafe_allow_html=True,
            )

            monthly_trend = (
                filtered_df.groupby(["bulan_tahun", "metode_pembayaran"])
                .size()
                .unstack(fill_value=0)
                .sort_index()
            )
            fig, ax = plt.subplots(figsize=(7.5, 4.4), dpi=150)
            markers = ["o", "s", "^", "D"]

            for i, col_name in enumerate(monthly_trend.columns):
                color = payment_colors.get(col_name, fallback_palette[i % len(fallback_palette)])
                x_vals = range(len(monthly_trend.index))
                y_vals = monthly_trend[col_name].values
                ax.plot(
                    x_vals,
                    y_vals,
                    marker=markers[i % len(markers)],
                    markersize=5.5,
                    color=color,
                    label=col_name,
                    linewidth=2.2,
                )
                ax.fill_between(x_vals, y_vals, alpha=0.07, color=color)

            ax.set_xticks(range(len(monthly_trend.index)))
            ax.set_xticklabels(monthly_trend.index, rotation=35, ha="right", fontsize=8.5)
            ax.yaxis.grid(True, linestyle="--", alpha=0.6, color=PALETTE["grid"])
            ax.set_axisbelow(True)
            ax.set_ylabel("Jumlah Pesanan", fontsize=9)
            ax.legend(frameon=False, loc="upper left", fontsize=9)
            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

    render_insight(
        "Rekomendasi Manajemen Arus Kas",
        f"Sebanyak <strong>{pct_tabung:.1f}% ({total_tabung} transaksi)</strong> pada filter aktif menggunakan "
        "skema <strong>Sistem Tabung</strong> tanpa bunga. Untuk menjaga kelancaran modal kerja bahan baku dan "
        "mencegah penumpukan barang setengah jadi di bengkel, kuota ideal yang disarankan adalah maksimal "
        "<strong>5–7 pesanan tabungan aktif bersamaan per bulan</strong>.",
        variant="green",
    )

# === TAB 3: KARAKTERISTIK PEMBELI LUAR DAERAH ===
with tab3:
    col_l1, col_l2 = st.columns(2, gap="medium")
    region_palette = [PALETTE["primary"], PALETTE["accent"], PALETTE["secondary"], PALETTE["slate"]]

    with col_l1:
        with st.container(border=True):
            st.markdown('<p class="card-title">Rata-rata Nilai Order (AOV) per Wilayah</p>', unsafe_allow_html=True)
            st.markdown(
                '<p class="card-caption">Perbandingan daya beli rata-rata antara pelanggan dalam kota dan luar daerah.</p>',
                unsafe_allow_html=True,
            )

            aov_df = filtered_df.groupby("lokasi_pengiriman", as_index=False)["total_transaksi"].mean()
            aov_jt = aov_df["total_transaksi"] / 1e6
            max_aov_jt = max(aov_jt.max(), 1.0)
            bar_colors = [region_palette[i % len(region_palette)] for i in range(len(aov_df))]

            fig, ax = plt.subplots(figsize=(6.2, 4.3), dpi=150)
            bars = ax.bar(aov_df["lokasi_pengiriman"], aov_jt, color=bar_colors, width=0.42)
            ax.yaxis.grid(True, linestyle="--", alpha=0.6, color=PALETTE["grid"])
            ax.set_axisbelow(True)
            ax.set_ylabel("AOV (Juta Rupiah)", fontsize=9)
            ax.set_ylim(0, max_aov_jt * 1.25)
            ax.tick_params(axis="both", labelsize=9)

            for bar in bars:
                val = bar.get_height()
                ax.text(
                    bar.get_x() + bar.get_width() / 2,
                    val + (max_aov_jt * 0.03),
                    format_jt(val, decimals=2),
                    ha="center",
                    va="bottom",
                    fontsize=9,
                    fontweight="bold",
                    color=PALETTE["text"],
                )

            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

    with col_l2:
        with st.container(border=True):
            st.markdown('<p class="card-title">Preferensi Sistem Konstruksi per Wilayah</p>', unsafe_allow_html=True)
            st.markdown(
                '<p class="card-caption">Proporsi pemilihan konstruksi bongkar pasang (Knock-Down) vs permanen.</p>',
                unsafe_allow_html=True,
            )

            cross_sk = (
                pd.crosstab(
                    filtered_df["lokasi_pengiriman"],
                    filtered_df["sistem_konstruksi"],
                    normalize="index",
                )
                * 100
            )
            stack_colors = [PALETTE["primary"], PALETTE["accent"], PALETTE["secondary"], PALETTE["slate"]]

            fig, ax = plt.subplots(figsize=(6.2, 4.3), dpi=150)
            cross_sk.plot(
                kind="bar",
                stacked=True,
                ax=ax,
                color=stack_colors[: len(cross_sk.columns)],
                width=0.42,
                edgecolor="white",
                linewidth=1.5,
            )
            ax.yaxis.grid(True, linestyle="--", alpha=0.6, color=PALETTE["grid"])
            ax.set_axisbelow(True)
            ax.set_ylabel("Persentase (%)", fontsize=9)
            ax.set_xlabel("")
            ax.set_ylim(0, 118)
            ax.tick_params(axis="x", rotation=0, labelsize=9)
            ax.tick_params(axis="y", labelsize=9)
            ax.legend(title="", loc="upper center", bbox_to_anchor=(0.5, 1.02), ncol=2, frameon=False, fontsize=8.5)

            for container in ax.containers:
                labels = [f"{v:.0f}%" if v >= 12 else "" for v in container.datavalues]
                ax.bar_label(container, labels=labels, label_type="center", color="white", fontsize=8.5, fontweight="bold")

            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

    luar_df = filtered_df[filtered_df["lokasi_pengiriman"] == "Luar Kota Jambi"]
    if not luar_df.empty:
        aov_luar_jt = luar_df["total_transaksi"].mean() / 1e6
        kd_luar_pct = luar_df["sistem_konstruksi"].str.contains("Knock-Down", case=False, na=False).mean() * 100
        render_insight(
            "Profil Pembeli Luar Daerah",
            f"Pelanggan dari <strong>Luar Kota Jambi</strong> mencakup <strong>{pct_luar:.1f}% ({total_luar} pesanan)</strong> "
            f"dengan rata-rata nilai belanja <strong>{format_jt(aov_luar_jt, decimals=2)}</strong>. Sebanyak "
            f"<strong>{kd_luar_pct:.1f}%</strong> di antaranya memilih sistem konstruksi <strong>Knock-Down</strong> "
            "agar pengiriman lintas daerah lebih ringkas di ekspedisi dan mudah dirakit di lokasi tujuan.",
        )
    else:
        kd_active_pct = filtered_df["sistem_konstruksi"].str.contains("Knock-Down", case=False, na=False).mean() * 100
        render_insight(
            "Profil Wilayah Terfilter",
            f"Pada filter wilayah aktif ({total_trx} pesanan), rata-rata nilai order tercatat sebesar "
            f"<strong>{format_rp(avg_aov)}</strong> dengan preferensi konstruksi Knock-Down sebesar "
            f"<strong>{kd_active_pct:.1f}%</strong>.",
        )

# === TAB 4: TABEL DATA TRANSAKSI ===
with tab4:
    with st.container(border=True):
        head_left, head_right = st.columns([3, 1])
        with head_left:
            st.markdown('<p class="card-title">Daftar Transaksi Terfilter</p>', unsafe_allow_html=True)
            st.markdown(
                f'<p class="card-caption">Menampilkan {len(filtered_df)} dari {len(df_raw)} transaksi sesuai filter aktif.</p>',
                unsafe_allow_html=True,
            )

        display_df = filtered_df[REQUIRED_COLUMNS].copy()
        display_df["tanggal"] = display_df["tanggal"].dt.date

        with head_right:
            csv_data = display_df.to_csv(index=False).encode("utf-8")
            st.download_button(
                label="Unduh CSV Terfilter",
                data=csv_data,
                file_name="transaksi_meubel_lekoyo_filtered.csv",
                mime="text/csv",
                use_container_width=True,
            )

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True,
            height=460,
            column_config={
                "id_transaksi": st.column_config.TextColumn("ID"),
                "tanggal": st.column_config.DateColumn("Tanggal", format="YYYY-MM-DD"),
                "kategori_produk": st.column_config.TextColumn("Kategori"),
                "nama_produk": st.column_config.TextColumn("Nama Produk"),
                "bahan_kayu": st.column_config.TextColumn("Bahan Kayu"),
                "sistem_konstruksi": st.column_config.TextColumn("Konstruksi"),
                "jumlah_unit": st.column_config.NumberColumn("Unit", format="%d"),
                "harga_satuan": st.column_config.NumberColumn("Harga Satuan", format="Rp %d"),
                "total_transaksi": st.column_config.NumberColumn("Total Transaksi", format="Rp %d"),
                "metode_pembayaran": st.column_config.TextColumn("Pembayaran"),
                "lokasi_pengiriman": st.column_config.TextColumn("Wilayah"),
                "kanal_penjualan": st.column_config.TextColumn("Kanal"),
            },
        )

# 6. Footer
st.markdown(
    """
    <div class="footer-text">
        Tim A26-CS019 &middot; Asah 2026 led by Dicoding supported by GoTo &middot;
        Data Science Specialist: Muhamad Farhan &amp; Adil Daysuke &middot;
        UMKM Mitra: Meubel Le' Koyo Jambi
    </div>
    """,
    unsafe_allow_html=True,
)