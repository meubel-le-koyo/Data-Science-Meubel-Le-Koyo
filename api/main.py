"""REST API FastAPI untuk serving model prediksi Meubel Le' Koyo (Tim A26-CS019).

Endpoint utama:
- GET  /health             : Cek status layanan dan kesiapan model
- GET  /api/v1/model-info  : Daftar kategori valid, metrik evaluasi, dan keterbatasan model
- POST /api/v1/predict     : Prediksi estimasi harga satuan, total, lama produksi, & rekomendasi
- GET  /docs               : Dokumentasi interaktif Swagger UI bawaan FastAPI
"""
from __future__ import annotations

import json
import sys
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any

import joblib
import numpy as np
import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from models.feature_engineering import (
    ALL_MODEL_FEATURES,
    classify_customer_tier,
    engineer_features,
    recommend_construction,
)

MODELS_DIR = ROOT_DIR / "models"
PRICE_MODEL_PATH = MODELS_DIR / "price_estimator_pipeline.joblib"
LEAD_MODEL_PATH = MODELS_DIR / "lead_time_pipeline.joblib"
METADATA_PATH = MODELS_DIR / "model_metadata.json"

MODEL_STORE: dict[str, Any] = {
    "price_pipe": None,
    "lead_pipe": None,
    "metadata": None,
}


def load_artifacts() -> None:
    """Muat artefak model .joblib dan metadata evaluasi ke memori saat server dimulai."""
    missing = [p.name for p in [PRICE_MODEL_PATH, LEAD_MODEL_PATH, METADATA_PATH] if not p.exists()]
    if missing:
        raise FileNotFoundError(
            f"Artefak model tidak ditemukan di folder models/: {', '.join(missing)}. "
            "Jalankan 'python models/train_models.py' terlebih dahulu."
        )

    MODEL_STORE["price_pipe"] = joblib.load(PRICE_MODEL_PATH)
    MODEL_STORE["lead_pipe"] = joblib.load(LEAD_MODEL_PATH)
    with open(METADATA_PATH, "r", encoding="utf-8") as f:
        MODEL_STORE["metadata"] = json.load(f)


@asynccontextmanager
async def lifespan(app: FastAPI):
    load_artifacts()
    yield
    MODEL_STORE.clear()


app = FastAPI(
    title="Meubel Le' Koyo Prediction API",
    description=(
        "Layanan REST API Data Science (Tim A26-CS019) untuk estimasi harga furnitur "
        "dan lama produksi (lead time) yang terintegrasi dengan backend Express Meubel Le' Koyo."
    ),
    version="1.0.0",
    lifespan=lifespan,
)

# Mengizinkan permintaan dari backend Express / frontend lokal maupun produksi
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class PredictionRequest(BaseModel):
    kategori_produk: str = Field(
        ...,
        min_length=2,
        description="Kategori produk furnitur (lihat GET /api/v1/model-info untuk daftar nilai valid).",
    )
    nama_produk: str = Field(
        default="",
        description="Nama atau deskripsi singkat produk (opsional, membantu deteksi item premium/ukir).",
    )
    jenis_pesanan: str = Field(
        default="Standar (Stok Toko)",
        min_length=2,
        description="Jenis pesanan: 'Standar (Stok Toko)' atau 'Custom (Nempa)'.",
    )
    bahan_kayu: str = Field(
        default="Kayu Jati Jepara",
        min_length=2,
        description="Jenis kayu: 'Kayu Jati Jepara' atau 'Kayu Mahoni Jepara'.",
    )
    dimensi: str = Field(
        default="160 x 60 x 80 cm",
        min_length=2,
        description="Ukuran fisik produk dalam cm, misal '240 x 180 cm + Meja Tamu'.",
    )
    sistem_konstruksi: str = Field(
        default="Paten (Lem & Baut)",
        min_length=2,
        description="'Paten (Lem & Baut)' atau 'Knock-Down (Bongkar Pasang Baut Penuh)'.",
    )
    penempatan_ruangan: str = Field(
        default="Lantai 1",
        min_length=2,
        description="'Lantai 1', 'Lantai 2 (Rumah Bertingkat)', atau 'Ruangan Akses Pintu Sempit'.",
    )
    lokasi_pengiriman: str = Field(
        default="Kota Jambi",
        min_length=2,
        description="'Kota Jambi' atau 'Luar Kota Jambi'.",
    )
    jumlah_unit: int = Field(
        default=1,
        ge=1,
        le=50,
        description="Jumlah unit atau set yang dipesan (1 - 50).",
    )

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


