"""Chương 4: Kết quả Đạt được (Mô hình Học máy, Chiến lược Kỹ thuật & Sản phẩm Web App)."""

from __future__ import annotations

from pathlib import Path
import pandas as pd

from reports.final_100p_report.chapters.ch04_case_studies import render_ch04_case_studies
from src.ta_signals import (
    add_technical_indicators,
    enrich_signals_with_plans,
    load_from_csv,
    scan_signals,
)
from src.valuation import ValuationEngine, classify_signal

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent.parent
FIG_DIR = PROJECT_ROOT / "reports" / "figures"


def _fig_html(fig_id: str, filename: str, caption: str) -> str:
    p = FIG_DIR / filename
    return f"""
  <div class="figure-block" id="{fig_id}" data-lof="{caption}">
    <img src="file://{p}" alt="{caption}" />
    <div class="figure-caption">{caption}</div>
  </div>
"""


def _build_model_table(csv_name: str) -> str:
    path = PROJECT_ROOT / "models" / csv_name
    df = pd.read_csv(path)
    rows = []
    for _, r in df.iterrows():
        rows.append(
            f"<tr>"
            f"<td><strong>{r['Model']}</strong></td>"
            f"<td class='num'>{r['Train_R2']:.4f}</td>"
            f"<td class='num'>{r['Test_R2']:.4f}</td>"
            f"<td class='num'>{r['Test_RMSE']:,.0f}</td>"
            f"<td class='num'>{r['Test_MAE']:,.0f}</td>"
            f"<td class='num'>{r['Test_MAPE_pct']:.2f}%</td>"
            f"<td class='num'>{r['Overfit_Gap_R2']:+.4f}</td>"
            f"</tr>"
        )
    return "\n".join(rows)


def _build_cluster_table() -> str:
    path = PROJECT_ROOT / "models" / "bank_clusters.csv"
    df = pd.read_csv(path)
    rows = []
    for _, r in df.iterrows():
        rows.append(
            f"<tr>"
            f"<td class='center'><strong>{r['symbol']}</strong></td>"
            f"<td>{r.get('cluster_label', r.get('cluster', ''))}</td>"
            f"<td class='num'>{r.get('annual_return_pct', 0):.1f}%</td>"
            f"<td class='num'>{r.get('annual_volatility_pct', 0):.1f}%</td>"
            f"<td class='num'>{r.get('avg_roe_pct', 0):.1f}%</td>"
            f"</tr>"
        )
    return "\n".join(rows)


def _build_ta_signals_table(symbol: str = "CTG") -> str:
    raw_csv = PROJECT_ROOT / "data" / "raw" / "hose_banks_ohlcv_raw.csv"
    df, _ = load_from_csv(raw_csv, symbol=symbol)
    df_ind = add_technical_indicators(df)
    df_sc, raw_sigs, _ = scan_signals(df_ind)
    plans = enrich_signals_with_plans(
        df_sc, raw_sigs, total_capital=100_000_000, risk_pct=1.5, rr_ratio=2.0, sl_method="ema50", hose_lot_round=True
    )
    rows = []
    for p in plans:
        rows.append(
            f"<tr>"
            f"<td class='center'>{p['timestamp']}</td>"
            f"<td class='center'><strong>{p['signal']}</strong></td>"
            f"<td class='num'>{p['entry_price']:,.0f}đ</td>"
            f"<td class='num'>{p['stop_loss']:,.0f}đ (-{p['sl_distance_pct']:.1f}%)</td>"
            f"<td class='num'>{p['take_profit']:,.0f}đ (+{p['tp_distance_pct']:.1f}%)</td>"
            f"<td class='num'>{p['position_size']:,.0f} CP</td>"
            f"<td class='num'>{p['risk_amount']:,.0f}đ</td>"
            f"</tr>"
        )
    return "\n".join(rows)


