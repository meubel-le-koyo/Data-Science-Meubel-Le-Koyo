"""Ekspor pipeline Gradient Boosting (.joblib) ke JSON ringan untuk deployment Vercel.

Memungkinkan inferensi identik dengan scikit-learn hanya menggunakan Python standar
(tanpa pandas, numpy, atau scikit-learn di server produksi).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from models.feature_engineering import ALL_MODEL_FEATURES, engineer_features

MODELS_DIR = ROOT_DIR / "models"
API_DIR = ROOT_DIR / "api"


def export_gbr_pipeline(pipe) -> dict:
    pre = pipe.named_steps["preprocessor"]
    model = pipe.named_steps["model"]

    cat_encoder = pre.named_transformers_["cat"]
    num_scaler = pre.named_transformers_["num"]

    cat_cols = list(pre.transformers_[0][2])
    num_cols = list(pre.transformers_[1][2])

    init_pred = float(np.ravel(model.init_.predict(np.zeros((1, 1))))[0])
    learning_rate = float(model.learning_rate)

    trees = []
    for est_arr in model.estimators_:
        t = est_arr[0].tree_
        trees.append(
            {
                "f": [int(x) for x in t.feature.tolist()],
                "t": [round(float(x), 8) for x in t.threshold.tolist()],
                "l": [int(x) for x in t.children_left.tolist()],
                "r": [int(x) for x in t.children_right.tolist()],
                "v": [round(float(x), 8) for x in t.value.ravel().tolist()],
            }
        )

    return {
        "cat_cols": cat_cols,
        "cat_categories": [[str(v) for v in cats] for cats in cat_encoder.categories_],
        "num_cols": num_cols,
        "num_mean": [float(x) for x in num_scaler.mean_.tolist()],
        "num_scale": [float(x) for x in num_scaler.scale_.tolist()],
        "init_pred": init_pred,
        "learning_rate": learning_rate,
        "trees": trees,
    }


def predict_exported(spec: dict, row: dict) -> float:
    vec = []
    for col, cats in zip(spec["cat_cols"], spec["cat_categories"]):
        val = str(row.get(col, ""))
        for c in cats:
            vec.append(1.0 if val == c else 0.0)
    for col, mean, scale in zip(spec["num_cols"], spec["num_mean"], spec["num_scale"]):
        v = float(row.get(col, 0.0))
        vec.append((v - mean) / scale if scale != 0 else 0.0)

    pred = spec["init_pred"]
    lr = spec["learning_rate"]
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


def main() -> None:
    price_pipe = joblib.load(MODELS_DIR / "price_estimator_pipeline.joblib")
    lead_pipe = joblib.load(MODELS_DIR / "lead_time_pipeline.joblib")
    with open(MODELS_DIR / "model_metadata.json", "r", encoding="utf-8") as f:
        metadata = json.load(f)

    bundle = {
        "metadata": metadata,
        "price_model": export_gbr_pipeline(price_pipe),
        "lead_time_model": export_gbr_pipeline(lead_pipe),
    }

    # Verifikasi kecocokan prediksi terhadap scikit-learn di seluruh 300 baris data
    df_fe = engineer_features(pd.read_csv(ROOT_DIR / "data" / "main_data.csv"))
    rows = df_fe[ALL_MODEL_FEATURES].to_dict(orient="records")

    sk_price = price_pipe.predict(df_fe[ALL_MODEL_FEATURES])
    sk_lead = lead_pipe.predict(df_fe[ALL_MODEL_FEATURES])
    py_price = np.array([predict_exported(bundle["price_model"], r) for r in rows])
    py_lead = np.array([predict_exported(bundle["lead_time_model"], r) for r in rows])

    diff_price = float(np.max(np.abs(sk_price - py_price)))
    diff_lead = float(np.max(np.abs(sk_lead - py_lead)))
    assert diff_price < 1e-2, f"Selisih harga terlalu besar: {diff_price}"
    assert diff_lead < 1e-4, f"Selisih lama produksi terlalu besar: {diff_lead}"

    API_DIR.mkdir(parents=True, exist_ok=True)
    out_path = API_DIR / "exported_models.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(bundle, f, ensure_ascii=False, separators=(",", ":"))

    size_kb = out_path.stat().st_size / 1024.0
    print(f"Ekspor berhasil: {out_path} ({size_kb:.1f} KB)")
    print(f"Selisih maks vs scikit-learn -> Harga: {diff_price:.8f} IDR | Hari: {diff_lead:.8f} hari")


if __name__ == "__main__":
    main()