def _round_rupiah(value: float, step: int = 50_000) -> int:
    return int(round(value / step) * step)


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
    ready = MODEL_STORE.get("price_pipe") is not None and MODEL_STORE.get("lead_pipe") is not None
    if not ready:
        raise HTTPException(status_code=503, detail="Model prediksi belum termuat di server.")
    meta = MODEL_STORE["metadata"]
    return {
        "status": "ok",
        "model_ready": True,
        "model_version": meta.get("model_version", "unknown"),
        "price_model": meta["price_estimator"]["best_model"],
        "lead_time_model": meta["lead_time_estimator"]["best_model"],
    }


@app.get("/api/v1/model-info", tags=["Metadata"])
def get_model_info() -> dict[str, Any]:
    meta = MODEL_STORE.get("metadata")
    if meta is None:
        raise HTTPException(status_code=503, detail="Metadata model belum tersedia.")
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
    price_pipe = MODEL_STORE.get("price_pipe")
    lead_pipe = MODEL_STORE.get("lead_pipe")
    meta = MODEL_STORE.get("metadata")

    if price_pipe is None or lead_pipe is None or meta is None:
        raise HTTPException(status_code=503, detail="Layanan model sedang tidak siap.")

    # Catat peringatan jika ada nilai kategori di luar data latih (tetap diproses aman)
    warnings: list[str] = []
    valid_cats: dict[str, list[str]] = meta.get("valid_categories", {})
    payload_dict = payload.model_dump()
    for col, allowed in valid_cats.items():
        val = payload_dict.get(col)
        if val not in allowed:
            warnings.append(
                f"Nilai '{val}' pada kolom '{col}' belum ada di data latih; "
                "estimasi tetap dihitung tetapi akurasinya dapat berkurang."
            )

    try:
        df_raw = pd.DataFrame([payload_dict])
        df_fe = engineer_features(df_raw)
        X_infer = df_fe[ALL_MODEL_FEATURES]

        raw_unit_price = float(np.clip(price_pipe.predict(X_infer)[0], 500_000, None))
        est_unit_price = max(500_000, _round_rupiah(raw_unit_price, step=50_000))
        est_total_price = int(est_unit_price * payload.jumlah_unit)

        p80_price = float(
            meta["price_estimator"]["best_metrics"].get("interval_half_width_p80", 1_000_000)
        )
        total_margin = max(100_000, _round_rupiah(p80_price * payload.jumlah_unit, step=50_000))
        min_total_price = max(500_000 * payload.jumlah_unit, est_total_price - total_margin)
        max_total_price = est_total_price + total_margin

        raw_lead_days = float(np.clip(lead_pipe.predict(X_infer)[0], 1.0, None))
        est_lead_days = max(1, int(round(raw_lead_days)))
        p80_days = float(
            meta["lead_time_estimator"]["best_metrics"].get("interval_half_width_p80", 2.0)
        )
        days_margin = max(1, int(round(p80_days)))
        min_lead_days = max(1, est_lead_days - days_margin)
        max_lead_days = est_lead_days + days_margin

        dim_max_cm = float(df_fe["dim_max_cm"].iloc[0])
        tier = classify_customer_tier(est_total_price)
        construction_advice = recommend_construction(
            payload.lokasi_pengiriman,
            payload.penempatan_ruangan,
            dim_max_cm,
        )
    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Gagal memproses prediksi pada server model: {exc}",
        ) from exc

    return {
        "status": "success",
        "model_version": meta["model_version"],
        "input_summary": {
            "kategori_produk": payload.kategori_produk,
            "jenis_pesanan": payload.jenis_pesanan,
            "bahan_kayu": payload.bahan_kayu,
            "dimensi": payload.dimensi,
            "jumlah_unit": payload.jumlah_unit,
            "lokasi_pengiriman": payload.lokasi_pengiriman,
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