"""
Unit tests for the standalone Technical Analysis Signal & Risk Management Module (src/ta_signals).

Covers:
1. Data ingestion & validation (CSV, JSON, missing columns, NaN handling, sorting, <200 candles).
2. Technical indicator calculations (EMA 10/20/50/100/200 & MACD 12/26/9).
3. Exact 3-condition BUY and SELL signal detection on deterministic synthetic data.
4. Risk management & Position Sizing formula + zero-division guard + R:R >= 2.0 validation.
"""

from __future__ import annotations

import json
import unittest
import numpy as np
import pandas as pd

from src.ta_signals.indicators import add_technical_indicators
from src.ta_signals.ingestion import load_from_csv, load_from_json, validate_and_clean_ohlcv
from src.ta_signals.risk_sizing import build_trade_plan, enrich_signals_with_plans
from src.ta_signals.strategy import scan_signals


def _make_base_series(n: int = 260, base_price: float = 100.0, slope: float = 0.05) -> pd.DataFrame:
    dates = pd.date_range("2024-01-01", periods=n, freq="D")
    closes = [base_price + i * slope for i in range(n)]
    return pd.DataFrame(
        {
            "timestamp": dates,
            "open": [c * 0.995 for c in closes],
            "high": [c * 1.01 for c in closes],
            "low": [c * 0.99 for c in closes],
            "close": closes,
            "volume": [100_000.0] * n,
        }
    )


