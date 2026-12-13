"""
Layer 3: Automated Signal Generation Strategy (5-EMA + MACD).

Strict 3-condition rules for BUY and SELL:

BUY Signal at candle t:
1. Price position: Close[t] > all 5 EMAs (10, 20, 50, 100, 200).
2. Price action & short-term trend:
   - Candle crosses above EMA 10, 20, 50 simultaneously (Open[t] or Close[t-1]
     was below at least one of EMA 10, 20, 50, and Close[t] > all three).
   - All 3 EMAs (10, 20, 50) are sloping up (EMA[t] > EMA[t-1]).
3. Momentum (MACD): Turns from bearish to bullish at candle t
   (Histogram <= 0 -> > 0 OR MACD crosses above Signal).

SELL Signal at candle t: exact symmetric inverse.
"""

from __future__ import annotations

from typing import Any, Dict, List, Tuple

import numpy as np
import pandas as pd


def _is_valid_row(df: pd.DataFrame, idx: int) -> bool:
    """Check that all required indicator values at idx and idx-1 are finite."""
    if idx < 1:
        return False
    req_cols = (
        "open",
        "close",
        "ema_10",
        "ema_20",
        "ema_50",
        "ema_100",
        "ema_200",
        "macd",
        "macd_signal",
        "macd_hist",
    )
    for col in req_cols:
        if pd.isna(df[col].iloc[idx]) or pd.isna(df[col].iloc[idx - 1]):
            return False
    return True


def evaluate_candle_conditions(df: pd.DataFrame, idx: int) -> Dict[str, Any]:
    """Evaluate all 3 BUY and 3 SELL conditions at a single candle index."""
    if not _is_valid_row(df, idx):
        return {
            "ready": False,
            "buy_signal": False,
            "sell_signal": False,
            "buy_checks": {
                "above_5ema": False,
                "cross_and_slope_3ema": False,
                "macd_bullish_turn": False,
            },
            "sell_checks": {
                "below_5ema": False,
                "cross_and_slope_3ema": False,
                "macd_bearish_turn": False,
            },
        }

    cur = df.iloc[idx]
    prev = df.iloc[idx - 1]

    c_open = float(cur["open"])
    c_close = float(cur["close"])
    p_close = float(prev["close"])

    e10, e20, e50, e100, e200 = (
        float(cur["ema_10"]),
        float(cur["ema_20"]),
        float(cur["ema_50"]),
        float(cur["ema_100"]),
        float(cur["ema_200"]),
    )
    pe10, pe20, pe50 = (
        float(prev["ema_10"]),
        float(prev["ema_20"]),
        float(prev["ema_50"]),
    )

    macd_cur, sig_cur, hist_cur = float(cur["macd"]), float(cur["macd_signal"]), float(cur["macd_hist"])
    macd_prev, sig_prev, hist_prev = float(prev["macd"]), float(prev["macd_signal"]), float(prev["macd_hist"])

    # --- BUY CONDITIONS ---
    buy_above_5ema = c_close > max(e10, e20, e50, e100, e200)
    buy_was_below_any_3ema = (
        (c_open < e10 or c_open < e20 or c_open < e50)
        or (p_close < pe10 or p_close < pe20 or p_close < pe50)
    )
    buy_above_3ema = c_close > max(e10, e20, e50)
    buy_3ema_sloping_up = (e10 > pe10) and (e20 > pe20) and (e50 > pe50)
    buy_cross_and_slope = buy_was_below_any_3ema and buy_above_3ema and buy_3ema_sloping_up
    buy_macd_turn = (hist_prev <= 0.0 and hist_cur > 0.0) or (
        macd_prev <= sig_prev and macd_cur > sig_cur
    )

    # --- SELL CONDITIONS ---
    sell_below_5ema = c_close < min(e10, e20, e50, e100, e200)
    sell_was_above_any_3ema = (
        (c_open > e10 or c_open > e20 or c_open > e50)
        or (p_close > pe10 or p_close > pe20 or p_close > pe50)
    )
    sell_below_3ema = c_close < min(e10, e20, e50)
    sell_3ema_sloping_down = (e10 < pe10) and (e20 < pe20) and (e50 < pe50)
    sell_cross_and_slope = sell_was_above_any_3ema and sell_below_3ema and sell_3ema_sloping_down
    sell_macd_turn = (hist_prev >= 0.0 and hist_cur < 0.0) or (
        macd_prev >= sig_prev and macd_cur < sig_cur
    )

    buy_signal = bool(buy_above_5ema and buy_cross_and_slope and buy_macd_turn)
    sell_signal = bool(sell_below_5ema and sell_cross_and_slope and sell_macd_turn)

    return {
        "ready": True,
        "buy_signal": buy_signal,
        "sell_signal": sell_signal,
        "buy_checks": {
            "above_5ema": bool(buy_above_5ema),
            "cross_and_slope_3ema": bool(buy_cross_and_slope),
            "macd_bullish_turn": bool(buy_macd_turn),
        },
        "sell_checks": {
            "below_5ema": bool(sell_below_5ema),
            "cross_and_slope_3ema": bool(sell_cross_and_slope),
            "macd_bearish_turn": bool(sell_macd_turn),
        },
    }


