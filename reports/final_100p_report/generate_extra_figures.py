"""Generate additional crisp academic figures for Chapter 4 (5-EMA+MACD Signals & Backtest)."""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.backtester import run_backtest
from src.ta_signals import (
    add_technical_indicators,
    enrich_signals_with_plans,
    load_from_csv,
    scan_signals,
)
from src.valuation import ValuationEngine

FIG_DIR = PROJECT_ROOT / "reports" / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)


def generate_ta_signals_figure() -> Path:
    raw_csv = PROJECT_ROOT / "data" / "raw" / "hose_banks_ohlcv_raw.csv"
    df, _ = load_from_csv(raw_csv, symbol="CTG")
    df_ind = add_technical_indicators(df)
    df_sc, raw_sigs, _ = scan_signals(df_ind)
    plans = enrich_signals_with_plans(
        df_sc, raw_sigs, total_capital=100_000_000, risk_pct=1.5, rr_ratio=2.0, sl_method="ema50", hose_lot_round=True
    )

    # Focus on 2024-09 to 2026-12 for crisp visibility
    view = df_sc[df_sc["timestamp"] >= "2024-09-01"].copy()
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10.5, 6.2), sharex=True, gridspec_kw={"height_ratios": [2.4, 1.0]})

    ax1.plot(view["timestamp"], view["close"] / 1000, color="#111111", lw=1.5, label="Thị giá đóng cửa (CTG)")
    ema_styles = [
        ("ema_10", "EMA 10", "#0284c7"),
        ("ema_20", "EMA 20", "#d97706"),
        ("ema_50", "EMA 50", "#7c3aed"),
        ("ema_100", "EMA 100", "#db2777"),
        ("ema_200", "EMA 200", "#dc2626"),
    ]
    for col, lbl, clr in ema_styles:
        ax1.plot(view["timestamp"], view[col] / 1000, color=clr, lw=1.0, alpha=0.85, label=lbl)

    buys = view[view["signal"] == "BUY"]
    sells = view[view["signal"] == "SELL"]
    ax1.scatter(buys["timestamp"], buys["close"] / 1000, marker="^", s=70, color="#059669", zorder=6, label="Tín hiệu MUA (BUY)")
    ax1.scatter(sells["timestamp"], sells["close"] / 1000, marker="v", s=70, color="#e11d48", zorder=6, label="Tín hiệu BÁN (SELL)")

    if plans:
        last_p = plans[-1]
        ax1.axhline(last_p["entry_price"] / 1000, color="#0284c7", ls="--", lw=0.9, alpha=0.8)
        ax1.axhline(last_p["stop_loss"] / 1000, color="#e11d48", ls="--", lw=0.9, alpha=0.8)
        ax1.axhline(last_p["take_profit"] / 1000, color="#059669", ls="--", lw=0.9, alpha=0.8)

    ax1.set_title("Minh họa Quét Tín hiệu Kỹ thuật 5-EMA + MACD (12, 26, 9) trên cổ phiếu CTG (09/2024 – 12/2026)", fontsize=11, fontweight="bold")
    ax1.set_ylabel("Giá (Nghìn VND)")
    ax1.grid(True, linestyle=":", alpha=0.5)
    ax1.legend(loc="upper left", ncol=4, fontsize=8, frameon=True)

    colors = ["#10b981" if (pd.notna(v) and v >= 0) else "#f43f5e" for v in view["macd_hist"]]
    ax2.bar(view["timestamp"], view["macd_hist"], color=colors, alpha=0.6, width=1.5, label="Histogram")
    ax2.plot(view["timestamp"], view["macd"], color="#2563eb", lw=1.1, label="MACD")
    ax2.plot(view["timestamp"], view["macd_signal"], color="#ea580c", lw=1.0, label="Signal")
    ax2.axhline(0, color="#64748b", lw=0.7, ls="--")
    ax2.set_ylabel("MACD")
    ax2.set_xlabel("Thời gian")
    ax2.grid(True, linestyle=":", alpha=0.5)
    ax2.legend(loc="upper left", ncol=3, fontsize=8)
    ax2.xaxis.set_major_formatter(mdates.DateFormatter("%m/%Y"))

    plt.tight_layout()
    out = FIG_DIR / "fig13_ta_signals_ctg.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    return out


def generate_backtest_figure() -> Path:
    df_clean = pd.read_csv(PROJECT_ROOT / "data" / "processed" / "hose_banks_clean.csv", parse_dates=["date"])
    engine = ValuationEngine()
    df_scored = engine.score_dataframe(df_clean)
    res = run_backtest(
        df_scored=df_scored,
        start_date="2025-01-02",
        end_date="2026-11-13",
        initial_capital=100_000_000.0,
        entry_upside_pct=15.0,
        stop_loss_mode="atr",
    )
    curve = pd.DataFrame(res["equity_curve"])
    curve["date"] = pd.to_datetime(curve["date"])

    fig, ax = plt.subplots(figsize=(10.2, 4.4))
    strat_ret = res.get("total_return_pct", 0.0)
    bench_ret = res.get("benchmark_bank_return_pct", 0.0)
    ax.plot(curve["date"], curve["strategy_vnd"] / 1e6, color="#059669", lw=2.0, label=f"Chiến lược HappiiValue ({strat_ret:+.2f}%)")
    ax.plot(curve["date"], curve["benchmark_bank_vnd"] / 1e6, color="#334155", lw=1.4, ls="--", label=f"Mua & Giữ 18 Ngân hàng HOSE ({bench_ret:+.2f}%)")
    if "vnindex_vnd" in curve.columns:
        ax.plot(curve["date"], curve["vnindex_vnd"] / 1e6, color="#d97706", lw=1.2, ls=":", label="VN-Index (Quy đổi cùng vốn 100tr)")
    ax.axhline(100.0, color="#94a3b8", lw=0.8, ls="-.")
    ax.set_title("Đường cong Tăng trưởng Tài sản Backtest Walk-Forward (Vốn 100 triệu VND · 01/2025 – 11/2026)", fontsize=11, fontweight="bold")
    ax.set_ylabel("Giá trị danh mục (Triệu VND)")
    ax.set_xlabel("Thời gian (đã trừ phí 0.15% mua, 0.25% bán+thuế & T+2.5)")
    ax.grid(True, linestyle=":", alpha=0.5)
    ax.legend(loc="upper left", fontsize=9)
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%m/%Y"))
    plt.tight_layout()
    out = FIG_DIR / "fig14_backtest_equity_curve.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    return out


if __name__ == "__main__":
    p1 = generate_ta_signals_figure()
    p2 = generate_backtest_figure()
    print("Generated:", p1.name, p2.name)
