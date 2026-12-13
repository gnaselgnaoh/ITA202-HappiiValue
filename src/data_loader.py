"""
Data Loader for HOSE Banking Stocks (2021-01-01 to 2026-11-15).

Free public data sources (no API key required):
- Daily OHLCV (split-adjusted): DNSE EntradeX Chart API (fallback: VNDIRECT dchart API)
- Quarterly Financials & Ratios: Vietcap IQ Insight Public API
"""

from __future__ import annotations

import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional

import numpy as np
import pandas as pd
import requests

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"

START_DATE = "2021-01-01"
END_DATE = "2026-11-15"

# 18 Commercial Banks listed on HOSE
HOSE_BANKS: List[Dict[str, str]] = [
    {"symbol": "VCB", "name": "Ngân hàng TMCP Ngoại thương Việt Nam", "short_name": "Vietcombank", "tier": "Quốc doanh (Big 4)"},
    {"symbol": "BID", "name": "Ngân hàng TMCP Đầu tư và Phát triển Việt Nam", "short_name": "BIDV", "tier": "Quốc doanh (Big 4)"},
    {"symbol": "CTG", "name": "Ngân hàng TMCP Công thương Việt Nam", "short_name": "VietinBank", "tier": "Quốc doanh (Big 4)"},
    {"symbol": "TCB", "name": "Ngân hàng TMCP Kỹ thương Việt Nam", "short_name": "Techcombank", "tier": "Tư nhân lớn"},
    {"symbol": "MBB", "name": "Ngân hàng TMCP Quân đội", "short_name": "MBBank", "tier": "Tư nhân lớn"},
    {"symbol": "ACB", "name": "Ngân hàng TMCP Á Châu", "short_name": "ACB", "tier": "Tư nhân lớn"},
    {"symbol": "VPB", "name": "Ngân hàng TMCP Việt Nam Thịnh Vượng", "short_name": "VPBank", "tier": "Tư nhân lớn"},
    {"symbol": "HDB", "name": "Ngân hàng TMCP Phát triển TP.HCM", "short_name": "HDBank", "tier": "Tư nhân lớn"},
    {"symbol": "STB", "name": "Ngân hàng TMCP Sài Gòn Thương Tín", "short_name": "Sacombank", "tier": "Tư nhân lớn"},
    {"symbol": "TPB", "name": "Ngân hàng TMCP Tiên Phong", "short_name": "TPBank", "tier": "Tư nhân vừa"},
    {"symbol": "VIB", "name": "Ngân hàng TMCP Quốc tế Việt Nam", "short_name": "VIB", "tier": "Tư nhân vừa"},
    {"symbol": "SHB", "name": "Ngân hàng TMCP Sài Gòn - Hà Nội", "short_name": "SHB", "tier": "Tư nhân vừa"},
    {"symbol": "LPB", "name": "Ngân hàng TMCP Lộc Phát Việt Nam", "short_name": "LPBank", "tier": "Tư nhân vừa"},
    {"symbol": "MSB", "name": "Ngân hàng TMCP Hàng Hải Việt Nam", "short_name": "MSB", "tier": "Tư nhân vừa"},
    {"symbol": "OCB", "name": "Ngân hàng TMCP Phương Đông", "short_name": "OCB", "tier": "Tư nhân vừa"},
    {"symbol": "EIB", "name": "Ngân hàng TMCP Xuất Nhập Khẩu Việt Nam", "short_name": "Eximbank", "tier": "Tư nhân vừa"},
    {"symbol": "SSB", "name": "Ngân hàng TMCP Đông Nam Á", "short_name": "SeABank", "tier": "Tư nhân vừa"},
    {"symbol": "NAB", "name": "Ngân hàng TMCP Nam Á", "short_name": "Nam A Bank", "tier": "Tư nhân vừa"},
]

HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36",
    "Accept": "application/json",
    "Referer": "https://trading.vietcap.com.vn/",
}


def _date_to_ts(date_str: str) -> int:
    dt = datetime.strptime(date_str, "%Y-%m-%d").replace(tzinfo=timezone.utc)
    return int(dt.timestamp())


