"""6 Representative Bank Case Studies (covering all 3 K-Means clusters) for Chapter 4 (Section 4.7)."""

from __future__ import annotations

from pathlib import Path
import pandas as pd

from src.risk_management import compute_stop_loss_plan
from src.ta_signals import add_technical_indicators, load_from_csv, scan_signals
from src.valuation import ValuationEngine, build_plain_reasons, classify_signal

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent.parent

CASE_BANKS = [
    ("VCB", "Nhóm Phòng thủ & Ổn định — Ngân hàng đầu ngành vốn hóa lớn nhất sàn HOSE"),
    ("BID", "Nhóm Quốc doanh Trụ cột — Quy mô tổng tài sản dẫn đầu hệ thống ngân hàng"),
    ("CTG", "Nhóm Tăng trưởng & Định giá Hấp dẫn — Ngân hàng quốc doanh bứt phá lợi nhuận"),
    ("TCB", "Nhóm TMCP Lớn — Dẫn đầu tỷ lệ tiền gửi không kỳ hạn (CASA) và biên lãi NIM"),
    ("MBB", "Nhóm Tăng trưởng Cân bằng — Hiệu quả sinh lời ROE dẫn đầu khối TMCP"),
    ("ACB", "Nhóm Phòng thủ & Ổn định — Chất lượng tài sản lành mạnh, biến động giá thấp"),
    ("HDB", "Nhóm Tăng trưởng Cao — Tỷ suất ROE duy trì ổn định trên 20% nhiều năm"),
    ("TPB", "Nhóm Ngân hàng Số Năng động — Định giá chiết khấu hấp dẫn kèm nền tảng bán lẻ"),
    ("VPB", "Nhóm TMCP Quy mô Lớn — Tăng trưởng tín dụng mạnh kèm biến động trung bình"),
    ("SHB", "Nhóm Biến động cao — Định giá rẻ nhưng độ rung lắc lớn cần kỷ luật cắt lỗ"),
    ("LPB", "Nhóm Biến động cao — Minh họa cách hệ thống đánh giá cổ phiếu biến động mạnh"),
    ("STB", "Tình huống Cảnh báo Định giá Cao — Minh họa cơ chế bảo vệ người dùng khỏi mua đuổi"),
]


