"""Phụ lục A (Hướng dẫn Cài đặt & Khởi chạy) và Phụ lục B (Nhật ký Backtest & Kiểm thử 20 Phiên Gần Nhất)."""

from __future__ import annotations

from pathlib import Path
import joblib
import numpy as np
import pandas as pd

from src.backtester import run_backtest
from src.valuation import ValuationEngine

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent.parent


def _build_backtest_and_live20_appendix() -> str:
    clean_csv = PROJECT_ROOT / "data" / "processed" / "hose_banks_clean.csv"
    df_clean = pd.read_csv(clean_csv, parse_dates=["date"])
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
    trades = res.get("trades", [])
    trade_rows = []
    for i, tr in enumerate(trades, 1):
        trade_rows.append(
            f"<tr>"
            f"<td class='center'>{i}</td>"
            f"<td class='center'><strong>{tr.get('symbol', '')}</strong></td>"
            f"<td class='center'>{tr.get('entry_date', '')}</td>"
            f"<td class='center'>{tr.get('exit_date', 'Đang giữ')}</td>"
            f"<td class='num'>{tr.get('shares', 0):,.0f}</td>"
            f"<td class='num'>{tr.get('entry_price', 0):,.0f}đ</td>"
            f"<td class='num'>{tr.get('exit_price', 0):,.0f}đ</td>"
            f"<td class='num'>{tr.get('return_pct', 0):+.2f}%</td>"
            f"<td>{tr.get('exit_reason', tr.get('status', ''))}</td>"
            f"</tr>"
        )

    fc_model = joblib.load(PROJECT_ROOT / "models" / "forecast_model.pkl")
    live20 = df_clean[df_clean["split"] == "live_20d"].copy()
    fc_features = [
        "eps", "bvps", "roe_pct", "log_market_cap", "profit_growth_pct",
        "lag_1", "lag_2", "ma5", "ma20", "prev_price_range", "prev_return_pct",
        "atr_14", "volume_ma5_ratio",
    ]
    live20_rows = []
    if not live20.empty and all(c in live20.columns for c in fc_features):
        live20["pred"] = fc_model.predict(live20[fc_features])
        for sym, grp in live20.groupby("symbol"):
            err = (grp["close"] - grp["pred"]).abs()
            mae = float(err.mean())
            rmse = float(np.sqrt(((grp["close"] - grp["pred"]) ** 2).mean()))
            mape = float((err / grp["close"].clip(lower=1)).mean() * 100.0)
            live20_rows.append(
                f"<tr>"
                f"<td class='center'><strong>{sym}</strong></td>"
                f"<td class='center'>{len(grp)} phiên</td>"
                f"<td class='num'>{grp['close'].mean():,.0f}đ</td>"
                f"<td class='num'>{grp['pred'].mean():,.0f}đ</td>"
                f"<td class='num'>{mae:,.0f}đ</td>"
                f"<td class='num'>{rmse:,.0f}đ</td>"
                f"<td class='num'>{mape:.2f}%</td>"
                f"</tr>"
            )

    return f"""
<section class="chapter page-break" id="appendix-b">
  <h1 class="chapter-title" id="sec-app-b" data-toc="1" data-title="PHỤ LỤC B: NHẬT KÝ GIAO DỊCH BACKTEST VÀ KIỂM THỬ 20 PHIÊN GẦN NHẤT">
    PHỤ LỤC B: NHẬT KÝ GIAO DỊCH BACKTEST VÀ KIỂM THỬ 20 PHIÊN GẦN NHẤT
  </h1>

  <h2>B.1. Nhật ký chi tiết các lệnh giao dịch thực tế trong Backtest Walk-Forward (01/2025 – 11/2026)</h2>
  <p>
    Bảng B.1 ghi nhận toàn bộ các lệnh mua – bán được hệ thống thực thi tự động trong giai đoạn kiểm thử ngoài mẫu gần 2 năm
    (vốn khởi điểm 100 triệu đồng, phí mua 0.15%, phí+thuế bán 0.25%, lô 100 CP và chu kỳ T+2.5), minh chứng tính minh bạch
    của con số lợi nhuận <strong>{res.get('total_return_pct', 0):+.2f}%</strong> (vượt ngành Ngân hàng <strong>{res.get('benchmark_bank_return_pct', 0):+.2f}%</strong>).
  </p>
  <div class="table-caption" id="tbl-b-1" data-lot="Bảng B.1: Nhật ký giao dịch chi tiết của chiến lược HappiiValue trong Backtest Walk-Forward">
    Bảng B.1: Nhật ký giao dịch chi tiết của chiến lược HappiiValue trong Backtest Walk-Forward
  </div>
  <table class="std-table compact">
    <thead>
      <tr>
        <th style="width: 6%;">STT</th>
        <th style="width: 8%;">Mã</th>
        <th style="width: 12%;">Ngày mua</th>
        <th style="width: 12%;">Ngày bán</th>
        <th style="width: 9%;">SL (CP)</th>
        <th style="width: 12%;">Giá mua</th>
        <th style="width: 12%;">Giá bán</th>
        <th style="width: 10%;">Lãi/Lỗ</th>
        <th style="width: 19%;">Lý do đóng lệnh</th>
      </tr>
    </thead>
    <tbody>
      {"".join(trade_rows)}
    </tbody>
  </table>

  <div class="page-break"></div>
  <h2>B.2. Bảng sai số dự báo chi tiết trên 20 phiên giao dịch gần nhất (Lab 8 — từng ngân hàng)</h2>
  <p>
    Bảng B.2 trình bày độ lệch dự báo chi tiết (MAE, RMSE, MAPE) của mô hình trên 20 phiên giao dịch hoàn toàn mới chưa từng
    xuất hiện trong tập huấn luyện cho từng ngân hàng trong 18 ngân hàng HOSE.
  </p>
  <div class="table-caption" id="tbl-b-2" data-lot="Bảng B.2: Kết quả kiểm thử 20 phiên giao dịch gần nhất chi tiết cho 18 ngân hàng HOSE">
    Bảng B.2: Kết quả kiểm thử 20 phiên giao dịch gần nhất chi tiết cho 18 ngân hàng HOSE
  </div>
  <table class="std-table compact">
    <thead>
      <tr>
        <th style="width: 10%;">Mã CP</th>
        <th style="width: 13%;">Số phiên</th>
        <th style="width: 17%;">Giá thực TB</th>
        <th style="width: 17%;">Giá dự báo TB</th>
        <th style="width: 15%;">MAE (VND)</th>
        <th style="width: 15%;">RMSE (VND)</th>
        <th style="width: 13%;">MAPE (%)</th>
      </tr>
    </thead>
    <tbody>
      {"".join(live20_rows)}
    </tbody>
  </table>
</section>
"""


