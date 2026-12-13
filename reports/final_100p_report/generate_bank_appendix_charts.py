"""Generate 18 crisp individual bank charts (Fair Value + 5-EMA Signals) for Appendix A."""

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

from src.ta_signals import add_technical_indicators, load_from_csv, scan_signals
from src.valuation import ValuationEngine

OUT_DIR = PROJECT_ROOT / "reports" / "final_100p_report" / "bank_charts"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def generate_all_bank_charts() -> int:
    df_clean = pd.read_csv(PROJECT_ROOT / "data" / "processed" / "hose_banks_clean.csv", parse_dates=["date"])
    df_scored = ValuationEngine().score_dataframe(df_clean)
    raw_df = pd.read_csv(PROJECT_ROOT / "data" / "raw" / "hose_banks_ohlcv_raw.csv")

    symbols = sorted(df_scored["symbol"].unique().tolist())
    for sym in symbols:
        sub_val = df_scored[df_scored["symbol"] == sym].sort_values("date").tail(380)
        sub_raw = raw_df[raw_df["symbol"].astype(str).str.upper() == sym]

        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9.6, 5.4), sharex=False)

        # Panel 1: Market Price vs Fair Value (step-after)
        ax1.plot(sub_val["date"], sub_val["close"] / 1000, color="#111111", lw=1.4, label="Thị giá thực (HOSE)")
        ax1.step(sub_val["date"], sub_val["fair_value"] / 1000, where="post", color="#059669", lw=1.4, ls="--", label="Giá trị hợp lý (Fair Value)")
        ax1.fill_between(
            sub_val["date"],
            sub_val["fair_value_low"] / 1000,
            sub_val["fair_value_high"] / 1000,
            color="#10b981",
            alpha=0.10,
            step="post",
            label="Biên độ ước lượng",
        )
        ax1.set_title(f"{sym} — (Trên) Thị giá vs. Giá trị hợp lý · (Dưới) 5 đường EMA & Tín hiệu Kỹ thuật", fontsize=10, fontweight="bold")
        ax1.set_ylabel("Nghìn VND", fontsize=9)
        ax1.grid(True, linestyle=":", alpha=0.5)
        ax1.legend(loc="upper left", ncol=3, fontsize=8)
        ax1.xaxis.set_major_formatter(mdates.DateFormatter("%m/%y"))

        # Panel 2: 5-EMA + BUY/SELL markers
        if not sub_raw.empty:
            df_ta, _ = load_from_csv(sub_raw.to_csv(index=False), symbol=sym, is_raw_text=True)
            df_ind = add_technical_indicators(df_ta)
            df_sc, _, _ = scan_signals(df_ind)
            view_ta = df_sc.tail(380)
            ax2.plot(view_ta["timestamp"], view_ta["close"] / 1000, color="#111111", lw=1.3, label="Giá đóng cửa")
            for col, lbl, clr in [
                ("ema_10", "EMA10", "#0284c7"),
                ("ema_20", "EMA20", "#d97706"),
                ("ema_50", "EMA50", "#7c3aed"),
                ("ema_100", "EMA100", "#db2777"),
                ("ema_200", "EMA200", "#dc2626"),
            ]:
                ax2.plot(view_ta["timestamp"], view_ta[col] / 1000, color=clr, lw=0.9, alpha=0.85, label=lbl)
            buys = view_ta[view_ta["signal"] == "BUY"]
            sells = view_ta[view_ta["signal"] == "SELL"]
            if not buys.empty:
                ax2.scatter(buys["timestamp"], buys["close"] / 1000, marker="^", s=55, color="#059669", zorder=6, label="BUY")
            if not sells.empty:
                ax2.scatter(sells["timestamp"], sells["close"] / 1000, marker="v", s=55, color="#e11d48", zorder=6, label="SELL")
            ax2.set_ylabel("Nghìn VND", fontsize=9)
            ax2.set_xlabel("Thời gian (18 tháng gần nhất)", fontsize=9)
            ax2.grid(True, linestyle=":", alpha=0.5)
            ax2.legend(loc="upper left", ncol=4, fontsize=7.5)
            ax2.xaxis.set_major_formatter(mdates.DateFormatter("%m/%y"))

        plt.tight_layout()
        fig.savefig(OUT_DIR / f"bank_{sym}.png", dpi=130)
        plt.close(fig)
    return len(symbols)


if __name__ == "__main__":
    n = generate_all_bank_charts()
    print(f"Generated {n} individual bank charts in {OUT_DIR}")