def scan_signals(df: pd.DataFrame) -> Tuple[pd.DataFrame, List[Dict[str, Any]], Dict[str, Any]]:
    """
    Scan the entire OHLCV+indicator DataFrame for BUY and SELL signals.

    Returns:
      - enriched DataFrame with 'signal' column ('BUY', 'SELL', or None)
      - list of raw signal dicts (oldest -> newest)
      - latest_candle_status dict for UI diagnostics
    """
    out = df.copy()
    signals: List[Dict[str, Any]] = []
    signal_col: List[Any] = [None] * len(out)

    for idx in range(1, len(out)):
        res = evaluate_candle_conditions(out, idx)
        if not res["ready"]:
            continue

        sig_type = None
        if res["buy_signal"]:
            sig_type = "BUY"
        elif res["sell_signal"]:
            sig_type = "SELL"

        if sig_type:
            signal_col[idx] = sig_type
            row = out.iloc[idx]
            ts_str = (
                row["timestamp"].strftime("%Y-%m-%d %H:%M")
                if row["timestamp"].hour != 0 or row["timestamp"].minute != 0
                else row["timestamp"].strftime("%Y-%m-%d")
            )
            signals.append(
                {
                    "index": int(idx),
                    "timestamp": ts_str,
                    "signal": sig_type,
                    "entry_price": float(row["close"]),
                    "ema_10": float(row["ema_10"]),
                    "ema_20": float(row["ema_20"]),
                    "ema_50": float(row["ema_50"]),
                    "ema_100": float(row["ema_100"]),
                    "ema_200": float(row["ema_200"]),
                    "macd": float(row["macd"]),
                    "macd_signal": float(row["macd_signal"]),
                    "macd_hist": float(row["macd_hist"]),
                    "atr_14": float(row["atr_14"]) if pd.notna(row["atr_14"]) else np.nan,
                }
            )

    out["signal"] = signal_col

    # Latest closed candle diagnostic
    latest_idx = len(out) - 1
    latest_eval = evaluate_candle_conditions(out, latest_idx) if latest_idx >= 1 else {"ready": False}
    latest_row = out.iloc[latest_idx]
    latest_ts = (
        latest_row["timestamp"].strftime("%Y-%m-%d %H:%M")
        if latest_row["timestamp"].hour != 0 or latest_row["timestamp"].minute != 0
        else latest_row["timestamp"].strftime("%Y-%m-%d")
    )

    latest_status = {
        "timestamp": latest_ts,
        "close": float(latest_row["close"]),
        "ready": bool(latest_eval.get("ready", False)),
        "signal": "BUY"
        if latest_eval.get("buy_signal")
        else ("SELL" if latest_eval.get("sell_signal") else "NONE"),
        "buy_checks": latest_eval.get("buy_checks", {}),
        "sell_checks": latest_eval.get("sell_checks", {}),
    }

    return out, signals, latest_status