def render_references_and_appendices() -> str:
    app_b = _build_backtest_and_live20_appendix()
    return f"""
<section class="chapter page-break" id="appendix-a">
  <h1 class="chapter-title" id="sec-app-a" data-toc="1" data-title="PHỤ LỤC A: HƯỚNG DẪN CÀI ĐẶT VÀ KHỞI CHẠY HỆ THỐNG">
    PHỤ LỤC A: HƯỚNG DẪN CÀI ĐẶT VÀ KHỞI CHẠY HỆ THỐNG
  </h1>

  <h2>A.1. Yêu cầu môi trường cài đặt</h2>
  <ul>
    <li><strong>Hệ điều hành:</strong> Linux / macOS / Windows 10–11 (khuyến nghị Python 3.10 – 3.12 và Node.js 18+).</li>
    <li><strong>Thư viện Python:</strong> Được liệt kê đầy đủ tại file <code>requirements.txt</code> (<code>pandas</code>, <code>numpy</code>, <code>scikit-learn</code>, <code>joblib</code>, <code>fastapi</code>, <code>uvicorn</code>, <code>requests</code>, <code>matplotlib</code>, <code>seaborn</code>).</li>
    <li><strong>Cấu trúc thư mục gọn gàng:</strong> Toàn bộ dữ liệu nằm tại <code>data/</code>, mã nguồn xử lý &amp; học máy tại <code>src/</code>, mô hình đã huấn luyện tại <code>models/</code>, 4 Jupyter Notebooks tại <code>notebooks/</code>, ứng dụng web tại <code>webapp/</code> và kiểm thử tự động tại <code>tests/</code>.</li>
  </ul>

  <h2>A.2. Khởi chạy toàn bộ Ứng dụng Web chỉ bằng một câu lệnh</h2>
  <p>
    Hệ thống đã đóng gói sẵn tập lệnh khởi chạy tại thư mục gốc dự án (<code>HappiiValue_v2/run_app.sh</code>).
    Máy chủ FastAPI sẽ tự động nạp các mô hình <code>.pkl</code> đã huấn luyện và phục vụ giao diện React đã biên dịch tại địa chỉ
    <code>http://127.0.0.1:8000</code>:
  </p>
  <div class="code-block">cd HappiiValue_v2
./run_app.sh
# Mở trình duyệt tại: http://127.0.0.1:8000</div>

  <h2>A.3. Chạy độc lập Module Phân tích Kỹ thuật 5-EMA + MACD qua dòng lệnh (CLI)</h2>
  <p>
    Giảng viên hoặc lập trình viên có thể kiểm thử độc lập module <code>src/ta_signals/</code> trực tiếp trên Terminal
    mà không cần bật Web App:
  </p>
  <div class="code-block"># 1. Quét tín hiệu cổ phiếu ngân hàng HOSE trực tiếp từ API công khai
.venv/bin/python -m src.ta_signals.cli --source hose --symbol CTG --capital 100000000 --risk 1.5 --rr 2.0 --sl-method ema50 --hose-lot

# 2. Quét tín hiệu từ file CSV tĩnh
.venv/bin/python -m src.ta_signals.cli --source csv --path data/raw/hose_banks_ohlcv_raw.csv --symbol VCB --capital 50000000 --risk 2.0 --rr 2.5

# 3. Chạy toàn bộ bộ kiểm thử đơn vị (Unit Tests)
.venv/bin/python -m unittest tests/test_ta_signals.py -v</div>

  <h2>A.4. Cập nhật Link Video Demo hoặc thông tin bìa và xuất lại PDF</h2>
  <p>
    Toàn bộ thông tin trang bìa, danh sách thành viên và đường link Video Demo được quản lý tập trung tại file
    <code>reports/final_100p_report/report_config.json</code>. Sau khi chỉnh sửa, chỉ cần chạy đúng một lệnh sau
    để tự động cập nhật lại toàn bộ mục lục và xuất file PDF mới:
  </p>
  <div class="code-block">.venv/bin/python reports/final_100p_report/build_report.py</div>
</section>
{app_b}
"""