def render_ch04_case_studies() -> str:
    clean_csv = PROJECT_ROOT / "data" / "processed" / "hose_banks_clean.csv"
    raw_csv = PROJECT_ROOT / "data" / "raw" / "hose_banks_ohlcv_raw.csv"
    df_clean = pd.read_csv(clean_csv, parse_dates=["date"])
    df_scored = ValuationEngine().score_dataframe(df_clean)
    raw_df = pd.read_csv(raw_csv)

    latest_all = (
        df_scored.sort_values(["symbol", "date"])
        .groupby("symbol", as_index=False)
        .tail(1)
    )
    medians = {
        "roe_pct": float(latest_all["roe_pct"].median()),
        "profit_growth_pct": float(latest_all["profit_growth_pct"].median()),
        "nim_pct": float(latest_all["nim_pct"].median()),
        "pb_ratio": float((latest_all["close"] / latest_all["bvps"].clip(lower=1)).median()),
    }

    sections = [
        """
  <h2 id="sec-4-7" data-toc="2" data-title="4.7. Nghiên cứu tình huống thực chiến trên 12 ngân hàng tiêu biểu (Case Studies)">
    4.7. Nghiên cứu tình huống thực chiến trên 12 ngân hàng tiêu biểu (Case Studies)
  </h2>
  <p>
    Nhằm minh họa sinh động cách hệ thống HappiiValue v2 hỗ trợ nhà đầu tư ra quyết định trong các hoàn cảnh thị trường hoàn toàn khác nhau,
    nhóm lựa chọn phân tích sâu <strong>12 ngân hàng tiêu biểu</strong> đại diện đầy đủ cả 3 nhóm khẩu vị rủi ro K-Means (Quốc doanh trụ cột,
    TMCP tăng trưởng cân bằng và TMCP biến động cao) cùng cả 3 trạng thái tín hiệu (<em>Định giá hấp dẫn</em>, <em>Giá hợp lý</em> và
    <em>Định giá cao / Thận trọng</em>).
  </p>
"""
    ]

    for i, (sym, subtitle) in enumerate(CASE_BANKS, 1):
        sub = latest_all[latest_all["symbol"] == sym]
        if sub.empty:
            continue
        row = sub.iloc[0]
        close = float(row["close"])
        fv = float(row["fair_value"])
        fv_low = float(row["fair_value_low"])
        fv_high = float(row["fair_value_high"])
        upside = float(row["upside_pct"])
        eps = float(row["eps"])
        bvps = float(row["bvps"])
        roe = float(row["roe_pct"])
        nim = float(row["nim_pct"])
        cir = abs(float(row["cir_pct"]))
        growth = float(row["profit_growth_pct"])
        pb = close / max(bvps, 1.0)
        atr14 = float(row.get("atr_14", close * 0.02))
        sig_label = classify_signal(upside)["label"]
        reasons = build_plain_reasons(row, medians)
        plan = compute_stop_loss_plan(
            entry_price=close, fair_value=fv, atr_14=atr14, mode="atr", capital_vnd=50_000_000.0
        )

        # TA summary
        sub_raw = raw_df[raw_df["symbol"].astype(str).str.upper() == sym]
        ta_text = "Không có dữ liệu"
        if not sub_raw.empty:
            df_ta, _ = load_from_csv(sub_raw.to_csv(index=False), symbol=sym, is_raw_text=True)
            df_ind = add_technical_indicators(df_ta)
            _, sigs, _ = scan_signals(df_ind)
            b_cnt = sum(1 for s in sigs if s["signal"] == "BUY")
            s_cnt = sum(1 for s in sigs if s["signal"] == "SELL")
            last_t = f"{sigs[-1]['signal']} ngày {sigs[-1]['timestamp']}" if sigs else "chưa phát sinh"
            ta_text = f"{len(sigs)} tín hiệu lịch sử ({b_cnt} MUA, {s_cnt} BÁN; gần nhất: {last_t})"

        chart_path = PROJECT_ROOT / "reports" / "final_100p_report" / "bank_charts" / f"bank_{sym}.png"
        reasons_li = "".join(f"<li>{r}</li>" for r in reasons)

        advice = (
            "Đây là ứng viên phù hợp để giải ngân từng phần trong vùng mua tham chiếu, tuân thủ nghiêm ngặt mức cắt lỗ ATR(14) để bảo vệ vốn."
            if upside >= 15.0
            else (
                "Cổ phiếu đang giao dịch cao hơn giá trị hợp lý đáng kể; hệ thống cảnh báo không mua đuổi (tỷ lệ R:R bị kẹp về 0.0:1) và ưu tiên chốt lời nếu đang nắm giữ."
                if upside <= -10.0
                else "Thị giá hiện tại đang sát vùng giá trị hợp lý; nhà đầu tư nên đưa vào danh sách Theo dõi (Watchlist) và chờ nhịp điều chỉnh hoặc tín hiệu xác nhận từ bộ lọc 5-EMA + MACD."
            )
        )

        sections.append(f"""
  <div class="page-break"></div>
  <h3>4.7.{i}. Tình huống {i}: {sym} — {subtitle}</h3>
  <p>
    Tại ngày chốt dữ liệu <strong>{row['date'].strftime('%d/%m/%Y')}</strong> (sử dụng BCTC <strong>Q{int(row['quarter'])}/{int(row['year'])}</strong>
    đã qua độ trễ 45 ngày), cổ phiếu <strong>{sym}</strong> giao dịch tại thị giá <strong>{close:,.0f}đ</strong> trong khi mô hình Ridge Regression (L2)
    ước lượng Giá trị hợp lý đạt <strong>{fv:,.0f}đ</strong> (biên độ tin cậy từ {fv_low:,.0f}đ đến {fv_high:,.0f}đ), tương ứng biên an toàn
    <strong>{upside:+.1f}%</strong> và nhận định <strong>{sig_label}</strong>.
  </p>

  <table class="std-table compact">
    <thead>
      <tr>
        <th style="width: 14%;">Thị giá</th>
        <th style="width: 15%;">Fair Value</th>
        <th style="width: 12%;">Upside</th>
        <th style="width: 11%;">P/B</th>
        <th style="width: 11%;">ROE</th>
        <th style="width: 11%;">NIM / CIR</th>
        <th style="width: 12%;">SL ATR(14)</th>
        <th style="width: 14%;">R:R (50tr)</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td class="num"><strong>{close:,.0f}đ</strong></td>
        <td class="num"><strong>{fv:,.0f}đ</strong></td>
        <td class="num"><strong>{upside:+.1f}%</strong></td>
        <td class="num">{pb:.2f}x</td>
        <td class="num">{roe:.1f}%</td>
        <td class="center">{nim:.2f}% / {cir:.0f}%</td>
        <td class="num">{plan.get('stop_loss_price', 0):,.0f}đ</td>
        <td class="center">{plan.get('rr_ratio', 0):.2f}:1 ({plan.get('shares', 0):,.0f} CP)</td>
      </tr>
    </tbody>
  </table>

  <p class="no-indent"><strong>Diễn giải tự động từ hệ thống và thống kê kỹ thuật:</strong></p>
  <ul>
    {reasons_li}
    <li><strong>Thống kê tín hiệu kỹ thuật 5-EMA + MACD (2021–2026):</strong> {ta_text}.</li>
    <li><strong>Khuyến nghị hành động thực tế cho người dùng:</strong> {advice}</li>
  </ul>

  <div class="figure-block" id="fig-4-cs-{i}" data-lof="Hình 4.{13 + i}: Phân tích tình huống {sym} — Thị giá vs. Fair Value và hệ thống 5 đường EMA + tín hiệu kỹ thuật">
    <img src="file://{chart_path}" alt="Biểu đồ tình huống {sym}" style="max-height: 10.5cm;" />
    <div class="figure-caption">Hình 4.{13 + i}: Phân tích tình huống {sym} — Thị giá vs. Fair Value và hệ thống 5 đường EMA + tín hiệu kỹ thuật.</div>
  </div>
""")

    sections.append("""
  <div class="page-break"></div>
  <h2 id="sec-4-8" data-toc="2" data-title="4.8. Tổng hợp đánh giá khả năng thích ứng của hệ thống qua 3 pha thị trường">
    4.8. Tổng hợp đánh giá khả năng thích ứng của hệ thống qua 3 pha thị trường
  </h2>
  <p>
    Từ kết quả Backtest Walk-Forward và phân tích 12 tình huống ngân hàng tiêu biểu, Bảng 4.6 tổng kết mức độ phát huy hiệu quả của từng
    công cụ trong hệ thống HappiiValue v2 ứng với ba trạng thái vận động điển hình của thị trường chứng khoán Việt Nam, giúp người dùng biết
    cách phối hợp công cụ linh hoạt nhất.
  </p>
  <div class="table-caption" id="tbl-4-6" data-lot="Bảng 4.6: Hướng dẫn phối hợp công cụ HappiiValue v2 theo từng pha vận động của thị trường">
    Bảng 4.6: Hướng dẫn phối hợp công cụ HappiiValue v2 theo từng pha vận động của thị trường
  </div>
  <table class="std-table compact">
    <thead>
      <tr>
        <th style="width: 20%;">Pha thị trường</th>
        <th style="width: 26%;">Định giá AI (Ridge L2)</th>
        <th style="width: 27%;">Bộ lọc Kỹ thuật (5-EMA + MACD)</th>
        <th style="width: 27%;">Kỷ luật Quản trị Vốn</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Thị trường Tăng (Uptrend)</strong></td>
        <td><strong>Rất hiệu quả:</strong> Chọn chính xác ngân hàng có tăng trưởng EPS/BVPS tốt đang bị định giá thấp.</td>
        <td><strong>Rất hiệu quả:</strong> Bắt chuẩn các nhịp bứt phá cắt lên EMA 10/20/50 cùng MACD đảo chiều dương.</td>
        <td>Nâng tỷ lệ R:R lên 1:2.5 hoặc 1:3; giữ vị thế tới vùng Giá trị hợp lý để tối ưu lợi nhuận.</td>
      </tr>
      <tr>
        <td><strong>Thị trường Đi ngang (Sideways)</strong></td>
        <td><strong>Hiệu quả phân hóa:</strong> Lọc các ngân hàng có ROE cao và NIM cải thiện trong nhóm ổn định (ACB, VCB).</td>
        <td><strong>Bảo vệ tốt:</strong> Bộ 3 điều kiện chặt tự động lọc bỏ phần lớn tín hiệu nhiễu, giữ tiền mặt an toàn.</td>
        <td>Giải ngân từng phần trong vùng mua tham chiếu; đa dạng hóa tối thiểu 3 mã giảm rủi ro tập trung.</td>
      </tr>
      <tr>
        <td><strong>Thị trường Giảm (Downtrend)</strong></td>
        <td><strong>Cần kết hợp thận trọng:</strong> Cổ phiếu rẻ có thể chiết khấu sâu hơn nữa khi tâm lý chung tiêu cực.</td>
        <td><strong>Cảnh báo sớm:</strong> Phát tín hiệu BÁN (SELL) khi giá rơi thủng cả 5 EMA và MACD đảo chiều âm.</td>
        <td><strong>Quan trọng nhất:</strong> Tuân thủ tuyệt đối cắt lỗ ATR(14) và giới hạn rủi ro cứng 1%–1.5% vốn/lệnh.</td>
      </tr>
    </tbody>
  </table>
""")

    return "\n".join(sections)