def fetch_ohlcv(
    symbol: str,
    start_date: str = START_DATE,
    end_date: str = END_DATE,
    is_index: bool = False,
) -> pd.DataFrame:
    """Fetch daily OHLCV from DNSE EntradeX (fallback to VNDIRECT)."""
    ts_from = _date_to_ts(start_date)
    ts_to = _date_to_ts(end_date) + 86400

    # Primary: DNSE EntradeX
    endpoint = "index" if is_index else "stock"
    dnse_url = (
        f"https://services.entrade.com.vn/chart-api/v2/ohlcs/{endpoint}"
        f"?from={ts_from}&to={ts_to}&symbol={symbol}&resolution=1D"
    )
    data = None
    try:
        r = requests.get(dnse_url, headers=HEADERS, timeout=15)
        if r.ok:
            payload = r.json()
            if payload.get("t"):
                data = payload
    except Exception:
        data = None

    # Fallback: VNDIRECT dchart
    if data is None:
        vnd_url = (
            f"https://dchart-api.vndirect.com.vn/dchart/history"
            f"?resolution=D&symbol={symbol}&from={ts_from}&to={ts_to}"
        )
        r = requests.get(vnd_url, headers=HEADERS, timeout=15)
        r.raise_for_status()
        payload = r.json()
        if payload.get("t"):
            data = payload

    if not data or not data.get("t"):
        raise ValueError(f"No OHLCV data returned for {symbol}")

    df = pd.DataFrame(
        {
            "date": pd.to_datetime(data["t"], unit="s", utc=True)
            .tz_convert("Asia/Ho_Chi_Minh")
            .strftime("%Y-%m-%d"),
            "symbol": symbol,
            "open": pd.to_numeric(data["o"], errors="coerce"),
            "high": pd.to_numeric(data["h"], errors="coerce"),
            "low": pd.to_numeric(data["l"], errors="coerce"),
            "close": pd.to_numeric(data["c"], errors="coerce"),
            "volume": pd.to_numeric(data["v"], errors="coerce"),
        }
    )

    # DNSE returns stock prices in thousands of VND (e.g. 48.65 = 48,650 VND); normalize to VND
    if not is_index and df["close"].median() < 1000:
        for col in ["open", "high", "low", "close"]:
            df[col] = (df[col] * 1000.0).round(2)

    df = df[(df["date"] >= start_date) & (df["date"] <= end_date)].copy()
    df = df.drop_duplicates(subset=["date", "symbol"]).sort_values("date").reset_index(drop=True)
    return df


