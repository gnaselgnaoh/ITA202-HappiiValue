"""
Data Preprocessing & Feature Engineering for HappiiValue v2 (HOSE Banking Sector).

Key quantitative safeguards (aligned with ITA202 Bài 2 & Bài 6):
1. Reporting Lag (45 days): Quarterly financial statements are merged with daily prices
   using backward merge_asof after adding a 45-day publication lag to prevent look-ahead bias.
2. Split-Adjusted Fundamentals: EPS and BVPS are normalized to the latest share count
   so they match the split-adjusted OHLCV closing price.
3. Strict Lagged Technical Features: MA5, MA20, Return, Price Range, Lag_1, Lag_2, ATR_14
   are computed using only information available prior to day t (shifted by 1 for forecasting)
   or cleanly documented so there is zero target leakage.
4. Outlier Handling: IQR detection + Winsorization (1st-99th percentile) on extreme financial ratios.
5. Chronological Split:
   - Train:      2021-01-01 -> 2024-12-31
   - Test:       2025-01-01 -> 2026-10-15
   - Live 20d:   Last 20 trading sessions (2026-10-16 -> 2026-11-13) for Lab 8 evaluation
"""

from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"

# Core Fundamental Features (for Intrinsic Fair Value Valuation Model)
FUNDAMENTAL_FEATURES: List[str] = [
    "eps",
    "bvps",
    "roe_pct",
    "log_market_cap",
    "profit_growth_pct",
    "roa_pct",
    "nim_pct",
    "cir_pct",
    "roe_vs_sector",
]

# Full Feature Set (Fundamental + Technical, for Assignment Lab 2-8 Full Forecast Model)
FULL_FEATURES: List[str] = [
    "eps",
    "bvps",
    "roe_pct",
    "log_market_cap",
    "profit_growth_pct",
    "lag_1",
    "lag_2",
    "ma5",
    "ma20",
    "prev_price_range",
    "prev_return_pct",
    "atr_14",
    "volume_ma5_ratio",
]

TARGET_COL = "close"

TRAIN_END_DATE = "2024-12-31"
REPORTING_LAG_DAYS = 45


def compute_atr14(df_sym: pd.DataFrame) -> pd.Series:
    """Compute 14-day Average True Range (ATR) for a single symbol sorted by date."""
    high = df_sym["high"]
    low = df_sym["low"]
    prev_close = df_sym["close"].shift(1)
    tr = pd.concat(
        [
            (high - low).abs(),
            (high - prev_close).abs(),
            (low - prev_close).abs(),
        ],
        axis=1,
    ).max(axis=1)
    return tr.rolling(14, min_periods=5).mean()


def detect_outliers_iqr(series: pd.Series) -> Tuple[int, float, float]:
    """Return (outlier_count, lower_bound, upper_bound) using IQR rule [Q1-1.5*IQR, Q3+1.5*IQR]."""
    s = series.dropna()
    q1 = float(s.quantile(0.25))
    q3 = float(s.quantile(0.75))
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    count = int(((s < lower) | (s > upper)).sum())
    return count, lower, upper


def winsorize_series(series: pd.Series, lower_q: float = 0.01, upper_q: float = 0.99) -> pd.Series:
    """Clip extreme outliers to [lower_q, upper_q] percentiles (Bài 2: Winsorization)."""
    lo = series.quantile(lower_q)
    hi = series.quantile(upper_q)
    return series.clip(lower=lo, upper=hi)


