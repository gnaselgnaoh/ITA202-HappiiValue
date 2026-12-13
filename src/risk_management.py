"""
Risk Management & Stop-Loss Recommendation Engine.

Supports two investor-friendly modes:
1. Dynamic Volatility Mode ("atr"): Stop-Loss = Entry - k * ATR(14), safely clamped to [-12%, -4%].
   Adapts automatically to each bank's natural daily price swing.
2. Fixed Percentage Mode ("fixed"): Stop-Loss = Entry * (1 - pct/100), default -7%.
"""

from __future__ import annotations

from typing import Any, Dict


def compute_stop_loss_plan(
    entry_price: float,
    fair_value: float,
    atr_14: float,
    mode: str = "atr",
    fixed_pct: float = 7.0,
    atr_multiplier: float = 2.0,
    capital_vnd: float = 100_000_000.0,
) -> Dict[str, Any]:
    """Compute stop-loss price, target price, Risk/Reward ratio (R:R), and capital impact."""
    entry_price = max(float(entry_price), 100.0)
    fair_value = max(float(fair_value), 100.0)
    atr_14 = max(float(atr_14), 0.0)
    capital_vnd = max(float(capital_vnd), 0.0)

    # Dynamic ATR-based stop-loss (clamped between 4% and 12% for safety)
    raw_atr_pct = (atr_multiplier * atr_14 / entry_price) * 100.0 if entry_price > 0 else 7.0
    atr_stop_pct = float(min(max(raw_atr_pct, 4.0), 12.0))
    atr_stop_price = round(entry_price * (1.0 - atr_stop_pct / 100.0), -1)

    # Fixed % stop-loss
    fixed_pct = float(min(max(fixed_pct, 3.0), 25.0))
    fixed_stop_price = round(entry_price * (1.0 - fixed_pct / 100.0), -1)

    if mode == "fixed":
        active_stop_price = fixed_stop_price
        active_stop_pct = fixed_pct
        mode_label = f"Cố định (-{fixed_pct:.1f}%)"
    else:
        active_stop_price = atr_stop_price
        active_stop_pct = atr_stop_pct
        mode_label = f"Tự động theo biến động mã (-{atr_stop_pct:.1f}%)"

    risk_per_share = max(entry_price - active_stop_price, 1.0)
    reward_per_share = fair_value - entry_price
    rr_ratio = max(round(reward_per_share / risk_per_share, 2), 0.0) if risk_per_share > 0 else 0.0

    # HOSE lot size = 100 shares
    shares = int((capital_vnd // (entry_price * 100)) * 100) if capital_vnd > 0 else 0
    invested_vnd = shares * entry_price
    max_loss_vnd = round(shares * risk_per_share, 0)
    expected_profit_vnd = round(shares * reward_per_share, 0)

    if reward_per_share <= 0:
        rr_verdict = "Không có biên an toàn"
        rr_note = "Thị giá đang cao hơn giá trị ước tính — không khuyến nghị giải ngân mua mới ở vùng giá này."
    elif rr_ratio >= 2.0:
        rr_verdict = "Hấp dẫn"
        rr_note = f"Tỷ lệ Lời/Lỗ đạt {rr_ratio:.2f}:1 (>= 2:1) — biên lợi nhuận bù đắp tốt cho rủi ro."
    elif rr_ratio >= 1.2:
        rr_verdict = "Chấp nhận được"
        rr_note = f"Tỷ lệ Lời/Lỗ ở mức {rr_ratio:.2f}:1 — phù hợp giải ngân từng phần hoặc chờ giá điều chỉnh."
    else:
        rr_verdict = "Chưa hấp dẫn"
        rr_note = f"Tỷ lệ Lời/Lỗ thấp ({rr_ratio:.2f}:1) — dư địa tăng giá chưa đủ lớn so với rủi ro cắt lỗ."

    return {
        "mode": mode,
        "mode_label": mode_label,
        "entry_price": round(entry_price, 0),
        "target_price": round(fair_value, 0),
        "stop_loss_price": round(active_stop_price, 0),
        "stop_loss_pct": round(active_stop_pct, 2),
        "atr_suggested_price": round(atr_stop_price, 0),
        "atr_suggested_pct": round(atr_stop_pct, 2),
        "fixed_stop_price": round(fixed_stop_price, 0),
        "fixed_stop_pct": round(fixed_pct, 2),
        "upside_from_entry_pct": round((reward_per_share / entry_price) * 100.0, 2),
        "risk_reward_ratio": rr_ratio,
        "rr_verdict": rr_verdict,
        "rr_note": rr_note,
        "shares": shares,
        "invested_vnd": round(invested_vnd, 0),
        "max_loss_vnd": max_loss_vnd,
        "expected_profit_vnd": expected_profit_vnd,
    }
