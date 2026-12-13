"""
Intrinsic Fair Value Estimation & Plain-Language Explanation Engine.
Uses the trained Fundamental Valuation Model (models/valuation_model.pkl) to estimate
Fair Value, Confidence Band, Margin of Safety (Upside %), and Buy/Hold/Caution signals.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Optional

import joblib
import numpy as np
import pandas as pd

from src.preprocessing import FUNDAMENTAL_FEATURES, TARGET_COL

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODELS_DIR = PROJECT_ROOT / "models"
PROCESSED_PATH = PROJECT_ROOT / "data" / "processed" / "hose_banks_clean.csv"

BUY_THRESHOLD_PCT = 15.0
OVERVALUED_THRESHOLD_PCT = -10.0


def classify_signal(upside_pct: float) -> Dict[str, str]:
    """Map Upside % (Margin of Safety) to investor-friendly signal."""
    if upside_pct >= BUY_THRESHOLD_PCT:
        return {"code": "BUY", "label": "Định giá rẻ — Khuyến nghị Mua", "short_label": "MUA"}
    if upside_pct <= OVERVALUED_THRESHOLD_PCT:
        return {"code": "CAUTION", "label": "Định giá cao — Thận trọng", "short_label": "THẬN TRỌNG"}
    return {"code": "HOLD", "label": "Định giá hợp lý — Nắm giữ", "short_label": "GIỮ"}


def build_plain_reasons(row: pd.Series, sector_medians: Dict[str, float]) -> List[str]:
    """Generate 3-4 clear, jargon-free Vietnamese reasons explaining a bank's valuation."""
    reasons: List[str] = []

    roe = float(row.get("roe_pct", 0.0))
    med_roe = sector_medians.get("roe_pct", 17.0)
    if roe >= med_roe + 2.0:
        reasons.append(f"Hiệu quả sinh lời ROE đạt {roe:.1f}%, vượt trội so với trung bình ngành ({med_roe:.1f}%).")
    elif roe <= med_roe - 3.0:
        reasons.append(f"ROE hiện ở mức {roe:.1f}%, thấp hơn mặt bằng trung bình ngành ({med_roe:.1f}%).")
    else:
        reasons.append(f"ROE ổn định ở mức {roe:.1f}%, tương đương mặt bằng chung ngành ({med_roe:.1f}%).")

    pb = float(row["close"]) / max(float(row["bvps"]), 1.0)
    med_pb = sector_medians.get("pb", 1.3)
    if pb < 1.0:
        reasons.append(f"Thị giá đang giao dịch dưới giá trị sổ sách (P/B = {pb:.2f}x so với trung bình ngành {med_pb:.2f}x).")
    elif pb < med_pb * 0.9:
        reasons.append(f"Mức định giá P/B = {pb:.2f}x đang chiết khấu nhẹ so với trung bình ngành ({med_pb:.2f}x).")
    else:
        reasons.append(f"Định giá P/B = {pb:.2f}x (trung bình ngành {med_pb:.2f}x), phản ánh kỳ vọng cao từ thị trường.")

    growth = float(row.get("profit_growth_pct", 0.0))
    if growth >= 15.0:
        reasons.append(f"Lợi nhuận 4 quý gần nhất tăng trưởng mạnh +{growth:.1f}% so với cùng kỳ.")
    elif growth <= -5.0:
        reasons.append(f"Lợi nhuận 4 quý gần nhất suy giảm {growth:.1f}% so với cùng kỳ, cần theo dõi thêm.")
    else:
        reasons.append(f"Lợi nhuận 4 quý gần nhất duy trì mức thay đổi {growth:+.1f}% so với cùng kỳ.")

    nim = float(row.get("nim_pct", 0.0))
    med_nim = sector_medians.get("nim_pct", 3.2)
    if nim > 0:
        if nim >= med_nim:
            reasons.append(f"Biên lãi ròng (NIM) đạt {nim:.2f}%, cao hơn mức trung vị ngành ({med_nim:.2f}%).")
        else:
            reasons.append(f"Biên lãi ròng (NIM) ở mức {nim:.2f}% (trung vị ngành {med_nim:.2f}%).")

    return reasons[:4]


class ValuationEngine:
    """Computes Fair Value, Confidence Band, and Upside % for HOSE banks."""

    def __init__(self, models_dir: Path = MODELS_DIR) -> None:
        self.model = joblib.load(models_dir / "valuation_model.pkl")
        rf_path = models_dir / "valuation_rf_model.pkl"
        self.rf_model = joblib.load(rf_path) if rf_path.exists() else None
        self.features = FUNDAMENTAL_FEATURES

    def score_dataframe(self, df: pd.DataFrame) -> pd.DataFrame:
        """Add fair_value, fair_value_low, fair_value_high, upside_pct, and signal_code columns."""
        out = df.copy()
        X = out[self.features]
        preds = np.clip(self.model.predict(X), a_min=3000.0, a_max=None)
        out["fair_value"] = np.round(preds, -1)

        # Confidence band (±10% around Fair Value, calibrated from RF tree dispersion if available)
        if self.rf_model is not None:
            rf_est = self.rf_model.named_steps["model"]
            X_imp = self.rf_model.named_steps["imputer"].transform(X)
            tree_preds = np.vstack([t.predict(X_imp) for t in rf_est.estimators_])
            half_band = np.clip(np.percentile(tree_preds, 75, axis=0) - np.percentile(tree_preds, 25, axis=0), 0.06 * preds, 0.16 * preds)
        else:
            half_band = 0.10 * preds

        out["fair_value_low"] = np.round(np.clip(preds - half_band, 2500.0, None), -1)
        out["fair_value_high"] = np.round(preds + half_band, -1)
        out["upside_pct"] = np.round(((out["fair_value"] - out[TARGET_COL]) / out[TARGET_COL]) * 100.0, 2)
        out["signal_code"] = out["upside_pct"].apply(lambda u: classify_signal(u)["code"])
        out["signal_short"] = out["upside_pct"].apply(lambda u: classify_signal(u)["short_label"])
        return out
