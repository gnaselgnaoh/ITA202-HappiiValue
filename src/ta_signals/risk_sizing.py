"""
Layer 4: Risk Management, Stop-Loss, Take-Profit & Position Sizing.

Implements exact Risk-Based Position Sizing:
    Position Size = (Total Capital * Risk %) / |Entry - Stop Loss|

Guards against division-by-zero (Entry == SL), invalid R:R (< 2.0),
and negative/zero capital.
"""

from __future__ import annotations

from typing import Any, Dict, List, Literal

import numpy as np
import pandas as pd

StopLossMethod = Literal["ema50", "atr", "swing"]


def _compute_technical_sl(
    df: pd.DataFrame,
    idx: int,
    signal_type: str,
    entry_price: float,
    sl_method: StopLossMethod = "ema50",
    atr_mult: float = 1.5,
    swing_lookback: int = 10,
) -> tuple[float, str]:
    """
    Determine technical Stop-Loss price for BUY or SELL.
    Always ensures SL is strictly on the protective side of Entry (never Entry == SL).
    """
    row = df.iloc[idx]
    atr_val = float(row["atr_14"]) if pd.notna(row.get("atr_14")) and float(row["atr_14"]) > 0 else entry_price * 0.02
    ema50 = float(row["ema_50"]) if pd.notna(row.get("ema_50")) else np.nan

    start_i = max(0, idx - swing_lookback + 1)
    swing_low = float(df["low"].iloc[start_i : idx + 1].min())
    swing_high = float(df["high"].iloc[start_i : idx + 1].max())

    chosen_label = ""
    sl = np.nan

    if signal_type == "BUY":
        if sl_method == "ema50" and np.isfinite(ema50) and ema50 < entry_price * 0.999:
            sl = ema50 * 0.995
            chosen_label = "Dưới EMA 50 (-0.5% đệm)"
        elif sl_method == "swing" and swing_low < entry_price * 0.999:
            sl = swing_low * 0.997
            chosen_label = f"Dưới đáy {swing_lookback} nến gần nhất"
        else:
            sl = entry_price - atr_mult * atr_val
            chosen_label = f"Theo ATR(14) x {atr_mult:.1f}"

        # Final safety clamp: SL must be strictly below Entry and > 0
        if not np.isfinite(sl) or sl >= entry_price * 0.998:
            sl = entry_price - max(atr_mult * atr_val, entry_price * 0.02)
            chosen_label = "Dự phòng ATR / -2% (tránh SL trùng Entry)"
        sl = max(sl, entry_price * 0.5)
    else:  # SELL
        if sl_method == "ema50" and np.isfinite(ema50) and ema50 > entry_price * 1.001:
            sl = ema50 * 1.005
            chosen_label = "Trên EMA 50 (+0.5% đệm)"
        elif sl_method == "swing" and swing_high > entry_price * 1.001:
            sl = swing_high * 1.003
            chosen_label = f"Trên đỉnh {swing_lookback} nến gần nhất"
        else:
            sl = entry_price + atr_mult * atr_val
            chosen_label = f"Theo ATR(14) x {atr_mult:.1f}"

        # Final safety clamp: SL must be strictly above Entry
        if not np.isfinite(sl) or sl <= entry_price * 1.002:
            sl = entry_price + max(atr_mult * atr_val, entry_price * 0.02)
            chosen_label = "Dự phòng ATR / +2% (tránh SL trùng Entry)"

    return float(sl), chosen_label


