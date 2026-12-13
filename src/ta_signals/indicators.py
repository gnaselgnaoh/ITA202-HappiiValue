"""
Layer 2: Technical Indicators Calculation.

Computes:
- 5 Exponential Moving Averages (EMA): 10, 20, 50, 100, 200
- MACD (12, 26, 9): macd, macd_signal, macd_hist
- ATR (14): Average True Range (Wilder smoothing) for technical Stop-Loss
"""

from __future__ import annotations

import numpy as np
import pandas as pd

EMA_PERIODS = (10, 20, 50, 100, 200)


def compute_ema(series: pd.Series, period: int) -> pd.Series:
    """
    Standard Exponential Moving Average (alpha = 2 / (period + 1), adjust=False).
    Uses min_periods=period so values before `period` candles remain NaN
    (prevents false signals when dataset has fewer than 200 candles).
    """
    return series.ewm(span=period, adjust=False, min_periods=period).mean()


def compute_macd(
    close: pd.Series,
    fast: int = 12,
    slow: int = 26,
    signal: int = 9,
) -> pd.DataFrame:
    """Compute MACD (12, 26, 9): MACD line, Signal line, and Histogram."""
    ema_fast = compute_ema(close, fast)
    ema_slow = compute_ema(close, slow)
    macd_line = ema_fast - ema_slow
    signal_line = macd_line.ewm(span=signal, adjust=False, min_periods=signal).mean()
    histogram = macd_line - signal_line
    return pd.DataFrame(
        {
            "macd": macd_line,
            "macd_signal": signal_line,
            "macd_hist": histogram,
        },
        index=close.index,
    )


def compute_atr(df: pd.DataFrame, period: int = 14) -> pd.Series:
    """Compute Average True Range (ATR 14) using Wilder's smoothing."""
    prev_close = df["close"].shift(1)
    tr = pd.concat(
        [
            df["high"] - df["low"],
            (df["high"] - prev_close).abs(),
            (df["low"] - prev_close).abs(),
        ],
        axis=1,
    ).max(axis=1)
    return tr.ewm(alpha=1.0 / period, adjust=False, min_periods=period).mean()


def add_technical_indicators(df: pd.DataFrame) -> pd.DataFrame:
    """Attach 5 EMAs (10, 20, 50, 100, 200), MACD (12, 26, 9), and ATR (14) to OHLCV DataFrame."""
    out = df.copy()
    close = out["close"].astype(float)

    for period in EMA_PERIODS:
        out[f"ema_{period}"] = compute_ema(close, period)

    macd_df = compute_macd(close, fast=12, slow=26, signal=9)
    out["macd"] = macd_df["macd"]
    out["macd_signal"] = macd_df["macd_signal"]
    out["macd_hist"] = macd_df["macd_hist"]
    out["atr_14"] = compute_atr(out, period=14)

    return out
