"""
Standalone CLI runner for the Technical Analysis Signal & Risk Management Module.

Examples:
  python -m src.ta_signals.cli --source hose --symbol CTG --capital 100000000 --risk 1.5 --rr 2.0
  python -m src.ta_signals.cli --source csv --path data/raw/hose_banks_ohlcv_raw.csv --symbol VCB
"""

from __future__ import annotations

import argparse
import sys

from src.ta_signals.indicators import add_technical_indicators
from src.ta_signals.ingestion import (
    load_from_csv,
    load_from_hose_api,
    load_from_json,
)
from src.ta_signals.risk_sizing import enrich_signals_with_plans
from src.ta_signals.strategy import scan_signals


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Automated Technical Trading Signal & Risk Management Scanner (5-EMA + MACD)"
    )
    parser.add_argument("--source", choices=["hose", "csv", "json"], default="hose")
    parser.add_argument("--symbol", default="CTG", help="Mã cổ phiếu ngân hàng HOSE (ví dụ: CTG, VCB, MBB)")
    parser.add_argument("--path", default="", help="Path to CSV or JSON file when source is csv/json")
    parser.add_argument("--capital", type=float, default=100_000_000.0, help="Total account capital")
    parser.add_argument("--risk", type=float, default=1.5, help="Max risk % per trade (e.g. 1.5)")
    parser.add_argument("--rr", type=float, default=2.0, help="Target Risk:Reward ratio (min 2.0)")
    parser.add_argument("--sl-method", choices=["ema50", "atr", "swing"], default="ema50")
    parser.add_argument("--hose-lot", action="store_true", help="Round quantity to HOSE 100-share lots")
    args = parser.parse_args()

    try:
        if args.source == "hose":
            df, report = load_from_hose_api(args.symbol)
        elif args.source == "csv":
            df, report = load_from_csv(args.path, symbol=args.symbol or None)
        else:
            df, report = load_from_json(args.path, symbol=args.symbol or None)

        df_ind = add_technical_indicators(df)
        _, raw_signals, latest = scan_signals(df_ind)
        plans = enrich_signals_with_plans(
            df=df_ind,
            signals=raw_signals,
            total_capital=args.capital,
            risk_pct=args.risk,
            rr_ratio=args.rr,
            sl_method=args.sl_method,
            hose_lot_round=args.hose_lot,
        )
    except Exception as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 1

    print("=" * 95)
    print(f"MODULE GỢI Ý GIAO DỊCH TỰ ĐỘNG (5-EMA + MACD) | {report['symbol']} | {report['source']}")
    print(f"Dữ liệu: {report['valid_rows']} nến ({report['start_date']} -> {report['end_date']}) | Đủ EMA200: {report['has_enough_for_ema200']}")
    for w in report["warnings"]:
        print(f"  [!] {w}")
    print(f"Nến gần nhất ({latest['timestamp']}): Close = {latest['close']:,.2f} | Tín hiệu = {latest['signal']}")
    print("-" * 95)

    if not plans:
        print("Không có tín hiệu nào thỏa mãn đồng thời cả 3 điều kiện (5-EMA + Cắt/Dốc EMA 10/20/50 + MACD).")
        print("=" * 95)
        return 0

    header = f"{'Thời gian':<14} {'Lệnh':<6} {'Entry':>12} {'Stop Loss':>12} {'Take Profit':>12} {'Khối lượng':>14} {'Rủi ro dự kiến':>16}"
    print(header)
    print("-" * 95)
    for p in plans:
        print(
            f"{p['timestamp']:<14} {p['signal']:<6} "
            f"{p['entry_price']:>12,.2f} {p['stop_loss']:>12,.2f} {p['take_profit']:>12,.2f} "
            f"{p['position_size']:>14,.2f} {p['risk_amount']:>16,.2f}"
        )
    print("=" * 95)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
