"""
Layer 1: Data Ingestion & Validation for OHLCV time series.

Supports:
- Static files: CSV and JSON (from path or raw text/bytes upload)
- Public API: HOSE Banking Sector (DNSE EntradeX / VNDIRECT)
"""

from __future__ import annotations

import io
import json
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple, Union

import numpy as np
import pandas as pd

from src.data_loader import fetch_ohlcv

REQUIRED_COLUMNS = ("timestamp", "open", "high", "low", "close", "volume")

COLUMN_ALIASES: Dict[str, Tuple[str, ...]] = {
    "timestamp": ("timestamp", "date", "datetime", "time", "t", "ngay", "open_time"),
    "open": ("open", "o", "gia_mo_cua", "open_price"),
    "high": ("high", "h", "gia_cao_nhat", "high_price"),
    "low": ("low", "l", "gia_thap_nhat", "low_price"),
    "close": ("close", "c", "gia_dong_cua", "close_price", "adj_close"),
    "volume": ("volume", "vol", "v", "khoi_luong"),
}

SYMBOL_ALIASES = ("symbol", "ticker", "ma_cp", "code")

RAW_HOSE_CSV = Path(__file__).resolve().parent.parent.parent / "data" / "raw" / "hose_banks_ohlcv_raw.csv"