def _build_all_banks_ta_summary() -> str:
    raw_csv = PROJECT_ROOT / "data" / "raw" / "hose_banks_ohlcv_raw.csv"
    raw_all = pd.read_csv(raw_csv)
    symbols = sorted(raw_all["symbol"].astype(str).str.upper().unique().tolist())
    rows = []
    for sym in symbols:
        sub = raw_all[raw_all["symbol"].astype(str).str.upper() == sym]
        df_ta, _ = load_from_csv(sub.to_csv(index=False), symbol=sym, is_raw_text=True)
        df_ind = add_technical_indicators(df_ta)
        df_sc, raw_sigs, _ = scan_signals(df_ind)
        plans = enrich_signals_with_plans(
            df_sc, raw_sigs, total_capital=100_000_000, risk_pct=1.5, rr_ratio=2.0, sl_method="ema50", hose_lot_round=True
        )
        b_cnt = sum(1 for p in plans if p["signal"] == "BUY")
        s_cnt = sum(1 for p in plans if p["signal"] == "SELL")
        if plans:
            lp = plans[-1]
            last_str = f"{lp['signal']} ({lp['timestamp']})"
            entry_str = f"{lp['entry_price']:,.0f}đ"
            sl_str = f"{lp['stop_loss']:,.0f}đ"
            tp_str = f"{lp['take_profit']:,.0f}đ"
            qty_str = f"{lp['position_size']:,.0f} CP"
        else:
            last_str, entry_str, sl_str, tp_str, qty_str = "Chưa có", "—", "—", "—", "—"
        rows.append(
            f"<tr>"
            f"<td class='center'><strong>{sym}</strong></td>"
            f"<td class='center'>{len(plans)} ({b_cnt}M / {s_cnt}B)</td>"
            f"<td class='center'>{last_str}</td>"
            f"<td class='num'>{entry_str}</td>"
            f"<td class='num'>{sl_str}</td>"
            f"<td class='num'>{tp_str}</td>"
            f"<td class='num'>{qty_str}</td>"
            f"</tr>"
        )
    return "\n".join(rows)


def _build_18_banks_valuation_summary() -> str:
    clean_csv = PROJECT_ROOT / "data" / "processed" / "hose_banks_clean.csv"
    df_clean = pd.read_csv(clean_csv, parse_dates=["date"])
    df_scored = ValuationEngine().score_dataframe(df_clean)
    latest = (
        df_scored.sort_values(["symbol", "date"])
        .groupby("symbol", as_index=False)
        .tail(1)
        .sort_values("upside_pct", ascending=False)
    )
    rows = []
    for _, r in latest.iterrows():
        close = float(r["close"])
        fv = float(r["fair_value"])
        up = float(r["upside_pct"])
        pb = close / max(float(r["bvps"]), 1.0)
        roe = float(r["roe_pct"])
        sig = classify_signal(up)["label"]
        rows.append(
            f"<tr>"
            f"<td class='center'><strong>{r['symbol']}</strong></td>"
            f"<td class='num'>{close:,.0f}đ</td>"
            f"<td class='num'>{fv:,.0f}đ</td>"
            f"<td class='num'><strong>{up:+.1f}%</strong></td>"
            f"<td class='num'>{pb:.2f}x</td>"
            f"<td class='num'>{roe:.1f}%</td>"
            f"<td class='center'>{sig}</td>"
            f"</tr>"
        )
    return "\n".join(rows)