class TestTechnicalSignalsModule(unittest.TestCase):
    def test_ingestion_missing_columns_raises(self):
        bad_df = pd.DataFrame({"timestamp": ["2025-01-01"], "close": [100.0]})
        with self.assertRaisesRegex(ValueError, "Thiếu cột bắt buộc"):
            validate_and_clean_ohlcv(bad_df)

    def test_ingestion_cleans_nan_and_sorts_ascending(self):
        csv_text = (
            "date,open,high,low,close,volume\n"
            "2025-01-03,102,105,101,104,5000\n"
            "2025-01-01,100,103,99,101,\n"
            "2025-01-02,101,104,100,,3000\n"
            "2025-01-03,102,105,101,104,5000\n"
        )
        df, report = load_from_csv(csv_text, is_raw_text=True)
        self.assertEqual(len(df), 2)
        self.assertTrue(df["timestamp"].is_monotonic_increasing)
        self.assertEqual(df["timestamp"].iloc[0].strftime("%Y-%m-%d"), "2025-01-01")
        self.assertEqual(df["volume"].iloc[0], 0.0)
        self.assertEqual(report["dropped_rows"], 2)  # 1 NaN close + 1 duplicate
        self.assertFalse(report["has_enough_for_ema200"])

    def test_ingestion_json_formats(self):
        records = [
            {"timestamp": "2025-01-02", "open": 10, "high": 12, "low": 9, "close": 11, "volume": 100},
            {"timestamp": "2025-01-01", "open": 9, "high": 11, "low": 8, "close": 10, "volume": 200},
        ]
        df, report = load_from_json(json.dumps({"data": records}), is_raw_text=True)
        self.assertEqual(len(df), 2)
        self.assertEqual(df["close"].iloc[0], 10.0)
        self.assertEqual(report["valid_rows"], 2)

    def test_less_than_200_candles_no_crash_zero_signals(self):
        df = _make_base_series(n=120)
        df_clean, report = validate_and_clean_ohlcv(df)
        self.assertFalse(report["has_enough_for_ema200"])
        df_ind = add_technical_indicators(df_clean)
        self.assertTrue(df_ind["ema_200"].isna().all())
        _, signals, latest = scan_signals(df_ind)
        self.assertEqual(signals, [])
        self.assertFalse(latest["ready"])

    def test_exact_buy_signal_triggers_on_all_3_conditions(self):
        df = _make_base_series(n=250, base_price=100.0, slope=0.35)
        base = float(df["close"].iloc[242])
        pullback = [base - 1.5, base - 3.0, base - 4.0, base - 4.2, base - 3.8, base - 2.2]
        for offset, val in enumerate(pullback):
            i = 243 + offset
            df.loc[i, ["open", "high", "low", "close"]] = [val + 0.3, val + 0.8, val - 0.8, val]

        df.loc[249, "open"] = base - 3.5
        df.loc[249, "low"] = base - 4.0
        df.loc[249, "close"] = base + 12.0
        df.loc[249, "high"] = base + 13.0

        df_ind = add_technical_indicators(df)
        _, signals, latest = scan_signals(df_ind)

        self.assertTrue(latest["ready"])
        self.assertTrue(latest["buy_checks"]["above_5ema"])
        self.assertTrue(latest["buy_checks"]["cross_and_slope_3ema"])
        self.assertTrue(latest["buy_checks"]["macd_bullish_turn"])
        self.assertEqual(latest["signal"], "BUY")
        self.assertTrue(any(s["index"] == 249 and s["signal"] == "BUY" for s in signals))

    def test_exact_sell_signal_triggers_on_all_3_conditions(self):
        df = _make_base_series(n=250, base_price=300.0, slope=-0.35)
        base = float(df["close"].iloc[242])
        bounce = [base + 1.5, base + 3.0, base + 4.0, base + 4.2, base + 3.8, base + 2.2]
        for offset, val in enumerate(bounce):
            i = 243 + offset
            df.loc[i, ["open", "high", "low", "close"]] = [val - 0.3, val + 0.8, val - 0.8, val]

        df.loc[249, "open"] = base + 3.5
        df.loc[249, "high"] = base + 4.0
        df.loc[249, "close"] = base - 12.0
        df.loc[249, "low"] = base - 13.0

        df_ind = add_technical_indicators(df)
        _, signals, latest = scan_signals(df_ind)

        self.assertTrue(latest["ready"])
        self.assertTrue(latest["sell_checks"]["below_5ema"])
        self.assertTrue(latest["sell_checks"]["cross_and_slope_3ema"])
        self.assertTrue(latest["sell_checks"]["macd_bearish_turn"])
        self.assertEqual(latest["signal"], "SELL")
        self.assertTrue(any(s["index"] == 249 and s["signal"] == "SELL" for s in signals))

    def test_position_sizing_formula_and_edge_cases(self):
        df = _make_base_series(n=220, base_price=20_000.0, slope=50.0)
        df_ind = add_technical_indicators(df)
        idx = 219
        sig = {
            "index": idx,
            "timestamp": df_ind["timestamp"].iloc[idx].strftime("%Y-%m-%d"),
            "signal": "BUY",
            "entry_price": float(df_ind["close"].iloc[idx]),
        }

        plan = build_trade_plan(
            df=df_ind,
            signal_item=sig,
            total_capital=100_000_000.0,
            risk_pct=2.0,
            rr_ratio=2.5,
            sl_method="ema50",
            hose_lot_round=False,
        )
        risk_per_unit = abs(plan["entry_price"] - plan["stop_loss"])
        self.assertGreater(risk_per_unit, 0)
        expected_tp = plan["entry_price"] + 2.5 * risk_per_unit
        self.assertLessEqual(abs(plan["take_profit"] - expected_tp), 5.0)
        self.assertLessEqual(abs(plan["risk_amount"] - 2_000_000.0), 5_000.0)

        with self.assertRaisesRegex(ValueError, "1:2"):
            build_trade_plan(df_ind, sig, rr_ratio=1.5)

        flat_df = pd.DataFrame(
            {
                "timestamp": pd.date_range("2024-01-01", periods=210, freq="D"),
                "open": [100.0] * 210,
                "high": [100.0] * 210,
                "low": [100.0] * 210,
                "close": [100.0] * 210,
                "volume": [1000.0] * 210,
            }
        )
        flat_ind = add_technical_indicators(flat_df)
        flat_sig = {"index": 209, "timestamp": "2024-07-27", "signal": "BUY", "entry_price": 100.0}
        safe_plan = build_trade_plan(flat_ind, flat_sig, total_capital=10_000.0, risk_pct=1.0, rr_ratio=2.0)
        self.assertLess(safe_plan["stop_loss"], safe_plan["entry_price"])
        self.assertTrue(np.isfinite(safe_plan["position_size"]))


if __name__ == "__main__":
    unittest.main()
