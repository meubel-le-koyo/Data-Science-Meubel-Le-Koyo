"""Audit Dataset Gen AI, Pelatihan Model Prediksi, dan Ekspor Artefak.

Output yang dihasilkan:
- data/intent_train.csv & data/intent_test.csv (stratified 80/20, 0 overlap)
- models/price_estimator_pipeline.joblib (estimasi harga_satuan)
- models/lead_time_pipeline.joblib (estimasi lama_produksi_hari)
- models/model_metadata.json (metrik evaluasi, kategori valid, & keterbatasan model)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.metrics import (
    mean_absolute_error,
    mean_absolute_percentage_error,
    mean_squared_error,
    r2_score,
)
from sklearn.model_selection import KFold, cross_val_score, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from models.feature_engineering import (
    ALL_MODEL_FEATURES,
    BASELINE_CAT_COLS,
    BASELINE_NUM_COLS,
    engineer_features,
)


def audit_and_split_ai_datasets(data_dir: Path) -> dict:
    """Audit kualitas dataset RAG & Intent lalu buat stratified split anti-leakage."""
    faq_df = pd.read_csv(data_dir / "dataset_faq_rag.csv")
    intent_df = pd.read_csv(data_dir / "dataset_intent_classification.csv")

    clean_intent = intent_df.dropna(subset=["text", "intent"]).copy()
    clean_intent["_norm"] = clean_intent["text"].astype(str).str.strip().str.lower()
    dup_count = int(clean_intent.duplicated(subset=["_norm"]).sum())
    clean_intent = (
        clean_intent.drop_duplicates(subset=["_norm"])
        .drop(columns=["_norm"])
        .reset_index(drop=True)
    )

    # Stratified split 80/20 agar distribusi 4 kelas seimbang di train dan test
    train_df, test_df = train_test_split(
        clean_intent[["id_sample", "text", "intent"]],
        test_size=0.20,
        random_state=42,
        stratify=clean_intent["intent"],
    )
    train_df = train_df.reset_index(drop=True)
    test_df = test_df.reset_index(drop=True)

    train_texts = set(train_df["text"].astype(str).str.strip().str.lower())
    test_texts = set(test_df["text"].astype(str).str.strip().str.lower())
    overlap_count = len(train_texts.intersection(test_texts))
    if overlap_count != 0:
        raise ValueError(f"Terdeteksi kebocoran teks antara train dan test: {overlap_count} baris.")

    train_df.to_csv(data_dir / "intent_train.csv", index=False)
    test_df.to_csv(data_dir / "intent_test.csv", index=False)

    return {
        "faq_rows": int(len(faq_df)),
        "faq_nulls": int(faq_df.isna().sum().sum()),
        "intent_rows": int(len(clean_intent)),
        "intent_duplicates_removed": dup_count,
        "intent_train_rows": int(len(train_df)),
        "intent_test_rows": int(len(test_df)),
        "intent_train_test_overlap": overlap_count,
        "intent_train_distribution": train_df["intent"].value_counts().to_dict(),
        "intent_test_distribution": test_df["intent"].value_counts().to_dict(),
    }


def build_preprocessor(feature_cols: list[str]) -> ColumnTransformer:
    cat_cols = [c for c in feature_cols if c in BASELINE_CAT_COLS]
    num_cols = [c for c in feature_cols if c not in BASELINE_CAT_COLS]
    return ColumnTransformer(
        transformers=[
            ("cat", OneHotEncoder(handle_unknown="ignore", sparse_output=False), cat_cols),
            ("num", StandardScaler(), num_cols),
        ]
    )


def get_candidate_models() -> dict[str, object]:
    return {
        "Ridge Regression": Ridge(alpha=1.0),
        "Random Forest": RandomForestRegressor(
            n_estimators=250, min_samples_leaf=2, random_state=42
        ),
        "Gradient Boosting": GradientBoostingRegressor(
            n_estimators=180, learning_rate=0.06, max_depth=3, random_state=42
        ),
    }


def evaluate_task(
    df_fe: pd.DataFrame,
    target_col: str,
    idx_train: pd.Index,
    idx_test: pd.Index,
) -> tuple[list[dict], Pipeline, str, dict]:
    baseline_cols = BASELINE_CAT_COLS + BASELINE_NUM_COLS
    engineered_cols = ALL_MODEL_FEATURES

    results = []
    best_r2 = -np.inf
    best_pipe = None
    best_name = ""
    best_metrics = {}

    cv = KFold(n_splits=5, shuffle=True, random_state=42)

    for feat_label, cols in [
        ("Baseline (Raw)", baseline_cols),
        ("Engineered (+Dimensi & Spec)", engineered_cols),
    ]:
        for model_name, estimator in get_candidate_models().items():
            pipe = Pipeline(
                steps=[
                    ("preprocessor", build_preprocessor(cols)),
                    ("model", estimator),
                ]
            )
            X_train = df_fe.loc[idx_train, cols]
            y_train = df_fe.loc[idx_train, target_col]
            X_test = df_fe.loc[idx_test, cols]
            y_test = df_fe.loc[idx_test, target_col]

            cv_r2 = cross_val_score(pipe, X_train, y_train, cv=cv, scoring="r2")
            pipe.fit(X_train, y_train)
            preds = np.clip(pipe.predict(X_test), a_min=0, a_max=None)

            mae = float(mean_absolute_error(y_test, preds))
            rmse = float(np.sqrt(mean_squared_error(y_test, preds)))
            mape = float(mean_absolute_percentage_error(y_test, preds) * 100.0)
            r2 = float(r2_score(y_test, preds))
            p80_err = float(np.percentile(np.abs(y_test.values - preds), 80))

            row = {
                "feature_set": feat_label,
                "model": model_name,
                "cv_r2_mean": round(float(cv_r2.mean()), 4),
                "cv_r2_std": round(float(cv_r2.std()), 4),
                "test_mae": round(mae, 2),
                "test_rmse": round(rmse, 2),
                "test_mape_pct": round(mape, 2),
                "test_r2": round(r2, 4),
            }
            results.append(row)

            if feat_label.startswith("Engineered") and r2 > best_r2:
                best_r2 = r2
                best_pipe = pipe
                best_name = model_name
                best_metrics = {
                    **row,
                    "interval_half_width_p80": round(p80_err, 2),
                }

    return results, best_pipe, best_name, best_metrics


def run_all() -> dict:
    data_dir = ROOT_DIR / "data"
    models_dir = ROOT_DIR / "models"
    models_dir.mkdir(parents=True, exist_ok=True)

    ai_audit = audit_and_split_ai_datasets(data_dir)

    df = pd.read_csv(data_dir / "main_data.csv")
    df_fe = engineer_features(df)

    idx_train, idx_test = train_test_split(
        df_fe.index,
        test_size=0.20,
        random_state=42,
        stratify=df_fe["kategori_produk"],
    )

    price_res, price_pipe, price_best_name, price_best_metrics = evaluate_task(
        df_fe, "harga_satuan", idx_train, idx_test
    )
    lead_res, lead_pipe, lead_best_name, lead_best_metrics = evaluate_task(
        df_fe, "lama_produksi_hari", idx_train, idx_test
    )

    joblib.dump(price_pipe, models_dir / "price_estimator_pipeline.joblib")
    joblib.dump(lead_pipe, models_dir / "lead_time_pipeline.joblib")

    metadata = {
        "model_version": "mlk-pred-v1.0",
        "dataset_rows": int(len(df_fe)),
        "train_rows": int(len(idx_train)),
        "test_rows": int(len(idx_test)),
        "split_strategy": "Stratified 80/20 berdasarkan kategori_produk (random_state=42)",
        "data_source_note": (
            "Dilatih pada dataset sintetis Meubel Le' Koyo (300 transaksi). "
            "Hasil prediksi berfungsi sebagai estimasi awal (MVP) dan perlu retraining "
            "berkala setelah data transaksi riil terkumpul dari aplikasi web."
        ),
        "ai_dataset_audit": ai_audit,
        "features": ALL_MODEL_FEATURES,
        "valid_categories": {
            col: sorted(df[col].dropna().unique().tolist()) for col in BASELINE_CAT_COLS
        },
        "price_estimator": {
            "target": "harga_satuan",
            "best_model": price_best_name,
            "best_metrics": price_best_metrics,
            "comparison": price_res,
        },
        "lead_time_estimator": {
            "target": "lama_produksi_hari",
            "best_model": lead_best_name,
            "best_metrics": lead_best_metrics,
            "comparison": lead_res,
        },
        "limitations": [
            "Dataset terdiri dari 300 transaksi sintetis; pesanan Custom / Nempa dengan tingkat ukiran khusus tetap memerlukan konfirmasi harga akhir dari pemilik usaha.",
            "Fluktuasi harga bahan baku kayu jati Jepara menuntut retraining berkala setiap 3-6 bulan saat data transaksi riil terkumpul.",
            "Estimasi lama produksi belum memasukkan beban antrean bengkel real-time (misal lonjakan permintaan musiman menjelang hari raya).",
        ],
    }

    with open(models_dir / "model_metadata.json", "w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=2, ensure_ascii=False)

    return metadata


if __name__ == "__main__":
    meta = run_all()
    print("=== 1. AUDIT DATASET GEN AI ===")
    print(json.dumps(meta["ai_dataset_audit"], indent=2))
    print("\n=== 2. PERBANDINGAN MODEL: ESTIMASI HARGA SATUAN ===")
    print(pd.DataFrame(meta["price_estimator"]["comparison"]).to_string(index=False))
    print(f"Model Terbaik Harga: {meta['price_estimator']['best_model']}")
    print("\n=== 3. PERBANDINGAN MODEL: ESTIMASI LAMA PRODUKSI (HARI) ===")
    print(pd.DataFrame(meta["lead_time_estimator"]["comparison"]).to_string(index=False))
    print(f"Model Terbaik Lama Produksi: {meta['lead_time_estimator']['best_model']}")
    print("\nArtefak tersimpan di folder data/ dan models/.")