def render_ch04() -> str:
    val_rows = _build_model_table("valuation_comparison.csv")
    fc_rows = _build_model_table("forecast_comparison.csv")
    cluster_rows = _build_cluster_table()
    ctg_ta_rows = _build_ta_signals_table("CTG")
    all_ta_rows = _build_all_banks_ta_summary()
    all_val_rows = _build_18_banks_valuation_summary()

    return f"""
<section class="chapter page-break" id="ch4">
  <h1 class="chapter-title" id="sec-4" data-toc="1" data-title="CHƯƠNG 4: KẾT QUẢ ĐẠT ĐƯỢC — MÔ HÌNH, CHIẾN LƯỢC VÀ ỨNG DỤNG WEB">
    CHƯƠNG 4: KẾT QUẢ ĐẠT ĐƯỢC — MÔ HÌNH, CHIẾN LƯỢC VÀ ỨNG DỤNG WEB
  </h1>

  <h2 id="sec-4-1" data-toc="2" data-title="4.1. Kết quả Khám phá Dữ liệu (EDA) ngành Ngân hàng HOSE">
    4.1. Kết quả Khám phá Dữ liệu (EDA) ngành Ngân hàng HOSE
  </h2>
  <p>
    Tập dữ liệu sạch <code>hose_banks_clean.csv</code> bao phủ giai đoạn 02/2021 – 11/2026 với 18 ngân hàng HOSE (hơn 25.800 dòng,
    0 giá trị khuyết thiếu ở các biến lõi, 0 dòng trùng lặp). Giai đoạn khám phá dữ liệu (EDA) cho thấy ba quy luật kinh tế nổi bật:
    (1) chu kỳ tăng giảm của nhóm ngân hàng đồng pha chặt chẽ với chỉ số VN-Index và mặt bằng lãi suất; (2) sự phân hóa rõ rệt về
    quy mô và định giá giữa nhóm ngân hàng quốc doanh (VCB, BID, CTG) và nhóm thương mại cổ phần; và (3) mối tương quan tuyến tính
    dương rất mạnh giữa thị giá đóng cửa với hai biến nền tảng là <code>BVPS</code> và <code>EPS</code>.
  </p>

  {_fig_html("fig-4-1", "fig01_price_volume_trends.png", "Hình 4.1: Diễn biến thị giá điều chỉnh và tổng khối lượng giao dịch nhóm Ngân hàng HOSE (2021–2026).")}
  <p>
    Quan sát Hình 4.1 cho thấy sau nhịp điều chỉnh mạnh của toàn thị trường năm 2022 do chu kỳ thắt chặt tiền tệ, nhóm cổ phiếu ngân hàng
    bước vào pha phục hồi và phân hóa tích cực suốt giai đoạn 2023–2026. Khối lượng giao dịch bùng nổ tại các vùng tạo đáy và vùng bứt phá
    cho thấy dòng tiền tổ chức tập trung rất cao vào nhóm ngành này.
  </p>

  {_fig_html("fig-4-2", "fig02_distributions_boxplots.png", "Hình 4.2: Phân phối (Histogram) và biểu đồ hộp (Boxplot) các chỉ số tài chính sau khi xử lý ngoại lai.")}
  {_fig_html("fig-4-3", "fig03_correlation_heatmap.png", "Hình 4.3: Ma trận tương quan Pearson giữa các chỉ số tài chính, đặc trưng kỹ thuật và thị giá đóng cửa.")}
  <p>
    Từ Hình 4.2 và Hình 4.3, có thể nhận thấy rõ hiện tượng <strong>đa cộng tuyến</strong> giữa các chỉ tiêu cơ bản (<code>EPS</code>,
    <code>BVPS</code>, <code>ROE</code> và <code>Vốn hóa</code> có hệ số tương quan cao với nhau). Đây chính là căn cứ thực nghiệm quan
    trọng để nhóm đưa <strong>Ridge Regression (L2 Regularization)</strong> vào so sánh bên cạnh Hồi quy Tuyến tính cơ sở.
  </p>

  <h2 id="sec-4-2" data-toc="2" data-title="4.2. Kết quả Huấn luyện, So sánh Đa mô hình và Tinh chỉnh Siêu tham số">
    4.2. Kết quả Huấn luyện, So sánh Đa mô hình và Tinh chỉnh Siêu tham số
  </h2>

  <h3>4.2.1. Mô hình cơ sở (Baseline Linear Regression — Giai đoạn 1)</h3>
  <p>
    Mô hình Hồi quy Tuyến tính cơ sở được huấn luyện trên tập Train (<code>02/2021 – 12/2024</code>) và đánh giá trên tập Test
    (<code>01/2025 – 10/2026</code>). Hình 4.4 minh họa mức độ bám sát giữa giá dự đoán và thị giá thực tế cùng phân bố phần dư (Residual)
    của mô hình cơ sở.
  </p>
  {_fig_html("fig-4-4", "fig04_baseline_actual_residual.png", "Hình 4.4: So sánh giá thực tế với giá dự đoán và phân bố phần dư của Mô hình cơ sở (Linear Regression).")}

  <h3>4.2.2. So sánh 5 mô hình trên Nhánh A (Định giá Cơ bản — 9 chỉ số BCTC)</h3>
  <p>
    Bảng 4.1 tổng hợp kết quả đối chiếu toàn diện 5 thuật toán trên bài toán cốt lõi của ứng dụng Web: <strong>Định giá hợp lý cổ phiếu
    chỉ từ 9 chỉ số tài chính doanh nghiệp</strong> (không dùng giá phiên hôm qua).
  </p>

  <div class="table-caption" id="tbl-4-1" data-lot="Bảng 4.1: So sánh hiệu suất 5 mô hình trên Nhánh Định giá Cơ bản (Train 2021–2024 vs Test 2025–2026)">
    Bảng 4.1: So sánh hiệu suất 5 mô hình trên Nhánh Định giá Cơ bản (Train 2021–2024 vs Test 2025–2026)
  </div>
  <table class="std-table">
    <thead>
      <tr>
        <th style="width: 26%;">Mô hình</th>
        <th>Train R²</th>
        <th>Test R²</th>
        <th>Test RMSE (VND)</th>
        <th>Test MAE (VND)</th>
        <th>Test MAPE</th>
        <th>Chênh Train–Test</th>
      </tr>
    </thead>
    <tbody>
      {val_rows}
    </tbody>
  </table>
  <p>
    <strong>Phân tích nguyên nhân Ridge Regression (L2) chiến thắng vượt trội:</strong> Trên tập kiểm thử tương lai 2025–2026,
    <strong>Ridge Regression (L2)</strong> đạt <strong>Test R² = 0.7013</strong> (giải thích 70.1% biến động thị giá ngân hàng hoàn toàn
    từ báo cáo tài chính), vượt xa Random Forest (<code>0.5796</code>), Decision Tree và KNN (<code>0.4752</code>). Lý do kinh tế rất rõ
    ràng: giai đoạn 2025–2026 nhiều ngân hàng đạt mức EPS và BVPS cao hơn đỉnh lịch sử giai đoạn huấn luyện 2021–2024. Các mô hình dạng cây
    (Decision Tree / Random Forest) và láng giềng gần nhất (KNN) chỉ có thể dự đoán nằm bên trong biên giá đã từng thấy trong quá khứ (không
    ngoại suy được), đồng thời KNN có dấu hiệu Overfitting mạnh (Train R² = 0.9777 nhưng Test R² tụt xuống 0.4752). Ngược lại, Ridge L2 vừa
    khử tốt đa cộng tuyến giữa EPS–BVPS–ROE, vừa ngoại suy tuyến tính mượt mà khi ngân hàng tăng trưởng vượt đỉnh cũ.
  </p>

  <h3>4.2.3. So sánh 5 mô hình trên Nhánh B (Dự báo Tổng hợp — 13 biến Tài chính + Kỹ thuật)</h3>
  <p>
    Khi bổ sung đầy đủ các đặc trưng kỹ thuật tạo mới ở Lab 2 (<code>Lag_1</code>, <code>Lag_2</code>, <code>MA5</code>, <code>MA20</code>,
    <code>High-Low</code>, <code>Return</code>, <code>ATR_14</code>), cả 5 mô hình đều đạt độ chính xác rất cao trên tập kiểm thử theo ngày
    như thể hiện tại Bảng 4.2.
  </p>

  <div class="table-caption" id="tbl-4-2" data-lot="Bảng 4.2: So sánh hiệu suất 5 mô hình trên Nhánh Dự báo Tổng hợp (13 biến Tài chính + Kỹ thuật)">
    Bảng 4.2: So sánh hiệu suất 5 mô hình trên Nhánh Dự báo Tổng hợp (13 biến Tài chính + Kỹ thuật)
  </div>
  <table class="std-table">
    <thead>
      <tr>
        <th style="width: 26%;">Mô hình</th>
        <th>Train R²</th>
        <th>Test R²</th>
        <th>Test RMSE (VND)</th>
        <th>Test MAE (VND)</th>
        <th>Test MAPE</th>
        <th>Chênh Train–Test</th>
      </tr>
    </thead>
    <tbody>
      {fc_rows}
    </tbody>
  </table>

  <h3>4.2.4. Trực quan hóa Cây quyết định, Learning Curves, Tinh chỉnh Tham số &amp; Feature Importance</h3>
  {_fig_html("fig-4-5", "fig05_decision_tree_viz.png", "Hình 4.5: Trực quan hóa cấu trúc nhánh chia của mô hình Decision Tree (giới hạn độ sâu để chống Overfitting).")}
  {_fig_html("fig-4-6", "fig06_learning_curves.png", "Hình 4.6: Đường cong học tập (Learning Curves) phân tích hiện tượng Bias – Variance giữa tập Train và Validation.")}
  {_fig_html("fig-4-7", "fig07_tuning_curves.png", "Hình 4.7: Kết quả tinh chỉnh siêu tham số (GridSearchCV + TimeSeriesSplit) cho KNN (n_neighbors), Decision Tree (max_depth) và Random Forest.")}
  {_fig_html("fig-4-8", "fig08_feature_importance.png", "Hình 4.8: Mức độ quan trọng của các đặc trưng (Feature Importance từ Random Forest) trên cả hai nhánh mô hình.")}
  <p>
    Biểu đồ <strong>Feature Importance</strong> (Hình 4.8) khẳng định hoàn toàn lý thuyết tài chính ngân hàng: ở nhánh định giá cơ bản,
    <strong>BVPS (Giá trị sổ sách)</strong> và <strong>EPS (Lợi nhuận trên mỗi cổ phiếu)</strong> chiếm tỷ trọng đóng góp lớn nhất vào việc
    hình thành mức giá hợp lý của ngân hàng, theo sau là quy mô vốn hóa và tỷ suất sinh lời ROE.
  </p>

  <h2 id="sec-4-3" data-toc="2" data-title="4.3. Kết quả Phân cụm K-Means 18 Ngân hàng theo Rủi ro – Sinh lời">
    4.3. Kết quả Phân cụm K-Means 18 Ngân hàng theo Rủi ro – Sinh lời
  </h2>
  <p>
    Áp dụng thuật toán K-Means (Lab 5) và phương pháp khuỷu tay (Elbow Method) chọn được số cụm tối ưu <strong>K = 3</strong>.
    Hình 4.9 và Bảng 4.3 trình bày sự phân nhóm 18 ngân hàng HOSE theo mức độ sinh lời – biến động rủi ro, giúp người dùng dễ dàng
    lựa chọn nhóm cổ phiếu khớp với khẩu vị chịu đựng rủi ro của bản thân.
  </p>
  {_fig_html("fig-4-9", "fig09_kmeans_elbow_clusters.png", "Hình 4.9: Biểu đồ khuỷu tay (Elbow Method) và phân cụm K-Means (K = 3) 18 ngân hàng HOSE.")}

  <div class="table-caption" id="tbl-4-3" data-lot="Bảng 4.3: Kết quả phân cụm 18 ngân hàng HOSE theo thuật toán K-Means (K = 3)">
    Bảng 4.3: Kết quả phân cụm 18 ngân hàng HOSE theo thuật toán K-Means (K = 3)
  </div>
  <table class="std-table compact">
    <thead>
      <tr>
        <th style="width: 14%;">Mã CP</th>
        <th style="width: 38%;">Nhóm phân cụm (Khẩu vị rủi ro)</th>
        <th style="width: 16%;">Sinh lời năm</th>
        <th style="width: 16%;">Biến động năm</th>
        <th style="width: 16%;">ROE trung bình</th>
      </tr>
    </thead>
    <tbody>
      {cluster_rows}
    </tbody>
  </table>

  <h2 id="sec-4-4" data-toc="2" data-title="4.4. Kiểm thử 20 phiên gần nhất (Lab 8), Xếp hạng Định giá và Backtest">
    4.4. Kiểm thử 20 phiên gần nhất (Lab 8), Xếp hạng Định giá và Backtest
  </h2>
  <p>
    Trên <strong>20 phiên giao dịch gần nhất</strong> được giữ riêng hoàn toàn ngoài quá trình huấn luyện (360 mẫu cho 18 ngân hàng),
    mô hình đạt sai số phần trăm trung bình <strong>MAPE ≈ 1.55%</strong> (độ bám sát thực tế ~98.5%). Hình 4.10 và Hình 4.11 minh họa
    kết quả kiểm thử 20 phiên cuối cùng bảng xếp hạng biên an toàn (<em>Upside %</em>) của 18 ngân hàng HOSE.
  </p>
  {_fig_html("fig-4-10", "fig10_live_20sessions.png", "Hình 4.10: Kết quả chạy dự báo thực tế trên 20 phiên giao dịch gần nhất (Lab 8 — chưa từng xuất hiện khi huấn luyện).")}
  {_fig_html("fig-4-11", "fig11_valuation_upside.png", "Hình 4.11: So sánh Thị giá thực tế với Giá trị hợp lý ước tính (Fair Value) và biên an toàn Upside của 18 ngân hàng HOSE.")}

  <div class="table-caption" id="tbl-4-4b" data-lot="Bảng 4.4: Bảng xếp hạng định giá hợp lý và biên an toàn (Upside) của 18 ngân hàng HOSE">
    Bảng 4.4: Bảng xếp hạng định giá hợp lý và biên an toàn (Upside) của 18 ngân hàng HOSE
  </div>
  <table class="std-table compact">
    <thead>
      <tr>
        <th style="width: 10%;">Mã CP</th>
        <th style="width: 15%;">Thị giá</th>
        <th style="width: 16%;">Fair Value</th>
        <th style="width: 14%;">Upside (%)</th>
        <th style="width: 12%;">P/B</th>
        <th style="width: 13%;">ROE</th>
        <th style="width: 20%;">Khuyến nghị</th>
      </tr>
    </thead>
    <tbody>
      {all_val_rows}
    </tbody>
  </table>

  <h3>4.4.1. Kết quả kiểm chứng ngược Walk-Forward Backtest (01/2025 – 11/2026)</h3>
  <p>
    Chạy mô phỏng đầu tư thực tế với số vốn ban đầu <strong>100 triệu đồng</strong> trong giai đoạn gần 2 năm kiểm thử ngoài mẫu
    (<code>02/01/2025 – 13/11/2026</code>), áp dụng quy tắc mua các mã có <code>Upside &ge; +15%</code>, cắt lỗ động theo
    <strong>ATR(14)</strong>, trừ đủ phí mua <code>0.15%</code>, phí + thuế bán <code>0.25%</code>, làm tròn lô 100 CP và tuân thủ
    chu kỳ thanh toán <strong>T+2.5</strong>. Kết quả ghi nhận tài sản tăng từ 100 triệu lên <strong>143,2 triệu đồng (+43,21%)</strong>,
    vượt trội so với chiến lược Mua &amp; Giữ đều 18 ngân hàng HOSE (<strong>+29,0%</strong>), tạo ra mức lợi nhuận vượt trội
    <strong>Alpha = +14,20%</strong> với hệ số Sharpe đạt <code>0.93</code> và tỷ lệ lệnh thắng <code>54,55%</code>.
  </p>
  {_fig_html("fig-4-12", "fig14_backtest_equity_curve.png", "Hình 4.12: Đường cong tăng trưởng tài sản Backtest Walk-Forward (Vốn 100 triệu VND, 01/2025 – 11/2026).")}

  <h2 id="sec-4-5" data-toc="2" data-title="4.5. Kết quả Module Gợi ý Giao dịch Kỹ thuật (5-EMA + MACD &amp; Quản trị Vốn)">
    4.5. Kết quả Module Gợi ý Giao dịch Kỹ thuật (5-EMA + MACD &amp; Quản trị Vốn)
  </h2>
  <p>
    Thử nghiệm module độc lập <code>src/ta_signals/</code> trên chuỗi lịch sử <strong>1.480 phiên</strong> của cổ phiếu ngân hàng
    <strong>CTG (VietinBank)</strong> giai đoạn <code>01/2021 – 12/2026</code> với cấu hình: Tổng vốn <code>100.000.000đ</code>,
    rủi ro tối đa <code>1.5%/lệnh</code> (tương đương <code>1.500.000đ</code>), tỷ lệ <code>R:R = 1:2</code>, cắt lỗ theo đường
    <code>EMA 50</code> và làm tròn lô 100 CP HOSE. Hệ thống lọc chính xác <strong>8 tín hiệu đạt chuẩn cả 3 điều kiện</strong>
    (6 tín hiệu MUA, 2 tín hiệu BÁN), được minh họa trực quan tại Hình 4.13 và chi tiết kế hoạch từng lệnh tại Bảng 4.4.
  </p>
  {_fig_html("fig-4-13", "fig13_ta_signals_ctg.png", "Hình 4.13: Minh họa quét tín hiệu 5-EMA + MACD (12, 26, 9) trên cổ phiếu CTG (mũi tên BUY/SELL và đường Entry/SL/TP).")}

  <div class="table-caption" id="tbl-4-4" data-lot="Bảng 4.4: Danh sách tín hiệu 5-EMA + MACD và Kế hoạch quản trị vốn thực tế trên mã CTG (Vốn 100 triệu, Rủi ro 1.5%, R:R 1:2)">
    Bảng 4.4: Danh sách tín hiệu 5-EMA + MACD và Kế hoạch quản trị vốn thực tế trên mã CTG (Vốn 100tr, Rủi ro 1.5%, R:R 1:2)
  </div>
  <table class="std-table compact">
    <thead>
      <tr>
        <th style="width: 13%;">Thời gian</th>
        <th style="width: 9%;">Lệnh</th>
        <th style="width: 14%;">Entry</th>
        <th style="width: 18%;">Stop Loss</th>
        <th style="width: 18%;">Take Profit (1:2)</th>
        <th style="width: 13%;">Khối lượng</th>
        <th style="width: 15%;">Rủi ro dự kiến</th>
      </tr>
    </thead>
    <tbody>
      {ctg_ta_rows}
    </tbody>
  </table>
  <p>
    Có thể thấy tại mọi lệnh trong Bảng 4.4, khoản rủi ro dự kiến đều được khống chế nghiêm ngặt ở mức xấp xỉ hoặc thấp hơn ngân sách
    <code>1.500.000đ</code> (1.5% vốn), đảm bảo không có bất kỳ lệnh sai nào có thể gây tổn thất nghiêm trọng cho tài khoản nhà đầu tư.
    Để cung cấp cái nhìn toàn diện cho toàn ngành, Bảng 4.5 tổng hợp kết quả quét tín hiệu 5-EMA + MACD trên tất cả 18 ngân hàng HOSE
    với cùng thiết lập quản trị vốn (100 triệu đồng, rủi ro 1.5%/lệnh, R:R 1:2, SL theo EMA 50).
  </p>

  <div class="table-caption" id="tbl-4-5" data-lot="Bảng 4.5: Tổng hợp kết quả quét tín hiệu kỹ thuật 5-EMA + MACD trên toàn bộ 18 ngân hàng HOSE (2021–2026)">
    Bảng 4.5: Tổng hợp kết quả quét tín hiệu kỹ thuật 5-EMA + MACD trên toàn bộ 18 ngân hàng HOSE (2021–2026)
  </div>
  <table class="std-table compact">
    <thead>
      <tr>
        <th style="width: 9%;">Mã CP</th>
        <th style="width: 15%;">Tổng tín hiệu</th>
        <th style="width: 19%;">Tín hiệu gần nhất</th>
        <th style="width: 14%;">Entry</th>
        <th style="width: 14%;">Stop Loss</th>
        <th style="width: 14%;">Take Profit</th>
        <th style="width: 15%;">Khối lượng</th>
      </tr>
    </thead>
    <tbody>
      {all_ta_rows}
    </tbody>
  </table>

  <h2 id="sec-4-6" data-toc="2" data-title="4.6. Sản phẩm Ứng dụng Web HappiiValue v2 và Luồng Thao tác Thực tế">
    4.6. Sản phẩm Ứng dụng Web HappiiValue v2 và Luồng Thao tác Thực tế
  </h2>
  <p>
    Toàn bộ mô hình học máy (<code>.pkl</code>), bộ tính rủi ro, bộ Backtest và module kỹ thuật 5-EMA + MACD đã được đóng gói hoàn chỉnh
    thành ứng dụng web chạy cục bộ bằng một lệnh duy nhất (<code>./run_app.sh</code> tại <code>http://127.0.0.1:8000</code>). Dưới đây là
    mô tả chi tiết luồng tương tác thực tế trên 7 màn hình chính của ứng dụng:
  </p>
  <ol>
    <li><strong>Màn hình Tổng quan (Dashboard):</strong> Hiển thị 4 thẻ KPI ngành ngân hàng (số mã rẻ, trung vị Upside, trạng thái dữ liệu),
      hai danh sách tách bạch hoàn toàn (không trùng mã) gồm <em>Cổ phiếu Định giá Hấp dẫn nhất</em> và <em>Cổ phiếu Rủi ro cao / Định giá cao</em>,
      khối biến động 5 phiên gần nhất và <em>Bản đồ Cơ hội (Rẻ vs. An toàn)</em> toàn chiều rộng có thuật toán chống chồng nhãn 8 hướng.</li>
    <li><strong>Màn hình Khám phá (Stock Discovery) &amp; So sánh mã:</strong> Cho phép tìm kiếm tức thì hoặc lọc theo trạng thái định giá
      (Rẻ / Hợp lý / Đắt), xu hướng (Tăng / Đi ngang / Giảm) và mức độ rủi ro (Thấp / Trung bình / Cao). Người dùng chọn 2–4 mã để mở hộp
      thoại <em>So sánh trực tiếp</em> hoặc bấm <code>+ Thêm mã Ngân hàng mới</code> để nạp trực tuyến các ngân hàng ngoài HOSE (như BAB, ABB, KLB)
      trong khoảng 4 giây; nếu nhập mã khác ngành (như FPT, HPG), hệ thống tự động từ chối để giữ đúng chuẩn ngành.</li>
    <li><strong>Ngăn xem nhanh (Quick Drawer) &amp; Trang Chi tiết cổ phiếu:</strong> Khi bấm vào bất kỳ mã nào, Ngăn xem nhanh trượt ra
      từ cạnh phải giúp xem biểu đồ 6 tháng và tính nhanh kế hoạch mua mà không mất trang lọc. Khi mở toàn trang, người dùng xem biểu đồ 4 lớp
      (Thị giá thực đường đen, Giá trị hợp lý bậc thang xanh, Vùng mua tham chiếu xanh nhạt, Đường cắt lỗ đỏ), bảng chấm điểm <em>Sức khỏe Tài chính
      4 trụ cột (/100)</em>, diễn giải định giá bằng tiếng Việt dễ hiểu, minh bạch chất lượng dữ liệu và <em>Công cụ Tính Kế hoạch &amp; Rủi ro</em>.</li>
    <li><strong>Màn hình Danh mục (Portfolio):</strong> Bao gồm 2 phân hệ: (a) <em>Danh mục của tôi</em> (nhập mã, số lượng, giá vốn hoặc bấm
      1 nút "Dùng thử danh mục mẫu 3 mã" để xem Lãi/Lỗ, Khoảng cách tới Cắt lỗ, Biểu đồ tỷ trọng và cảnh báo Rủi ro tập trung khi 1 mã vượt 40%
      tổng vốn); (b) <em>Gợi ý Phân bổ Tự động</em> chấp nhận vốn nhỏ từ <strong>2 triệu đồng</strong>, tự động chia lô 100 CP theo 3 khẩu vị
      <em>An toàn / Cân bằng / Tăng trưởng</em>.</li>
    <li><strong>Màn hình Theo dõi (Watchlist):</strong> Quản lý danh sách cổ phiếu quan tâm, cập nhật biến động 5 phiên và phát cảnh báo hành
      động (<em>Vào vùng mua tham chiếu</em>, <em>Biến động cao cần thận trọng</em>).</li>
    <li><strong>Màn hình Tín hiệu Kỹ thuật (5-EMA + MACD):</strong> Cung cấp 2 nguồn dữ liệu ngành Ngân hàng (API HOSE trực tuyến &amp; Nạp file
      <code>.csv</code>/<code>.json</code> kèm nút tải file mẫu 1 chạm), tùy chỉnh Tổng vốn, % Rủi ro, Tỷ lệ R:R (&ge; 1:2), phương pháp SL. Biểu đồ
      Giá + 5 đường EMA đồng bộ với biểu đồ MACD hỗ trợ <strong>kéo chuột trực tiếp để phóng to</strong>, thanh trượt toàn lịch sử, nút <strong>Soi lệnh</strong>
      (&plusmn;35 phiên quanh tín hiệu) và nút <strong>Xuất bảng CSV</strong>.</li>
    <li><strong>Màn hình Kiểm chứng (Backtest) &amp; Mô hình AI:</strong> Cho phép người dùng tự kiểm thử lại hiệu quả chiến lược theo mốc thời
      gian và số vốn mong muốn (từ 2 triệu đồng), đồng thời xem giải thích bình dân về 5 mô hình AI, độ chính xác (%) và lý do lựa chọn Ridge L2
      mà không gây quá tải thuật ngữ học thuật.</li>
  </ol>

  <h3>4.6.1. Kịch bản sử dụng thực tế minh họa cho 2 nhóm người dùng mục tiêu</h3>
  <p>
    Để minh họa rõ cách hệ thống tạo ra giá trị thực tế hàng ngày cho người dùng cuối, nhóm xây dựng hai kịch bản thao tác điển hình tương ứng
    với hai chân dung người dùng đã xác định ở Chương 1:
  </p>
  <div class="info-box">
    <p class="no-indent"><strong>Kịch bản 1 — Nhà đầu tư F0 có số vốn nhỏ 5.000.000đ muốn tích lũy cổ phiếu ngân hàng an toàn:</strong></p>
    <ol>
      <li>Người dùng mở <strong>Tổng quan</strong>, nhìn <em>Bản đồ Cơ hội</em> thấy nhóm ngân hàng góc trên bên trái (rẻ + biến động thấp) như ACB, MBB, CTG.</li>
      <li>Mở mục <strong>Danh mục → Gợi ý Phân bổ Tự động</strong>, nhập số vốn <code>5.000.000đ</code> và chọn khẩu vị <strong>An toàn</strong>.</li>
      <li>Hệ thống tự động chọn cổ phiếu có thị giá phù hợp mua được lô chẵn 100 CP (không bị chia nhỏ thành 0 CP), tính rõ số cổ phiếu, tiền dư, điểm cắt lỗ ATR(14) và số tiền rủi ro tối đa chỉ vài trăm nghìn đồng.</li>
      <li>Người dùng bấm lưu vào <strong>Danh mục của tôi</strong> để theo dõi lãi/lỗ và khoảng cách tới ngưỡng cắt lỗ ở những lần truy cập sau.</li>
    </ol>
  </div>
  <div class="info-box">
    <p class="no-indent"><strong>Kịch bản 2 — Nhà đầu tư chủ động vốn 100.000.000đ kết hợp Định giá AI và Tín hiệu Kỹ thuật 5-EMA + MACD:</strong></p>
    <ol>
      <li>Mở mục <strong>Khám phá</strong>, lọc các mã có <em>Định giá rẻ</em> và <em>Rủi ro Thấp/Trung bình</em>, chọn 3 mã (CTG, BID, MBB) bấm <strong>So sánh</strong> để đối chiếu P/B, ROE, NIM và biên an toàn.</li>
      <li>Chuyển sang tab <strong>Tín hiệu Kỹ thuật</strong>, chọn mã <strong>CTG</strong> (API HOSE trực tuyến), nhập vốn <code>100.000.000đ</code>, rủi ro <code>1.5%/lệnh</code>, <code>R:R = 1:2</code>, cắt lỗ theo <code>EMA 50</code>.</li>
      <li>Kiểm tra khung <em>Checklist 3 điều kiện</em> ở nến gần nhất; bấm vào tín hiệu lịch sử trên bảng và nhấn nút <strong>Soi lệnh</strong> (hoặc kéo chuột trực tiếp trên biểu đồ) để phóng to kiểm tra điểm cắt 3 đường EMA và nhịp MACD đảo chiều.</li>
      <li>Xuất bảng kế hoạch giao dịch ra file <code>.csv</code> để lưu làm nhật ký giao dịch kỷ luật.</li>
    </ol>
  </div>
  <div class="info-box">
    <p class="no-indent"><strong>Kịch bản 3 — Nhà đầu tư đang nắm giữ danh mục 3 mã ngân hàng nhưng không rõ mã nào đang gặp rủi ro:</strong></p>
    <ol>
      <li>Mở mục <strong>Danh mục → Danh mục của tôi</strong>, nhập số lượng cổ phiếu và giá vốn trung bình của từng mã đang giữ (hoặc bấm <em>Dùng thử danh mục mẫu 3 mã</em>).</li>
      <li>Hệ thống tự động tính lãi/lỗ tạm tính, tỷ trọng phân bổ theo biểu đồ tròn, và đo <strong>Khoảng cách tới mức Cắt lỗ ATR(14)</strong> của từng mã.</li>
      <li>Nếu một mã vượt quá 40% tổng tài sản, cảnh báo <em>Rủi ro Tập trung</em> lập tức hiển thị để nhắc nhà đầu tư cơ cấu lại danh mục an toàn hơn.</li>
    </ol>
  </div>
  {render_ch04_case_studies()}
</section>
"""
