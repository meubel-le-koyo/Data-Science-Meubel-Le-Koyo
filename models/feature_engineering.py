"""Feature engineering deterministik untuk model prediksi Meubel Le' Koyo.

Seluruh transformasi bersifat stateless (tidak bergantung pada statistik dataset/target)
agar bebas data leakage dan konsisten antara notebook, dashboard, serta API FastAPI.
"""
from __future__ import annotations

import re
import pandas as pd

BASELINE_CAT_COLS = [
    "kategori_produk",
    "jenis_pesanan",
    "bahan_kayu",
    "sistem_konstruksi",
    "penempatan_ruangan",
    "lokasi_pengiriman",
]

BASELINE_NUM_COLS = [
    "jumlah_unit",
]

ENGINEERED_NUM_COLS = [
    "dim_max_cm",
    "dim_min_cm",
    "dim_area_m2",
    "is_multi_item_dim",
    "is_sultan_or_utuh",
    "is_ukir_or_premium",
]

ALL_MODEL_FEATURES = BASELINE_CAT_COLS + BASELINE_NUM_COLS + ENGINEERED_NUM_COLS


def parse_dimension_text(dim_text: str) -> tuple[float, float, float, int]:
    """Ekstrak dimensi fisik (cm), perkiraan luas tapak (m2), dan flag set/multi-item."""
    s = str(dim_text or "")
    nums = [float(x) for x in re.findall(r"\d+(?:\.\d+)?", s)]
    cm_vals = [n for n in nums if n >= 20]
    if not cm_vals:
        cm_vals = nums

    max_dim = max(cm_vals) if cm_vals else 120.0
    min_dim = min(cm_vals) if cm_vals else 60.0

    sorted_cm = sorted(cm_vals, reverse=True)
    if len(sorted_cm) >= 2:
        area_m2 = (sorted_cm[0] * sorted_cm[1]) / 10000.0
    else:
        area_m2 = (sorted_cm[0] / 100.0) ** 2 if sorted_cm else 1.0

    lower_s = s.lower()
    is_multi = int(
        "+" in lower_s
        or any(tok in lower_s for tok in ["kursi", "set", "pintu", "formasi", "lemari", "tolet"])
    )
    return float(max_dim), float(min_dim), float(round(area_m2, 4)), is_multi


def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    """Tambahkan fitur domain furnitur dari dimensi dan deskripsi produk."""
    out = df.copy()
    if "nama_produk" not in out.columns:
        out["nama_produk"] = ""
    if "dimensi" not in out.columns:
        out["dimensi"] = "160 x 60 x 80 cm"

    parsed = out["dimensi"].apply(parse_dimension_text)
    out["dim_max_cm"] = [p[0] for p in parsed]
    out["dim_min_cm"] = [p[1] for p in parsed]
    out["dim_area_m2"] = [p[2] for p in parsed]
    out["is_multi_item_dim"] = [p[3] for p in parsed]

    combined = out["nama_produk"].astype(str) + " " + out["dimensi"].astype(str)

    out["is_sultan_or_utuh"] = combined.str.contains(
        r"sultan|utuh|solid wood|gazebo|joglo|gebyok|kamar set",
        case=False,
        regex=True,
        na=False,
    ).astype(int)

    out["is_ukir_or_premium"] = combined.str.contains(
        r"ukir|4 pintu|6 kursi|8 kursi|3211|sultan|gazebo|gebyok|kamar set|premium",
        case=False,
        regex=True,
        na=False,
    ).astype(int)

    out["jumlah_unit"] = pd.to_numeric(out["jumlah_unit"], errors="coerce").fillna(1).astype(int)
    return out


def classify_customer_tier(total_transaksi: float) -> str:
    if total_transaksi < 4_000_000:
        return "Tier 1: Ekonomis / Satuan (< Rp 4 Jt)"
    if total_transaksi <= 12_000_000:
        return "Tier 2: Menengah / Set Ruangan (Rp 4 Jt - 12 Jt)"
    return "Tier 3: Sultan / Custom Premium (> Rp 12 Jt)"


def recommend_construction(lokasi_pengiriman: str, penempatan_ruangan: str, dim_max_cm: float) -> str:
    needs_kd = (
        "luar" in str(lokasi_pengiriman).lower()
        or "sempit" in str(penempatan_ruangan).lower()
        or "lantai 2" in str(penempatan_ruangan).lower()
        or dim_max_cm >= 200
    )
    if needs_kd:
        return (
            "Disarankan konstruksi Knock-Down (bongkar pasang baut penuh) agar efisien "
            "dimuat ekspedisi dan aman melewati akses pintu atau tangga."
        )
    return "Konstruksi Paten (lem & baut) sudah memadai untuk pengiriman dan penempatan lokasi ini."