def fetch_quarterly_financials(symbol: str) -> pd.DataFrame:
    """
    Fetch quarterly financial ratios and core statement items from Vietcap IQ Insight API.
    Computes split-adjusted EPS_TTM, BVPS, ROE, Market Cap, Net Profit Growth (YoY),
    plus banking-specific health metrics (NIM, CIR, ROA, NPL).
    """
    base = f"https://iq.vietcap.com.vn/api/iq-insight-service/v1/company/{symbol}"

    # 1. Quarterly TTM ratios (shares, marketCap, roe, roa, nim, cir, npl, pe, pb)
    r_stats = requests.get(f"{base}/statistics-financial", headers=HEADERS, timeout=15)
    r_stats.raise_for_status()
    stats_list = r_stats.json().get("data", []) or []

    # 2. Quarterly Income Statement (isa22: Net profit attributable to parent, isa20: Net profit)
    r_inc = requests.get(
        f"{base}/financial-statement?section=INCOME_STATEMENT", headers=HEADERS, timeout=15
    )
    r_inc.raise_for_status()
    inc_quarters = r_inc.json().get("data", {}).get("quarters", []) or []

    # 3. Quarterly Balance Sheet (bsa78: Owner's equity, bsa53: Total assets)
    r_bs = requests.get(
        f"{base}/financial-statement?section=BALANCE_SHEET", headers=HEADERS, timeout=15
    )
    r_bs.raise_for_status()
    bs_quarters = r_bs.json().get("data", {}).get("quarters", []) or []

    df_stats = pd.DataFrame(stats_list)
    if df_stats.empty:
        raise ValueError(f"No statistics-financial data for {symbol}")

    df_stats["year"] = pd.to_numeric(df_stats["year"], errors="coerce").astype("Int64")
    df_stats["quarter"] = pd.to_numeric(df_stats["quarter"], errors="coerce").astype("Int64")
    df_stats = df_stats.dropna(subset=["year", "quarter"]).copy()
    df_stats = df_stats[df_stats["quarter"].isin([1, 2, 3, 4])].copy()

    # Keep relevant columns from statistics-financial
    stat_cols = [
        "year",
        "quarter",
        "numberOfSharesMktCap",
        "marketCap",
        "roe",
        "roa",
        "pe",
        "pb",
        "netInterestMargin",
        "costToIncome",
        "npl",
        "debtToEquity",
        "loansGrowth",
        "depositGrowth",
    ]
    for c in stat_cols:
        if c not in df_stats.columns:
            df_stats[c] = np.nan
    df_stats = df_stats[stat_cols].drop_duplicates(subset=["year", "quarter"])

    # Parse Income Statement quarters
    df_inc = pd.DataFrame(inc_quarters)
    if not df_inc.empty:
        df_inc["year"] = pd.to_numeric(df_inc["yearReport"], errors="coerce").astype("Int64")
        df_inc["quarter"] = pd.to_numeric(df_inc["lengthReport"], errors="coerce").astype("Int64")
        df_inc["net_profit_q"] = pd.to_numeric(
            df_inc.get("isa22", df_inc.get("isa20")), errors="coerce"
        )
        if "isa20" in df_inc.columns:
            df_inc["net_profit_q"] = df_inc["net_profit_q"].fillna(
                pd.to_numeric(df_inc["isa20"], errors="coerce")
            )
        df_inc["nii_q"] = pd.to_numeric(df_inc.get("isb27"), errors="coerce")
        df_inc = df_inc[["year", "quarter", "net_profit_q", "nii_q"]].drop_duplicates(
            subset=["year", "quarter"]
        )
    else:
        df_inc = pd.DataFrame(columns=["year", "quarter", "net_profit_q", "nii_q"])

    # Parse Balance Sheet quarters
    df_bs = pd.DataFrame(bs_quarters)
    if not df_bs.empty:
        df_bs["year"] = pd.to_numeric(df_bs["yearReport"], errors="coerce").astype("Int64")
        df_bs["quarter"] = pd.to_numeric(df_bs["lengthReport"], errors="coerce").astype("Int64")
        df_bs["equity"] = pd.to_numeric(df_bs.get("bsa78"), errors="coerce")
        df_bs["total_assets"] = pd.to_numeric(df_bs.get("bsa53"), errors="coerce")
        df_bs = df_bs[["year", "quarter", "equity", "total_assets"]].drop_duplicates(
            subset=["year", "quarter"]
        )
    else:
        df_bs = pd.DataFrame(columns=["year", "quarter", "equity", "total_assets"])

    # Merge all 3 tables on (year, quarter)
    df = df_stats.merge(df_inc, on=["year", "quarter"], how="left").merge(
        df_bs, on=["year", "quarter"], how="left"
    )
    df = df.sort_values(["year", "quarter"]).reset_index(drop=True)
    df["symbol"] = symbol

    # Quarter end date
    quarter_end_map = {1: "03-31", 2: "06-30", 3: "09-30", 4: "12-31"}
    df["quarter_end"] = df.apply(
        lambda r: f"{int(r['year'])}-{quarter_end_map[int(r['quarter'])]}", axis=1
    )

    # Compute TTM Net Profit (sum of 4 consecutive quarters) and YoY Net Profit Growth
    df["net_profit_ttm"] = df["net_profit_q"].rolling(4, min_periods=4).sum()
    df["net_profit_growth_yoy"] = (
        df["net_profit_ttm"] - df["net_profit_ttm"].shift(4)
    ) / df["net_profit_ttm"].shift(4).abs()

    # Latest share count (for split-adjusted EPS and BVPS matching adjusted Close price)
    valid_shares = df["numberOfSharesMktCap"].dropna()
    latest_shares = float(valid_shares.iloc[-1]) if not valid_shares.empty else np.nan
    df["latest_shares"] = latest_shares

    # Unadjusted (historical) EPS & BVPS
    df["eps_raw"] = df["net_profit_ttm"] / df["numberOfSharesMktCap"]
    df["bvps_raw"] = df["equity"] / df["numberOfSharesMktCap"]

    # Split-adjusted EPS & BVPS (same per-share basis as adjusted OHLCV Close!)
    df["eps"] = df["net_profit_ttm"] / latest_shares
    df["bvps"] = df["equity"] / latest_shares

    # Convert ratios to percentage / clean units
    df["roe_pct"] = pd.to_numeric(df["roe"], errors="coerce") * 100.0
    df["roa_pct"] = pd.to_numeric(df["roa"], errors="coerce") * 100.0
    df["nim_pct"] = pd.to_numeric(df["netInterestMargin"], errors="coerce") * 100.0
    df["cir_pct"] = pd.to_numeric(df["costToIncome"], errors="coerce") * 100.0
    df["npl_pct"] = pd.to_numeric(df["npl"], errors="coerce") * 100.0
    df["profit_growth_pct"] = df["net_profit_growth_yoy"] * 100.0
    df["market_cap_bn"] = pd.to_numeric(df["marketCap"], errors="coerce") / 1e9  # Tỷ VND
    df["total_assets_bn"] = pd.to_numeric(df["total_assets"], errors="coerce") / 1e9
    df["equity_bn"] = pd.to_numeric(df["equity"], errors="coerce") / 1e9

    return df


