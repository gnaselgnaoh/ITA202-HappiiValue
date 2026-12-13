"""
Realistic HOSE Walk-Forward Backtester for HappiiValue v2.

Simulates investing in undervalued HOSE banking stocks with:
- Entry rule: Buy top undervalued stocks (Upside >= entry_upside_pct), up to max_positions slots.
- Exit rules:
  1. Take Profit when market price >= Fair Value (Upside <= take_profit_upside_pct).
  2. Stop-Loss when market price <= stop_loss_price (supports both dynamic ATR(14) and fixed %).
- HOSE market realism:
  - Buy fee: 0.15%
  - Sell fee + securities transfer tax: 0.25%
  - T+2.5 settlement constraint: cannot sell until at least 3 trading sessions after buy.
- Benchmarks: Equal-Weight HOSE Banking Index (Buy & Hold) and VN-Index.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional

import numpy as np
import pandas as pd

from src.valuation import ValuationEngine

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROCESSED_PATH = PROJECT_ROOT / "data" / "processed" / "hose_banks_clean.csv"
VNINDEX_PATH = PROJECT_ROOT / "data" / "raw" / "vnindex_ohlcv_raw.csv"
BACKTEST_DIR = PROJECT_ROOT / "data" / "backtest"

BUY_FEE_RATE = 0.0015   # 0.15%
SELL_FEE_RATE = 0.0025  # 0.15% fee + 0.10% tax
MIN_HOLD_DAYS = 3       # T+2.5 settlement on HOSE


@dataclass
class Position:
    symbol: str
    entry_date: str
    entry_price: float
    shares: int
    stop_loss_price: float
    target_price: float
    days_held: int = 0


def run_backtest(
    df_scored: Optional[pd.DataFrame] = None,
    start_date: str = "2025-01-02",
    end_date: str = "2026-11-13",
    initial_capital: float = 100_000_000.0,
    entry_upside_pct: float = 15.0,
    take_profit_upside_pct: float = 0.0,
    stop_loss_mode: str = "atr",
    fixed_stop_pct: float = 7.0,
    max_positions: int = 5,
) -> Dict[str, Any]:
    """Run chronological portfolio backtest and return metrics, equity curve, and trade log."""
    if df_scored is None:
        df_clean = pd.read_csv(PROCESSED_PATH)
        engine = ValuationEngine()
        df_scored = engine.score_dataframe(df_clean)

    sub = df_scored[(df_scored["date"] >= start_date) & (df_scored["date"] <= end_date)].copy()
    sub = sub.sort_values(["date", "symbol"]).reset_index(drop=True)
    dates = sorted(sub["date"].unique())
    if len(dates) < 5:
        raise ValueError("Khoảng thời gian backtest quá ngắn (cần ít nhất 5 phiên giao dịch).")

    # Index rows by date for fast daily simulation
    by_date = {d: g.set_index("symbol") for d, g in sub.groupby("date")}

    cash = float(initial_capital)
    positions: Dict[str, Position] = {}
    trades: List[Dict[str, Any]] = []
    equity_records: List[Dict[str, Any]] = []
    total_fees_vnd = 0.0

    # Equal-weight Banking Sector Buy & Hold benchmark
    first_day = by_date[dates[0]]
    bench_symbols = list(first_day.index)
    bench_weights = {s: (initial_capital / len(bench_symbols)) / float(first_day.loc[s, "close"]) for s in bench_symbols}

    # Optional VN-Index benchmark
    vni_map: Dict[str, float] = {}
    if VNINDEX_PATH.exists():
        df_vni = pd.read_csv(VNINDEX_PATH)
        df_vni = df_vni[(df_vni["date"] >= start_date) & (df_vni["date"] <= end_date)]
        if not df_vni.empty:
            vni_base = float(df_vni.iloc[0]["close"])
            vni_map = {r["date"]: initial_capital * (float(r["close"]) / vni_base) for _, r in df_vni.iterrows()}

    last_known_prices: Dict[str, float] = {s: float(first_day.loc[s, "close"]) for s in bench_symbols}

    for d in dates:
        day_df = by_date[d]
        for sym in day_df.index:
            last_known_prices[sym] = float(day_df.loc[sym, "close"])

        # 1. Update holding days & check exits (Stop-Loss or Take-Profit after T+2.5)
        to_close: List[tuple[str, str]] = []
        for sym, pos in positions.items():
            pos.days_held += 1
            if sym not in day_df.index or pos.days_held < MIN_HOLD_DAYS:
                continue
            row = day_df.loc[sym]
            price = float(row["close"])
            upside = float(row["upside_pct"])
            if price <= pos.stop_loss_price:
                to_close.append((sym, "Cắt lỗ (Stop-Loss)"))
            elif upside <= take_profit_upside_pct:
                to_close.append((sym, "Chốt lời (Đạt giá trị hợp lý)"))

        day_buys: List[str] = []
        day_sells: List[str] = []

        for sym, reason in to_close:
            pos = positions.pop(sym)
            exit_price = float(day_df.loc[sym, "close"])
            gross_proceeds = pos.shares * exit_price
            sell_fee = gross_proceeds * SELL_FEE_RATE
            total_fees_vnd += sell_fee
            net_proceeds = gross_proceeds - sell_fee
            cash += net_proceeds
            cost_basis = pos.shares * pos.entry_price * (1.0 + BUY_FEE_RATE)
            pnl_vnd = net_proceeds - cost_basis
            pnl_pct = (pnl_vnd / cost_basis) * 100.0 if cost_basis > 0 else 0.0
            day_sells.append(f"BÁN {sym} ({'SL' if 'Cắt lỗ' in reason else 'TP'})")
            trades.append(
                {
                    "symbol": sym,
                    "entry_date": pos.entry_date,
                    "exit_date": d,
                    "entry_price": round(pos.entry_price, 0),
                    "stop_loss_price": round(pos.stop_loss_price, 0),
                    "target_price": round(pos.target_price, 0),
                    "exit_price": round(exit_price, 0),
                    "shares": pos.shares,
                    "days_held": pos.days_held,
                    "pnl_vnd": round(pnl_vnd, 0),
                    "pnl_pct": round(pnl_pct, 2),
                    "reason": reason,
                }
            )

        # 2. Check new entries if slots available
        open_slots = max_positions - len(positions)
        if open_slots > 0 and cash > 1_000_000:
            candidates = day_df[
                (day_df["upside_pct"] >= entry_upside_pct)
                & (~day_df.index.isin(positions.keys()))
            ].sort_values("upside_pct", ascending=False)

            for sym, row in candidates.iterrows():
                if open_slots <= 0:
                    break
                price = float(row["close"])
                lot_cost = price * 100.0 * (1.0 + BUY_FEE_RATE)
                if lot_cost > cash:
                    continue
                atr = float(row.get("atr_14", 0.0))
                fair_val = float(row["fair_value"])
                # Adapt slot count for small accounts so >= 1 HOSE lot (100 shares) can always be bought
                effective_slots = min(open_slots, max(1, int(cash // lot_cost)))
                slot_budget = cash / effective_slots
                shares = int((slot_budget / (1.0 + BUY_FEE_RATE)) // (price * 100)) * 100
                if shares <= 0:
                    continue

                if stop_loss_mode == "fixed":
                    sl_pct = float(min(max(fixed_stop_pct, 3.0), 25.0))
                else:
                    sl_pct = float(min(max((2.0 * atr / price) * 100.0, 4.0), 12.0))
                stop_price = round(price * (1.0 - sl_pct / 100.0), -1)

                buy_fee = shares * price * BUY_FEE_RATE
                cost = shares * price + buy_fee
                if cost > cash:
                    continue
                total_fees_vnd += buy_fee
                cash -= cost
                day_buys.append(f"MUA {sym}")
                positions[sym] = Position(
                    symbol=sym,
                    entry_date=d,
                    entry_price=price,
                    shares=shares,
                    stop_loss_price=stop_price,
                    target_price=fair_val,
                )
                open_slots -= 1

        # 3. Mark-to-market daily portfolio value
        pos_value = sum(pos.shares * last_known_prices.get(sym, pos.entry_price) for sym, pos in positions.items())
        total_equity = cash + pos_value
        bench_equity = sum(bench_weights[s] * last_known_prices.get(s, 0.0) for s in bench_symbols)
        equity_records.append(
            {
                "date": d,
                "strategy_vnd": round(total_equity, 0),
                "benchmark_bank_vnd": round(bench_equity, 0),
                "vnindex_vnd": round(vni_map.get(d, np.nan), 0) if d in vni_map else None,
                "active_positions": len(positions),
                "buy_marker": round(total_equity, 0) if day_buys else None,
                "sell_marker": round(total_equity, 0) if day_sells else None,
                "events": " · ".join(day_buys + day_sells) if (day_buys or day_sells) else None,
            }
        )

    eq_df = pd.DataFrame(equity_records)
    eq_df["strategy_ret"] = eq_df["strategy_vnd"].pct_change().fillna(0.0)
    eq_df["peak"] = eq_df["strategy_vnd"].cummax()
    eq_df["drawdown_pct"] = ((eq_df["strategy_vnd"] - eq_df["peak"]) / eq_df["peak"]) * 100.0

    final_val = float(eq_df["strategy_vnd"].iloc[-1])
    bench_final = float(eq_df["benchmark_bank_vnd"].iloc[-1])
    total_return_pct = ((final_val - initial_capital) / initial_capital) * 100.0
    bench_return_pct = ((bench_final - initial_capital) / initial_capital) * 100.0
    n_years = max(len(dates) / 252.0, 1 / 252.0)
    cagr_pct = ((final_val / initial_capital) ** (1.0 / n_years) - 1.0) * 100.0
    max_dd_pct = float(eq_df["drawdown_pct"].min())

    std_daily = float(eq_df["strategy_ret"].std())
    sharpe = float((eq_df["strategy_ret"].mean() / std_daily) * np.sqrt(252)) if std_daily > 1e-9 else 0.0

    # Also summarize open positions at end_date
    open_pos_summary = []
    for sym, pos in positions.items():
        cur_p = last_known_prices.get(sym, pos.entry_price)
        unrealized_pct = ((cur_p - pos.entry_price) / pos.entry_price) * 100.0
        open_pos_summary.append(
            {
                "symbol": sym,
                "entry_date": pos.entry_date,
                "entry_price": round(pos.entry_price, 0),
                "stop_loss_price": round(pos.stop_loss_price, 0),
                "target_price": round(pos.target_price, 0),
                "current_price": round(cur_p, 0),
                "shares": pos.shares,
                "days_held": pos.days_held,
                "unrealized_pct": round(unrealized_pct, 2),
                "unrealized_vnd": round((cur_p - pos.entry_price) * pos.shares, 0),
            }
        )

    n_trades = len(trades)
    sl_count = sum(1 for t in trades if "Cắt lỗ" in t["reason"])
    tp_count = sum(1 for t in trades if "Chốt lời" in t["reason"])
    all_pnls = [t["pnl_pct"] for t in trades] + [p["unrealized_pct"] for p in open_pos_summary]
    wins_all = [p for p in all_pnls if p > 0]
    losses_all = [p for p in all_pnls if p <= 0]
    win_rate_pct = (len(wins_all) / len(all_pnls) * 100.0) if all_pnls else 0.0
    avg_win_pct = float(np.mean(wins_all)) if wins_all else 0.0
    avg_loss_pct = float(np.mean(losses_all)) if losses_all else 0.0
    avg_hold_days = float(np.mean([t["days_held"] for t in trades])) if trades else 0.0

    # Replace NaN with None for clean JSON serialization
    eq_export = eq_df[
        ["date", "strategy_vnd", "benchmark_bank_vnd", "vnindex_vnd", "drawdown_pct", "buy_marker", "sell_marker", "events"]
    ].copy()
    eq_export = eq_export.where(pd.notna(eq_export), None)

    return {
        "params": {
            "start_date": dates[0],
            "end_date": dates[-1],
            "initial_capital": initial_capital,
            "entry_upside_pct": entry_upside_pct,
            "stop_loss_mode": stop_loss_mode,
            "fixed_stop_pct": fixed_stop_pct,
            "max_positions": max_positions,
        },
        "metrics": {
            "final_value_vnd": round(final_val, 0),
            "total_profit_vnd": round(final_val - initial_capital, 0),
            "total_return_pct": round(total_return_pct, 2),
            "benchmark_bank_return_pct": round(bench_return_pct, 2),
            "alpha_vs_bank_pct": round(total_return_pct - bench_return_pct, 2),
            "cagr_pct": round(cagr_pct, 2),
            "max_drawdown_pct": round(max_dd_pct, 2),
            "win_rate_pct": round(win_rate_pct, 2),
            "sharpe_ratio": round(sharpe, 2),
            "total_closed_trades": n_trades,
            "open_positions_count": len(open_pos_summary),
            "stop_loss_count": sl_count,
            "take_profit_count": tp_count,
            "avg_win_pct": round(avg_win_pct, 2),
            "avg_loss_pct": round(avg_loss_pct, 2),
            "avg_hold_days": round(avg_hold_days, 1),
            "total_fees_vnd": round(total_fees_vnd, 0),
        },
        "equity_curve": eq_export.to_dict(orient="records"),
        "trades": trades,
        "open_positions": open_pos_summary,
    }


if __name__ == "__main__":
    BACKTEST_DIR.mkdir(parents=True, exist_ok=True)
    res_atr = run_backtest(stop_loss_mode="atr")
    res_fix = run_backtest(stop_loss_mode="fixed", fixed_stop_pct=7.0)
    print("Backtest (ATR Dynamic Stop-Loss):", res_atr["metrics"])
    print("Backtest (Fixed -7% Stop-Loss):  ", res_fix["metrics"])
    pd.DataFrame(res_atr["equity_curve"]).to_csv(BACKTEST_DIR / "equity_curve_atr.csv", index=False)
    pd.DataFrame(res_atr["trades"]).to_csv(BACKTEST_DIR / "trades_atr.csv", index=False)
