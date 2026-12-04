"""REST API FastAPI ringan untuk serving model prediksi Meubel Le' Koyo (Tim A26-CS019).

Kompatibel dengan Vercel Serverless Python (tanpa dependensi pandas/numpy/scikit-learn)
maupun eksekusi lokal via Uvicorn.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

BASE_DIR = Path(__file__).resolve().parent
EXPORTED_MODEL_PATH = BASE_DIR / "exported_models.json"

_BUNDLE: dict[str, Any] | None = None

_SULTAN_PATTERN = re.compile(
    r"sultan|utuh|solid wood|gazebo|joglo|gebyok|kamar set", re.IGNORECASE
)
_UKIR_PATTERN = re.compile(
    r"ukir|4 pintu|6 kursi|8 kursi|3211|sultan|gazebo|gebyok|kamar set|premium",
    re.IGNORECASE,
)


def get_bundle() -> dict[str, Any]:
    global _BUNDLE
    if _BUNDLE is None:
        if not EXPORTED_MODEL_PATH.exists():
            raise FileNotFoundError(
                "File 'api/exported_models.json' tidak ditemukan. "
                "Jalankan 'python models/export_for_vercel.py' terlebih dahulu."
            )
        with open(EXPORTED_MODEL_PATH, "r", encoding="utf-8") as f:
            _BUNDLE = json.load(f)
    return _BUNDLE


def parse_dimension_text(dim_text: str) -> tuple[float, float, float, int]:
    s = str(dim_text or "")
    nums = [float(x) for x in re.findall(r"\d+(?:\.\d+)?", s)]
    cm_vals = [n for n in nums if n >= 20] or nums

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


def build_feature_row(payload_dict: dict[str, Any]) -> dict[str, Any]:
    dim_text = str(payload_dict.get("dimensi") or "160 x 60 x 80 cm")
    nama_text = str(payload_dict.get("nama_produk") or "")
    combined = f"{nama_text} {dim_text}"

    max_dim, min_dim, area_m2, is_multi = parse_dimension_text(dim_text)

    row = dict(payload_dict)
    row["dim_max_cm"] = max_dim
    row["dim_min_cm"] = min_dim
    row["dim_area_m2"] = area_m2
    row["is_multi_item_dim"] = is_multi
    row["is_sultan_or_utuh"] = int(bool(_SULTAN_PATTERN.search(combined)))
    row["is_ukir_or_premium"] = int(bool(_UKIR_PATTERN.search(combined)))
    row["jumlah_unit"] = int(payload_dict.get("jumlah_unit", 1))
    return row


def predict_exported(spec: dict[str, Any], row: dict[str, Any]) -> float:
    vec: list[float] = []
    for col, cats in zip(spec["cat_cols"], spec["cat_categories"]):
        val = str(row.get(col, ""))
        for c in cats:
            vec.append(1.0 if val == c else 0.0)
    for col, mean, scale in zip(spec["num_cols"], spec["num_mean"], spec["num_scale"]):
        v = float(row.get(col, 0.0))
        vec.append((v - mean) / scale if scale != 0 else 0.0)

    pred = float(spec["init_pred"])
    lr = float(spec["learning_rate"])
    for tree in spec["trees"]:
        node = 0
        f = tree["f"]
        th = tree["t"]
        left = tree["l"]
        right = tree["r"]
        val = tree["v"]
        while left[node] != -1:
            node = left[node] if vec[f[node]] <= th[node] else right[node]
        pred += lr * val[node]
    return pred


def classify_customer_tier(total_transaksi: float) -> str:
    if total_transaksi < 4_000_000:
        return "Tier 1: Ekonomis / Satuan (< Rp 4 Jt)"
    if total_transaksi <= 12_000_000:
        return "Tier 2: Menengah / Set Ruangan (Rp 4 Jt - 12 Jt)"
    return "Tier 3: Sultan / Custom Premium (> Rp 12 Jt)"


def recommend_construction(
    lokasi_pengiriman: str, penempatan_ruangan: str, dim_max_cm: float
) -> str:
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


def _round_rupiah(value: float, step: int = 50_000) -> int:
    return int(round(value / step) * step)


def normalize_payload_aliases(payload_dict: dict[str, Any]) -> dict[str, Any]:
    """Normalisasi variasi penulisan umum dari Full-Stack ke nilai kanonikal data latih."""
    norm = dict(payload_dict)
    norm["kategori_produk"] = str(norm.get("kategori_produk", "")).strip()

    jp = str(norm.get("jenis_pesanan", "")).strip().lower()
    if any(k in jp for k in ("custom", "nempa")):
        norm["jenis_pesanan"] = "Custom (Nempa)"
    elif any(k in jp for k in ("standar", "stok", "ready")):
        norm["jenis_pesanan"] = "Standar (Stok Toko)"

    bk = str(norm.get("bahan_kayu", "")).strip().lower()
    if "mahoni" in bk:
        norm["bahan_kayu"] = "Kayu Mahoni Jepara"
    elif "jati" in bk:
        norm["bahan_kayu"] = "Kayu Jati Jepara"

    sk = str(norm.get("sistem_konstruksi", "")).strip().lower()
    if any(k in sk for k in ("knock", "bongkar", "baut penuh")):
        norm["sistem_konstruksi"] = "Knock-Down (Bongkar Pasang Baut Penuh)"
    elif any(k in sk for k in ("paten", "lem")):
        norm["sistem_konstruksi"] = "Paten (Lem & Baut)"

    pr = str(norm.get("penempatan_ruangan", "")).strip().lower()
    if any(k in pr for k in ("lantai 2", "tingkat", "lantai atas")):
        norm["penempatan_ruangan"] = "Lantai 2 (Rumah Bertingkat)"
    elif "sempit" in pr:
        norm["penempatan_ruangan"] = "Ruangan Akses Pintu Sempit"
    elif any(k in pr for k in ("lantai 1", "lantai bawah")):
        norm["penempatan_ruangan"] = "Lantai 1"

    lp = str(norm.get("lokasi_pengiriman", "")).strip().lower()
    if "luar" in lp:
        norm["lokasi_pengiriman"] = "Luar Kota Jambi"
    elif "jambi" in lp or "dalam kota" in lp:
        norm["lokasi_pengiriman"] = "Kota Jambi"

    return norm


app = FastAPI(
    title="Meubel Le' Koyo Prediction API",
    description=(
        "Layanan REST API Data Science (Tim A26-CS019) untuk estimasi harga furnitur "
        "dan lama produksi (lead time) yang terintegrasi dengan backend Express Meubel Le' Koyo."
    ),
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class PredictionRequest(BaseModel):
    kategori_produk: str = Field(..., min_length=2)
    nama_produk: str = Field(default="")
    jenis_pesanan: str = Field(default="Standar (Stok Toko)", min_length=2)
    bahan_kayu: str = Field(default="Kayu Jati Jepara", min_length=2)
    dimensi: str = Field(default="160 x 60 x 80 cm", min_length=2)
    sistem_konstruksi: str = Field(default="Paten (Lem & Baut)", min_length=2)
    penempatan_ruangan: str = Field(default="Lantai 1", min_length=2)
    lokasi_pengiriman: str = Field(default="Kota Jambi", min_length=2)
    jumlah_unit: int = Field(default=1, ge=1, le=50)

    model_config = {
        "json_schema_extra": {
            "example": {
                "kategori_produk": "Kursi Tamu",
                "nama_produk": "Kursi Tamu Sudut Minimalis Jati",
                "jenis_pesanan": "Standar (Stok Toko)",
                "bahan_kayu": "Kayu Jati Jepara",
                "dimensi": "240 x 180 cm + Meja Tamu",
                "sistem_konstruksi": "Paten (Lem & Baut)",
                "penempatan_ruangan": "Lantai 1",
                "lokasi_pengiriman": "Luar Kota Jambi",
                "jumlah_unit": 1,
            }
        }
    }


@app.get("/", tags=["System"])
def root() -> dict[str, str]:
    return {
        "service": "Meubel Le' Koyo Prediction API",
        "docs": "/docs",
        "health": "/health",
        "predict_endpoint": "/api/v1/predict",
    }


@app.get("/health", tags=["System"])
def health_check() -> dict[str, Any]:
    try:
        meta = get_bundle()["metadata"]
    except Exception as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    return {
        "status": "ok",
        "model_ready": True,
        "model_version": meta.get("model_version", "unknown"),
        "price_model": meta["price_estimator"]["best_model"],
        "lead_time_model": meta["lead_time_estimator"]["best_model"],
    }


@app.get("/api/v1/model-info", tags=["Metadata"])
def get_model_info() -> dict[str, Any]:
    try:
        meta = get_bundle()["metadata"]
    except Exception as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    return {
        "model_version": meta["model_version"],
        "dataset_rows": meta["dataset_rows"],
        "split_strategy": meta["split_strategy"],
        "valid_categories": meta["valid_categories"],
        "price_estimator": {
            "best_model": meta["price_estimator"]["best_model"],
            "best_metrics": meta["price_estimator"]["best_metrics"],
        },
        "lead_time_estimator": {
            "best_model": meta["lead_time_estimator"]["best_model"],
            "best_metrics": meta["lead_time_estimator"]["best_metrics"],
        },
        "data_source_note": meta["data_source_note"],
        "limitations": meta["limitations"],
    }


@app.post("/api/v1/predict", tags=["Prediction"])
def predict_order(payload: PredictionRequest) -> dict[str, Any]:
    try:
        bundle = get_bundle()
    except Exception as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc

    meta = bundle["metadata"]
    payload_dict = normalize_payload_aliases(payload.model_dump())

    allowed_categories = meta.get("valid_categories", {}).get("kategori_produk", [])
    if allowed_categories and payload_dict["kategori_produk"] not in allowed_categories:
        raise HTTPException(
            status_code=422,
            detail={
                "error": "kategori_out_of_distribution",
                "message": (
                    f"Kategori '{payload_dict['kategori_produk']}' belum tercakup dalam data latih model. "
                    "Untuk produk katalog baru (seperti Cermin, Mimbar, Podium, atau Meja Rias), "
                    "gunakan harga acuan katalog tetap atau konfirmasi langsung ke WhatsApp Pak Nanang."
                ),
                "valid_kategori_produk": allowed_categories,
            },
        )

    warnings: list[str] = []
    for col, allowed in meta.get("valid_categories", {}).items():
        if col == "kategori_produk":
            continue
        val = payload_dict.get(col)
        if val not in allowed:
            warnings.append(
                f"Nilai '{val}' pada kolom '{col}' belum ada di data latih; "
                "estimasi tetap dihitung tetapi akurasinya dapat berkurang."
            )

    try:
        row = build_feature_row(payload_dict)

        raw_unit_price = max(500_000.0, predict_exported(bundle["price_model"], row))
        est_unit_price = max(500_000, _round_rupiah(raw_unit_price, step=50_000))
        est_total_price = int(est_unit_price * payload.jumlah_unit)

        p80_price = float(
            meta["price_estimator"]["best_metrics"].get("interval_half_width_p80", 1_000_000)
        )
        total_margin = max(100_000, _round_rupiah(p80_price * payload.jumlah_unit, step=50_000))
        min_total_price = max(500_000 * payload.jumlah_unit, est_total_price - total_margin)
        max_total_price = est_total_price + total_margin

        raw_lead_days = max(1.0, predict_exported(bundle["lead_time_model"], row))
        est_lead_days = max(1, int(round(raw_lead_days)))
        p80_days = float(
            meta["lead_time_estimator"]["best_metrics"].get("interval_half_width_p80", 2.0)
        )
        days_margin = max(1, int(round(p80_days)))
        min_lead_days = max(1, est_lead_days - days_margin)
        max_lead_days = est_lead_days + days_margin

        tier = classify_customer_tier(est_total_price)
        construction_advice = recommend_construction(
            payload_dict["lokasi_pengiriman"],
            payload_dict["penempatan_ruangan"],
            float(row["dim_max_cm"]),
        )
    except Exception as exc:
        raise HTTPException(
            status_code=500, detail=f"Gagal memproses prediksi pada server model: {exc}"
        ) from exc

    return {
        "status": "success",
        "model_version": meta["model_version"],
        "input_summary": {
            "kategori_produk": payload_dict["kategori_produk"],
            "jenis_pesanan": payload_dict["jenis_pesanan"],
            "bahan_kayu": payload_dict["bahan_kayu"],
            "dimensi": payload_dict["dimensi"],
            "jumlah_unit": payload_dict["jumlah_unit"],
            "lokasi_pengiriman": payload_dict["lokasi_pengiriman"],
        },
        "prediction": {
            "estimasi_harga_satuan_idr": est_unit_price,
            "estimasi_total_harga_idr": est_total_price,
            "rentang_total_harga_idr": {
                "min": min_total_price,
                "max": max_total_price,
            },
            "estimasi_lama_produksi_hari": est_lead_days,
            "rentang_lama_produksi_hari": {
                "min": min_lead_days,
                "max": max_lead_days,
            },
            "customer_tier": tier,
            "rekomendasi_konstruksi": construction_advice,
        },
        "warnings": warnings,
        "disclaimer": (
            "Hasil ini merupakan estimasi awal berbasis data simulasi historis. "
            "Harga final dan jadwal pengerjaan ditetapkan melalui konfirmasi pemilik Meubel Le' Koyo."
        ),
    }