def download_all_data(
    start_date: str = START_DATE,
    end_date: str = END_DATE,
    save_dir: Optional[Path] = None,
) -> Dict[str, pd.DataFrame]:
    """Download all HOSE banking OHLCV, quarterly financials, and VN-Index benchmark."""
    out_dir = Path(save_dir) if save_dir else RAW_DIR
    out_dir.mkdir(parents=True, exist_ok=True)

    ohlcv_frames: List[pd.DataFrame] = []
    fin_frames: List[pd.DataFrame] = []

    print(f"Downloading data for {len(HOSE_BANKS)} HOSE banks ({start_date} -> {end_date})...")
    for i, bank in enumerate(HOSE_BANKS, 1):
        sym = bank["symbol"]
        try:
            df_p = fetch_ohlcv(sym, start_date=start_date, end_date=end_date)
            ohlcv_frames.append(df_p)

            df_f = fetch_quarterly_financials(sym)
            fin_frames.append(df_f)

            print(
                f"  [{i:02d}/{len(HOSE_BANKS)}] {sym:4s} | "
                f"OHLCV: {len(df_p):4d} rows ({df_p['date'].min()} -> {df_p['date'].max()}) | "
                f"Financials: {len(df_f):2d} quarters ({df_f['quarter_end'].min()} -> {df_f['quarter_end'].max()})"
            )
            time.sleep(0.15)
        except Exception as e:
            print(f"  [{i:02d}/{len(HOSE_BANKS)}] {sym:4s} FAILED: {e}")

    # VN-Index benchmark
    df_vni = fetch_ohlcv("VNINDEX", start_date=start_date, end_date=end_date, is_index=True)
    print(f"  [IDX] VNINDEX | {len(df_vni)} rows ({df_vni['date'].min()} -> {df_vni['date'].max()})")

    df_ohlcv_all = pd.concat(ohlcv_frames, ignore_index=True)
    df_fin_all = pd.concat(fin_frames, ignore_index=True)
    df_meta = pd.DataFrame(HOSE_BANKS)

    # Save raw CSV files
    df_ohlcv_all.to_csv(out_dir / "hose_banks_ohlcv_raw.csv", index=False)
    df_fin_all.to_csv(out_dir / "hose_banks_financials_raw.csv", index=False)
    df_vni.to_csv(out_dir / "vnindex_ohlcv_raw.csv", index=False)
    df_meta.to_csv(out_dir / "banks_metadata.csv", index=False)

    print("\nSaved raw datasets to:", out_dir)
    print(f"  - hose_banks_ohlcv_raw.csv:      {df_ohlcv_all.shape}")
    print(f"  - hose_banks_financials_raw.csv: {df_fin_all.shape}")
    print(f"  - vnindex_ohlcv_raw.csv:         {df_vni.shape}")

    return {
        "ohlcv": df_ohlcv_all,
        "financials": df_fin_all,
        "vnindex": df_vni,
        "metadata": df_meta,
    }


if __name__ == "__main__":
    download_all_data()