def build_trade_plan(
    df: pd.DataFrame,
    signal_item: Dict[str, Any],
    total_capital: float = 100_000_000.0,
    risk_pct: float = 1.5,
    rr_ratio: float = 2.0,
    sl_method: StopLossMethod = "ema50",
    hose_lot_round: bool = False,
) -> Dict[str, Any]:
    """
    Build a complete risk-managed trade plan for a single BUY or SELL signal.

    Formula:
        Position Size = (Total Capital * Risk %) / |Entry - Stop Loss|
    """
    if total_capital <= 0:
        raise ValueError("Tổng vốn tài khoản phải lớn hơn 0.")
    if risk_pct <= 0 or risk_pct > 25:
        raise ValueError("Phần trăm rủi ro mỗi lệnh phải nằm trong khoảng (0%, 25%].")
    if rr_ratio < 2.0:
        raise ValueError("Tỷ lệ Risk : Reward (R:R) tối thiểu là 1:2 (nhập >= 2.0).")

    idx = int(signal_item["index"])
    sig_type = str(signal_item["signal"]).upper()
    entry = float(signal_item["entry_price"])

    stop_loss, sl_reason = _compute_technical_sl(
        df=df,
        idx=idx,
        signal_type=sig_type,
        entry_price=entry,
        sl_method=sl_method,
    )

    risk_per_unit = abs(entry - stop_loss)
    if risk_per_unit <= 1e-9:
        # Zero-division guard (should never trigger thanks to _compute_technical_sl clamp)
        return {
            **signal_item,
            "stop_loss": round(stop_loss, 4),
            "sl_method_label": sl_reason,
            "take_profit": round(entry, 4),
            "rr_ratio": float(rr_ratio),
            "risk_per_unit": 0.0,
            "sl_distance_pct": 0.0,
            "tp_distance_pct": 0.0,
            "position_size": 0.0,
            "position_size_formula": 0.0,
            "position_value": 0.0,
            "risk_amount": 0.0,
            "reward_amount": 0.0,
            "capital_capped": False,
            "note": "Bỏ qua: Khoảng cách Entry - SL bằng 0 (bảo vệ chia cho 0).",
        }

    if sig_type == "BUY":
        take_profit = entry + rr_ratio * risk_per_unit
    else:
        take_profit = max(0.0, entry - rr_ratio * risk_per_unit)

    max_risk_amount = total_capital * (risk_pct / 100.0)
    position_size_formula = max_risk_amount / risk_per_unit

    # Optional HOSE 100-share lot rounding & spot cash cap
    capital_capped = False
    if hose_lot_round:
        max_affordable_qty = total_capital / entry
        qty_used = min(position_size_formula, max_affordable_qty)
        if position_size_formula > max_affordable_qty:
            capital_capped = True
        position_size = float(int(qty_used // 100) * 100)
    else:
        position_size = float(position_size_formula)

    actual_risk_amount = position_size * risk_per_unit
    reward_per_unit = abs(take_profit - entry)
    actual_reward_amount = position_size * reward_per_unit
    position_value = position_size * entry

    # Smart decimal precision: stocks in VND (>= 500) round to 0–2 decimals; crypto/FX keep 4 decimals
    decimals = 0 if entry >= 500 else 4
    qty_decimals = 0 if hose_lot_round else (2 if position_size >= 10 else 6)

    sl_dist_pct = (risk_per_unit / entry) * 100.0
    tp_dist_pct = (reward_per_unit / entry) * 100.0

    note = ""
    if hose_lot_round and position_size == 0:
        note = "Vốn hoặc mức rủi ro chưa đủ mua 1 lô tối thiểu 100 CP HOSE."
    elif capital_capped:
        note = "Đã giới hạn theo 100% sức mua tiền mặt (không dùng margin)."

    return {
        "index": idx,
        "timestamp": signal_item["timestamp"],
        "signal": sig_type,
        "entry_price": round(entry, decimals),
        "stop_loss": round(stop_loss, decimals),
        "sl_method_label": sl_reason,
        "take_profit": round(take_profit, decimals),
        "rr_ratio": round(float(rr_ratio), 2),
        "sl_distance_pct": round(sl_dist_pct, 2),
        "tp_distance_pct": round(tp_dist_pct, 2),
        "position_size": round(position_size, qty_decimals),
        "position_size_formula": round(position_size_formula, 4),
        "position_value": round(position_value, 2),
        "risk_amount": round(actual_risk_amount, 2),
        "max_risk_budget": round(max_risk_amount, 2),
        "reward_amount": round(actual_reward_amount, 2),
        "capital_capped": capital_capped,
        "note": note,
    }


def enrich_signals_with_plans(
    df: pd.DataFrame,
    signals: List[Dict[str, Any]],
    total_capital: float = 100_000_000.0,
    risk_pct: float = 1.5,
    rr_ratio: float = 2.0,
    sl_method: StopLossMethod = "ema50",
    hose_lot_round: bool = False,
) -> List[Dict[str, Any]]:
    """Attach full risk-managed trade plans to all detected signals."""
    return [
        build_trade_plan(
            df=df,
            signal_item=sig,
            total_capital=total_capital,
            risk_pct=risk_pct,
            rr_ratio=rr_ratio,
            sl_method=sl_method,
            hose_lot_round=hose_lot_round,
        )
        for sig in signals
    ]
