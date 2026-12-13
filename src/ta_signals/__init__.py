"""
Technical Analysis Automated Trading Signal & Risk Management Module.

Clean 4-layer architecture:
1. ingestion.py   — OHLCV loading & validation (CSV, JSON, HOSE API, Binance API)
2. indicators.py  — EMA (10, 20, 50, 100, 200), MACD (12, 26, 9), ATR (14)
3. strategy.py    — Strict 3-condition BUY & SELL signal detection
4. risk_sizing.py — Technical Stop-Loss, R:R Take-Profit & Risk-Based Position Sizing
"""

from src.ta_signals.indicators import EMA_PERIODS, add_technical_indicators
from src.ta_signals.ingestion import (
    load_from_csv,
    load_from_hose_api,
    load_from_json,
    validate_and_clean_ohlcv,
)
from src.ta_signals.risk_sizing import build_trade_plan, enrich_signals_with_plans
from src.ta_signals.strategy import scan_signals

__all__ = [
    "EMA_PERIODS",
    "validate_and_clean_ohlcv",
    "load_from_csv",
    "load_from_json",
    "load_from_hose_api",
    "add_technical_indicators",
    "scan_signals",
    "build_trade_plan",
    "enrich_signals_with_plans",
]