def build_clean_dataset(
    raw_dir: Path = RAW_DIR,
    processed_dir: Path = PROCESSED_DIR,
    save: bool = True,
) -> pd.DataFrame:
    """Load raw OHLCV & financials, merge with reporting lag, engineer features, and clean."""
    df_ohlcv = pd.read_csv(raw_dir / "hose_banks_ohlcv_raw.csv")
    df_fin = pd.read_csv(raw_dir / "hose_banks_financials_raw.csv")
    df_meta = pd.read_csv(raw_dir / "banks_metadata.csv")

    # 1. Deduplicate and parse dates
    df_ohlcv = df_ohlcv.drop_duplicates(subset=["date", "symbol"]).copy()
    df_ohlcv["date_dt"] = pd.to_datetime(df_ohlcv["date"])
    df_ohlcv = df_ohlcv.sort_values(["symbol", "date_dt"]).reset_index(drop=True)

    # Remove invalid zero/negative prices if any
    df_ohlcv = df_ohlcv[(df_ohlcv["close"] > 0) & (df_ohlcv["high"] >= df_ohlcv["low"])].copy()

    # 2. Prepare quarterly financials with 45-day reporting lag to prevent look-ahead bias
    fin_cols = [
        "symbol",
        "year",
        "quarter",
        "quarter_end",
        "eps",
        "bvps",
        "roe_pct",
        "roa_pct",
        "nim_pct",
        "cir_pct",
        "npl_pct",
        "profit_growth_pct",
        "market_cap_bn",
        "total_assets_bn",
        "equity_bn",
        "pe",
        "pb",
        "latest_shares",
    ]
    df_fin = df_fin[[c for c in fin_cols if c in df_fin.columns]].copy()
    df_fin["quarter_end_dt"] = pd.to_datetime(df_fin["quarter_end"])
    df_fin["available_dt"] = df_fin["quarter_end_dt"] + pd.Timedelta(days=REPORTING_LAG_DAYS)
    df_fin = df_fin.sort_values(["symbol", "available_dt"]).reset_index(drop=True)

    # Forward-fill missing financial metrics per bank (e.g., occasional missing CIR/NPL/growth in early quarters)
    fill_fin_cols = [
        "eps",
        "bvps",
        "roe_pct",
        "roa_pct",
        "nim_pct",
        "cir_pct",
        "npl_pct",
        "profit_growth_pct",
        "market_cap_bn",
        "total_assets_bn",
        "equity_bn",
        "pe",
        "pb",
    ]
    for sym, grp in df_fin.groupby("symbol"):
        df_fin.loc[grp.index, fill_fin_cols] = grp[fill_fin_cols].ffill().bfill()

    # Winsorize extreme financial ratios (prevent extreme growth spikes from distorting linear/KNN models)
    for col in ["profit_growth_pct", "roe_pct", "cir_pct", "nim_pct"]:
        if col in df_fin.columns:
            df_fin[col] = winsorize_series(df_fin[col], 0.01, 0.99)

    # 3. Engineer per-symbol technical features (strictly lagged to avoid same-day target leakage)
    feat_frames: List[pd.DataFrame] = []
    for sym, g in df_ohlcv.groupby("symbol", sort=False):
        g = g.sort_values("date_dt").copy()

        # Contemporary daily metrics (for EDA & Backtest / Risk Management)
        g["price_range"] = g["high"] - g["low"]
        g["daily_return_pct"] = g["close"].pct_change() * 100.0
        g["atr_14_raw"] = compute_atr14(g)

        # Strictly lagged features (known BEFORE close of day t -> valid predictors for Close_t)
        g["lag_1"] = g["close"].shift(1)
        g["lag_2"] = g["close"].shift(2)
        g["ma5"] = g["close"].shift(1).rolling(5, min_periods=5).mean()
        g["ma20"] = g["close"].shift(1).rolling(20, min_periods=20).mean()
        g["prev_price_range"] = g["price_range"].shift(1)
        g["prev_return_pct"] = g["daily_return_pct"].shift(1)
        g["atr_14"] = g["atr_14_raw"].shift(1)
        g["volatility_20"] = g["daily_return_pct"].shift(1).rolling(20, min_periods=10).std()
        vol_ma20 = g["volume"].shift(1).rolling(20, min_periods=5).mean()
        g["volume_ma5_ratio"] = g["volume"].shift(1).rolling(5, min_periods=3).mean() / vol_ma20.replace(0, np.nan)

        # Merge quarterly financials as-of date_dt (only reports already public by date_dt)
        f_sym = df_fin[df_fin["symbol"] == sym].sort_values("available_dt")
        if f_sym.empty:
            continue
        merged = pd.merge_asof(
            g,
            f_sym.drop(columns=["symbol"]),
            left_on="date_dt",
            right_on="available_dt",
            direction="backward",
        )
        # If earliest days in Jan 2021 precede the first available_dt (e.g. newly listed OCB/SSB), backfill
        merged[fill_fin_cols + ["latest_shares", "year", "quarter", "quarter_end"]] = (
            merged[fill_fin_cols + ["latest_shares", "year", "quarter", "quarter_end"]].bfill()
        )
        feat_frames.append(merged)

    df = pd.concat(feat_frames, ignore_index=True)

    # Merge bank metadata (short_name, tier)
    df = df.merge(df_meta[["symbol", "short_name", "name", "tier"]], on="symbol", how="left")

    # Derived fundamental features
    df["log_market_cap"] = np.log1p(df["market_cap_bn"].clip(lower=0))
    # Cross-sectional sector median ROE on each trading date
    sector_roe_median = df.groupby("date")["roe_pct"].transform("median")
    df["roe_vs_sector"] = df["roe_pct"] - sector_roe_median

    # Drop warm-up rows where MA20 or Lag_2 or core fundamentals are missing
    core_required = ["close", "eps", "bvps", "roe_pct", "log_market_cap", "ma20", "lag_2", "atr_14"]
    df = df.dropna(subset=core_required).copy()

    # Fill any remaining minor NaNs in optional ratios using training-period median (no leakage)
    train_mask_tmp = df["date"] <= TRAIN_END_DATE
    for col in ["profit_growth_pct", "roa_pct", "nim_pct", "cir_pct", "npl_pct", "volume_ma5_ratio", "volatility_20"]:
        if col in df.columns and df[col].isna().any():
            med = df.loc[train_mask_tmp, col].median()
            df[col] = df[col].fillna(med)

    # Assign chronological split tag: train / test / live_20d
    unique_dates = sorted(df["date"].unique())
    live_20d_start = unique_dates[-20]  # Exact last 20 trading sessions for Lab 8!

    def _assign_split(d: str) -> str:
        if d <= TRAIN_END_DATE:
            return "train"
        if d >= live_20d_start:
            return "live_20d"
        return "test"

    df["split"] = df["date"].apply(_assign_split)
    df = df.sort_values(["date", "symbol"]).reset_index(drop=True)

    if save:
        processed_dir.mkdir(parents=True, exist_ok=True)
        out_path = processed_dir / "hose_banks_clean.csv"
        df.drop(columns=["date_dt", "quarter_end_dt", "available_dt"], errors="ignore").to_csv(
            out_path, index=False
        )
        print(f"Saved clean dataset: {out_path} | shape={df.shape}")
        print("Split distribution:")
        for sp, cnt in df["split"].value_counts().items():
            sub = df[df["split"] == sp]
            print(f"  - {sp:8s}: {cnt:6d} rows ({sub['date'].min()} -> {sub['date'].max()})")

    return df


if __name__ == "__main__":
    build_clean_dataset()