def _normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Map case-insensitive column aliases to canonical OHLCV + timestamp names."""
    renamed: Dict[str, str] = {}
    lower_map = {str(col).strip().lower(): col for col in df.columns}

    for canonical, aliases in COLUMN_ALIASES.items():
        if canonical in lower_map:
            renamed[lower_map[canonical]] = canonical
            continue
        for alias in aliases:
            if alias in lower_map and lower_map[alias] not in renamed:
                renamed[lower_map[alias]] = canonical
                break

    for alias in SYMBOL_ALIASES:
        if alias in lower_map and lower_map[alias] not in renamed:
            renamed[lower_map[alias]] = "symbol"
            break

    return df.rename(columns=renamed)


def _parse_timestamps(series: pd.Series) -> pd.Series:
    """Parse timestamps from ISO strings, date strings, or Unix epoch (s/ms)."""
    if pd.api.types.is_numeric_dtype(series):
        vals = pd.to_numeric(series, errors="coerce")
        median_val = vals.dropna().median() if not vals.dropna().empty else 0
        unit = "ms" if median_val > 1e11 else "s"
        return pd.to_datetime(vals, unit=unit, errors="coerce")

    # Check if string-encoded numeric epoch
    sample = series.dropna().astype(str).str.strip()
    if not sample.empty and sample.str.fullmatch(r"\d+(\.\d+)?").all():
        vals = pd.to_numeric(sample, errors="coerce")
        unit = "ms" if vals.median() > 1e11 else "s"
        return pd.to_datetime(pd.to_numeric(series, errors="coerce"), unit=unit, errors="coerce")

    return pd.to_datetime(series, errors="coerce")


def validate_and_clean_ohlcv(
    df: pd.DataFrame,
    symbol: Optional[str] = None,
    source_label: str = "Unknown",
) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """
    Validate, clean, deduplicate, and sort OHLCV data strictly ascending by timestamp.

    Raises ValueError if required columns are missing or no valid rows remain.
    """
    if df is None or df.empty:
        raise ValueError("Dữ liệu đầu vào rỗng, không có dòng nào để phân tích.")

    warnings: List[str] = []
    work = _normalize_columns(df.copy())
    total_input_rows = len(work)

    # Handle multi-symbol files cleanly
    selected_symbol = symbol.strip().upper() if symbol else None
    if "symbol" in work.columns:
        work["symbol"] = work["symbol"].astype(str).str.strip().str.upper()
        unique_syms = [s for s in work["symbol"].dropna().unique().tolist() if s and s != "NAN"]
        if selected_symbol:
            if selected_symbol in unique_syms:
                work = work[work["symbol"] == selected_symbol].copy()
            else:
                raise ValueError(
                    f"Không tìm thấy mã '{selected_symbol}' trong dữ liệu. "
                    f"Các mã hiện có: {', '.join(unique_syms[:10])}."
                )
        elif len(unique_syms) > 1:
            selected_symbol = unique_syms[0]
            work = work[work["symbol"] == selected_symbol].copy()
            warnings.append(
                f"File chứa nhiều mã ({len(unique_syms)} mã). Hệ thống tự động chọn mã đầu tiên: {selected_symbol}."
            )
        elif len(unique_syms) == 1:
            selected_symbol = unique_syms[0]

    missing_cols = [c for c in REQUIRED_COLUMNS if c not in work.columns]
    if missing_cols:
        raise ValueError(
            f"Thiếu cột bắt buộc: {', '.join(missing_cols)}. "
            f"Yêu cầu đủ 6 cột chuẩn OHLCV: timestamp (hoặc date), open, high, low, close, volume."
        )

    work = work[list(REQUIRED_COLUMNS)].copy()

    # Parse timestamp & numeric columns
    work["timestamp"] = _parse_timestamps(work["timestamp"])
    nan_cells_before = int(work.isna().sum().sum())

    for col in ("open", "high", "low", "close", "volume"):
        work[col] = pd.to_numeric(work[col], errors="coerce")

    nan_cells_after_coerce = int(work.isna().sum().sum())
    nan_handled = max(nan_cells_before, nan_cells_after_coerce)

    # Fill missing volume with 0 if OHLC are valid; drop rows with invalid timestamp or OHLC
    volume_na_count = int(work["volume"].isna().sum())
    if volume_na_count > 0:
        work["volume"] = work["volume"].fillna(0.0)
        warnings.append(f"Đã tự động điền 0 cho {volume_na_count} giá trị Volume bị thiếu (NaN).")

    valid_mask = (
        work["timestamp"].notna()
        & work["open"].notna()
        & work["high"].notna()
        & work["low"].notna()
        & work["close"].notna()
        & (work["open"] > 0)
        & (work["high"] > 0)
        & (work["low"] > 0)
        & (work["close"] > 0)
        & np.isfinite(work["close"])
    )
    dropped_invalid = int((~valid_mask).sum())
    work = work[valid_mask].copy()

    if work.empty:
        raise ValueError("Không còn dòng dữ liệu hợp lệ nào sau khi lọc giá trị rỗng/NaN và giá <= 0.")

    # Ensure High >= max(Open, Close) and Low <= min(Open, Close) consistency
    work["high"] = np.maximum(work["high"], np.maximum(work["open"], work["close"]))
    work["low"] = np.minimum(work["low"], np.minimum(work["open"], work["close"]))
    work["volume"] = np.maximum(work["volume"], 0.0)

    # Sort ascending by timestamp (oldest -> newest) & deduplicate
    before_dedup = len(work)
    work = work.sort_values("timestamp", ascending=True).drop_duplicates(subset=["timestamp"], keep="last")
    dropped_dups = before_dedup - len(work)
    work = work.reset_index(drop=True)

    if dropped_invalid > 0:
        warnings.append(f"Đã loại bỏ {dropped_invalid} dòng bị thiếu/lỗi OHLC hoặc sai định dạng thời gian.")
    if dropped_dups > 0:
        warnings.append(f"Đã gộp {dropped_dups} dòng bị trùng mốc thời gian.")

    has_enough_ema200 = len(work) >= 200
    if not has_enough_ema200:
        warnings.append(
            f"Dữ liệu chỉ có {len(work)} nến (< 200 nến tối thiểu để tính EMA 200). "
            "Hệ thống vẫn tính các chỉ báo khả dụng nhưng sẽ không phát sinh tín hiệu giao dịch để tránh sai lệch."
        )

    quality_report: Dict[str, Any] = {
        "source": source_label,
        "symbol": selected_symbol or "CUSTOM",
        "total_input_rows": int(total_input_rows),
        "valid_rows": int(len(work)),
        "dropped_rows": int(dropped_invalid + dropped_dups),
        "nan_cells_handled": int(nan_handled),
        "start_date": work["timestamp"].iloc[0].strftime("%Y-%m-%d"),
        "end_date": work["timestamp"].iloc[-1].strftime("%Y-%m-%d"),
        "has_enough_for_ema200": bool(has_enough_ema200),
        "warnings": warnings,
    }
    return work, quality_report


def load_from_csv(
    path_or_text: Union[str, Path],
    symbol: Optional[str] = None,
    is_raw_text: bool = False,
) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """Load and validate OHLCV data from a CSV file path or raw CSV text."""
    try:
        if is_raw_text:
            df = pd.read_csv(io.StringIO(str(path_or_text)))
            label = "File CSV (Upload)"
        else:
            p = Path(path_or_text)
            if not p.exists():
                raise ValueError(f"Không tìm thấy file CSV tại đường dẫn: {p}")
            df = pd.read_csv(p)
            label = f"File CSV ({p.name})"
    except ValueError:
        raise
    except Exception as exc:
        raise ValueError(f"Không thể đọc dữ liệu CSV: {exc}") from exc

    return validate_and_clean_ohlcv(df, symbol=symbol, source_label=label)


def load_from_json(
    path_or_text: Union[str, Path],
    symbol: Optional[str] = None,
    is_raw_text: bool = False,
) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """
    Load and validate OHLCV data from a JSON file path or raw JSON text.
    Supports:
    - List of records: [{"timestamp": ..., "open": ..., ...}, ...]
    - Wrapped object:  {"data": [...]} or {"candles": [...]} or {"records": [...]}
    - Columnar dict:   {"t": [...], "o": [...], "h": [...], "l": [...], "c": [...], "v": [...]}
    """
    try:
        if is_raw_text:
            payload = json.loads(str(path_or_text))
            label = "File JSON (Upload)"
        else:
            p = Path(path_or_text)
            if not p.exists():
                raise ValueError(f"Không tìm thấy file JSON tại đường dẫn: {p}")
            payload = json.loads(p.read_text(encoding="utf-8"))
            label = f"File JSON ({p.name})"
    except ValueError:
        raise
    except Exception as exc:
        raise ValueError(f"Định dạng JSON không hợp lệ: {exc}") from exc

    if isinstance(payload, dict):
        for key in ("data", "candles", "records", "items", "ohlcv"):
            if key in payload and isinstance(payload[key], list):
                payload = payload[key]
                break

    try:
        df = pd.DataFrame(payload)
    except Exception as exc:
        raise ValueError(f"Không thể chuyển cấu trúc JSON sang bảng OHLCV: {exc}") from exc

    return validate_and_clean_ohlcv(df, symbol=symbol, source_label=label)


def load_from_hose_api(
    symbol: str,
    start_date: str = "2021-01-01",
    end_date: Optional[str] = None,
) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """
    Load OHLCV data for a Vietnamese stock from DNSE EntradeX / VNDIRECT public API.
    Falls back to local cached raw HOSE CSV if API is temporarily unreachable.
    """
    sym = symbol.strip().upper()
    if not sym:
        raise ValueError("Vui lòng nhập mã cổ phiếu (ví dụ: CTG, VCB, MBB).")

    end_str = end_date or datetime.now().strftime("%Y-%m-%d")
    try:
        df_raw = fetch_ohlcv(sym, start=start_date, end=end_str)
        return validate_and_clean_ohlcv(
            df_raw,
            symbol=sym,
            source_label=f"API Công khai DNSE / VNDIRECT ({sym})",
        )
    except Exception as api_exc:
        if RAW_HOSE_CSV.exists():
            cached = pd.read_csv(RAW_HOSE_CSV)
            if "symbol" in cached.columns and sym in cached["symbol"].astype(str).str.upper().values:
                df_clean, report = validate_and_clean_ohlcv(
                    cached,
                    symbol=sym,
                    source_label=f"Dữ liệu lưu cục bộ HOSE ({sym} — dự phòng API)",
                )
                report["warnings"].append(f"API tạm gián đoạn ({api_exc}); đã tự động dùng dữ liệu cục bộ.")
                return df_clean, report
        raise ValueError(f"Không thể tải dữ liệu cho mã {sym} từ API công khai: {api_exc}") from api_exc
