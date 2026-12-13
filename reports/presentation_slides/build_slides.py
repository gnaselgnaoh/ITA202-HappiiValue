"""
Generate the 10-slide 16:9 Storytelling Presentation Deck PDF for HappiiValue v2.
Zero dry result metrics (reserved for the Live Demo) — pure problem framing,
approach, data/ML/TA methodology, UX flow, transparency, and live demo handoff.
"""

from __future__ import annotations

import json
from pathlib import Path
import weasyprint

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
SLIDES_DIR = Path(__file__).resolve().parent
ASSETS_DIR = SLIDES_DIR / "assets"
CONFIG_PATH = PROJECT_ROOT / "reports" / "final_100p_report" / "report_config.json"
OUT_PDF = SLIDES_DIR / "Slide_Thuyet_Trinh_HappiiValue.pdf"

CSS = """
@page {
    size: 297mm 167mm;
    margin: 0;
}
* { box-sizing: border-box; }
body {
    margin: 0;
    padding: 0;
    font-family: "Noto Sans", "DejaVu Sans", "Liberation Sans", sans-serif;
    color: #0f172a;
    background: #ffffff;
}
.slide {
    width: 297mm;
    height: 167mm;
    padding: 13mm 16mm 12mm 16mm;
    page-break-after: always;
    position: relative;
    display: flex;
    flex-direction: column;
    background: #ffffff;
    overflow: hidden;
}
.slide:last-child { page-break-after: auto; }

.slide.dark {
    background-color: #0f172a;
    background-image: linear-gradient(90deg, rgba(15,23,42,0.92) 0%, rgba(15,23,42,0.78) 58%, rgba(15,23,42,0.45) 100%), url("file://__COVER_ART__");
    background-size: cover;
    background-position: center;
    color: #ffffff;
    justify-content: space-between;
}
.art-panel {
    background: #ffffff;
    border: 1pt solid #e2e8f0;
    border-radius: 7pt;
    padding: 3mm;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
}
.art-panel img {
    max-width: 100%;
    max-height: 82mm;
    border-radius: 4pt;
    display: block;
}
.art-cap {
    font-size: 9pt;
    font-weight: 700;
    color: #64748b;
    margin-top: 2mm;
    text-align: center;
}

.slide-header {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    border-bottom: 1.5pt solid #e2e8f0;
    padding-bottom: 4mm;
    margin-bottom: 6mm;
}
.slide-kicker {
    font-size: 9.5pt;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.9pt;
    color: #059669;
}
.slide-title {
    font-size: 18.5pt;
    font-weight: 800;
    color: #0f172a;
    margin: 1mm 0 0 0;
    line-height: 1.22;
}
.slide-num {
    font-size: 10pt;
    font-weight: 700;
    color: #64748b;
    white-space: nowrap;
    flex-shrink: 0;
    margin-left: 5mm;
}
.slide-footer {
    position: absolute;
    bottom: 5mm;
    left: 16mm;
    right: 16mm;
    display: flex;
    justify-content: space-between;
    font-size: 8.5pt;
    color: #94a3b8;
    border-top: 0.6pt solid #e2e8f0;
    padding-top: 2mm;
}
.content {
    flex: 1;
    display: flex;
    flex-direction: column;
    justify-content: center;
}
.grid-2 { display: flex; gap: 7mm; align-items: stretch; }
.grid-2 > div { flex: 1; }
.grid-3 { display: flex; gap: 6mm; align-items: stretch; }
.grid-3 > div { flex: 1; }
.grid-4 { display: flex; gap: 4.5mm; align-items: stretch; }
.grid-4 > div { flex: 1; }

.card {
    background: #f8fafc;
    border: 1pt solid #e2e8f0;
    border-radius: 7pt;
    padding: 5.5mm 6mm;
}
.card.accent {
    background: #ecfdf5;
    border-color: #a7f3d0;
}
.card.warn {
    background: #fffbeb;
    border-color: #fde68a;
}
.card.dark-box {
    background: #0f172a;
    color: #ffffff;
    border-color: #0f172a;
}
.card.dark-card {
    background: rgba(255, 255, 255, 0.08);
    border: 1pt solid rgba(255, 255, 255, 0.18);
    border-radius: 7pt;
    padding: 5mm 6mm;
}
.card-title {
    font-size: 12.5pt;
    font-weight: 800;
    color: #0f172a;
    margin: 0 0 3mm 0;
    line-height: 1.3;
}
.card.accent .card-title { color: #065f46; }
.card.warn .card-title { color: #92400e; }
.card.dark-box .card-title { color: #6ee7b7; }

.big-num {
    font-size: 24pt;
    font-weight: 800;
    color: #059669;
    line-height: 1;
    margin-bottom: 2.5mm;
}
.pill {
    display: inline-block;
    padding: 1.2mm 3.5mm;
    border-radius: 99pt;
    font-size: 8.8pt;
    font-weight: 700;
    background: #d1fae5;
    color: #065f46;
    margin-bottom: 2.5mm;
}
.pill.sky { background: #e0f2fe; color: #075985; }
.pill.amber { background: #fef3c7; color: #92400e; }

ul.clean {
    margin: 0;
    padding-left: 5mm;
    font-size: 11pt;
    line-height: 1.55;
    color: #334155;
}
ul.clean li { margin-bottom: 2.5mm; }
ul.clean li:last-child { margin-bottom: 0; }
ul.clean li strong { color: #0f172a; }

.desc {
    margin: 0;
    font-size: 10.8pt;
    line-height: 1.55;
    color: #334155;
}

.flow-row {
    display: flex;
    gap: 3mm;
    align-items: center;
}
.flow-box {
    flex: 1;
    background: #f8fafc;
    border: 1pt solid #cbd5e1;
    border-top: 3pt solid #059669;
    border-radius: 6pt;
    padding: 3.8mm 3mm;
    text-align: center;
}
.flow-box.slate-top {
    border-top-color: #0f172a;
    background: #ffffff;
}
.flow-arrow {
    font-size: 14pt;
    font-weight: 800;
    color: #059669;
}
.flow-k {
    font-size: 8.5pt;
    font-weight: 800;
    color: #059669;
    text-transform: uppercase;
}
.flow-t {
    font-size: 10.8pt;
    font-weight: 800;
    color: #0f172a;
    margin: 1.2mm 0;
}
.flow-d {
    font-size: 9pt;
    color: #475569;
    line-height: 1.35;
}

.banner {
    background: #0f172a;
    color: #e2e8f0;
    border-radius: 7pt;
    padding: 4mm 6mm;
    font-size: 10.8pt;
    line-height: 1.5;
    margin-top: 5.5mm;
}
.banner strong { color: #6ee7b7; }
"""


def _footer(num: int, total: int = 10) -> str:
    return (
        f'<div class="slide-footer">'
        f'<span>HappiiValue v2 · Học máy cơ bản (ITA202) · Nhóm Happii — Lớp AI21301</span>'
        f'<span>Slide {num} / {total}</span>'
        f'</div>'
    )


def build_slides() -> Path:
    cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    members_inline = " &nbsp;·&nbsp; ".join(
        f"{m['name']} ({m['student_id']})" for m in cfg.get("members", [])
    )

    css_resolved = CSS.replace("__COVER_ART__", str(ASSETS_DIR / "art_cover.jpg"))
    html = f"""<!DOCTYPE html>
<html lang="vi">
<head><meta charset="utf-8" /><style>{css_resolved}</style></head>
<body>

<!-- SLIDE 1: TRANG BÌA -->
<section class="slide dark">
  <div style="display:flex; justify-content:space-between; align-items:flex-start;">
    <div>
      <div style="font-size:11pt; font-weight:700; color:#34d399; letter-spacing:0.6pt;">{cfg['school']}</div>
      <div style="font-size:9.5pt; color:#cbd5e1; margin-top:1mm;">{cfg['department']} &nbsp;|&nbsp; {cfg['major']}</div>
    </div>
    <div style="padding:1.8mm 4.5mm; border-radius:99pt; background:rgba(52,211,153,0.16); border:1pt solid rgba(52,211,153,0.4); font-size:9.5pt; font-weight:700; color:#6ee7b7;">
      {cfg['course']}
    </div>
  </div>

  <div style="margin: 6mm 0;">
    <div style="font-size:10.5pt; font-weight:700; color:#6ee7b7; text-transform:uppercase; letter-spacing:1.2pt; margin-bottom:3mm;">
      BÁO CÁO DỰ ÁN MÔN HỌC
    </div>
    <div style="font-size:25pt; font-weight:800; line-height:1.22; color:#ffffff; max-width:255mm;">
      {cfg['title']}
    </div>
    <div style="font-size:13pt; color:#cbd5e1; margin-top:4mm;">
      Sản phẩm phần mềm: <strong style="color:#ffffff;">Hệ thống hỗ trợ quyết định đầu tư HappiiValue v2</strong>
    </div>
  </div>

  <div class="card dark-card" style="display:flex; justify-content:space-between; align-items:center; gap:8mm;">
    <div style="font-size:10pt; line-height:1.6; color:#e2e8f0;">
      <div><strong style="color:#6ee7b7;">Giảng viên hướng dẫn:</strong> {cfg['lecturer']} &nbsp;&nbsp;|&nbsp;&nbsp; <strong style="color:#6ee7b7;">Nhóm:</strong> {cfg['group_name']}</div>
      <div style="margin-top:1mm;"><strong style="color:#6ee7b7;">Thành viên:</strong> {members_inline}</div>
    </div>
    <div style="text-align:right; font-size:9.5pt; color:#94a3b8; white-space:nowrap;">
      {cfg['location_date']}
    </div>
  </div>
</section>

<!-- SLIDE 2: ĐẶT VẤN ĐỀ -->
<section class="slide">
  <div class="slide-header">
    <div>
      <div class="slide-kicker">01 · Đặt vấn đề</div>
      <div class="slide-title">Bối cảnh &amp; 3 điểm nghẽn khi đầu tư cổ phiếu Ngân hàng</div>
    </div>
    <div class="slide-num">02 / 10</div>
  </div>
  <div class="content">
    <div class="grid-3">
      <div class="card">
        <div class="big-num">01</div>
        <div class="card-title">Không biết Rẻ hay Đắt</div>
        <p class="desc">Mua theo cảm tính, tin đồn hoặc đà tăng ngắn hạn — thiếu một mức <strong>Giá trị hợp lý</strong> làm điểm neo đối chiếu.</p>
      </div>
      <div class="card">
        <div class="big-num">02</div>
        <div class="card-title">Đúng mã nhưng Sai thời điểm</div>
        <p class="desc">Giải ngân khi xu hướng giá vẫn đang giảm — dễ rơi vào trạng thái <strong>kẹp vốn kéo dài</strong> dù doanh nghiệp làm ăn tốt.</p>
      </div>
      <div class="card">
        <div class="big-num">03</div>
        <div class="card-title">Thiếu kỷ luật Cắt lỗ &amp; Vốn</div>
        <p class="desc">Không xác định trước điểm dừng lỗ và khối lượng cổ phiếu phù hợp với số vốn thực có trước khi bấm nút mua.</p>
      </div>
    </div>
    <div class="banner">
      <strong>Vì sao tập trung chuyên sâu ngành Ngân hàng?</strong> &nbsp;Nhóm trụ cột thị trường · Thanh khoản cao · Báo cáo tài chính minh bạch và đồng nhất theo chuẩn chung — lý tưởng để xây dựng hệ thống định giá theo ngành.
    </div>
  </div>
  {_footer(2)}
</section>

<!-- SLIDE 3: TIẾP CẬN NGƯỜI DÙNG -->
<section class="slide">
  <div class="slide-header">
    <div>
      <div class="slide-kicker">02 · Tiếp cận người dùng</div>
      <div class="slide-title">Đặt người dùng làm trung tâm — Tách biệt Nghiên cứu và Sản phẩm</div>
    </div>
    <div class="slide-num">03 / 10</div>
  </div>
  <div class="content">
    <div class="grid-2">
      <div class="card">
        <div class="pill">NHÓM NGƯỜI DÙNG 1</div>
        <div class="card-title">Nhà đầu tư mới (F0 / Vốn nhỏ)</div>
        <ul class="clean">
          <li>Ít thời gian theo dõi bảng điện, ngại thuật ngữ chuyên sâu.</li>
          <li>Cần biết nhanh <strong>ngân hàng nào đang rẻ &amp; khỏe</strong>.</li>
          <li>Cần gợi ý rõ số lượng mua vừa túi tiền và điểm cắt lỗ an toàn.</li>
        </ul>
      </div>
      <div class="card">
        <div class="pill sky">NHÓM NGƯỜI DÙNG 2</div>
        <div class="card-title">Nhà đầu tư chủ động</div>
        <ul class="clean">
          <li>Cần sàng lọc nhanh và đặt nhiều ngân hàng cạnh nhau để so sánh.</li>
          <li>Cần bộ lọc kỹ thuật giúp <strong>canh điểm vào / thoát lệnh</strong> rõ ràng.</li>
          <li>Muốn tự kiểm chứng lại chiến lược trên dữ liệu lịch sử trước khi tin dùng.</li>
        </ul>
      </div>
    </div>
    <div class="banner">
      <strong>Nguyên tắc thiết kế của HappiiValue v2:</strong> &nbsp;Tuyệt đối không nhồi nhét bảng thông số ML kỹ thuật (Heatmap, Boxplot, siêu tham số...) lên giao diện chính — mọi thuật toán được chuyển hóa thành lời giải thích dễ hiểu và con số hành động.
    </div>
  </div>
  {_footer(3)}
</section>

<!-- SLIDE 4: HƯỚNG GIẢI 3 TRỤ CỘT -->
<section class="slide">
  <div class="slide-header">
    <div>
      <div class="slide-kicker">03 · Hướng giải tổng thể</div>
      <div class="slide-title">Giải quyết trọn vẹn 3 câu hỏi đầu tư trong một hệ thống duy nhất</div>
    </div>
    <div class="slide-num">04 / 10</div>
  </div>
  <div class="content">
    <div class="grid-3">
      <div class="card accent">
        <div class="pill">TRỤ CỘT 1 · ĐỊNH GIÁ AI</div>
        <div class="card-title">"Nên mua ngân hàng nào đang rẻ?"</div>
        <p class="desc">Dùng mô hình Học máy học từ dữ liệu báo cáo tài chính nhiều năm để ước lượng <strong>Giá trị hợp lý</strong> và biên an toàn của từng ngân hàng.</p>
      </div>
      <div class="card">
        <div class="pill sky">TRỤ CỘT 2 · PHÂN TÍCH KỸ THUẬT</div>
        <div class="card-title">"Khi nào là điểm vào / thoát lệnh?"</div>
        <p class="desc">Dùng hệ thống <strong>5 đường EMA</strong> kết hợp động lượng <strong>MACD</strong> để xác nhận dòng tiền đồng thuận trước khi giải ngân.</p>
      </div>
      <div class="card warn">
        <div class="pill amber">TRỤ CỘT 3 · QUẢN TRỊ VỐN</div>
        <div class="card-title">"Đi bao nhiêu tiền &amp; cắt lỗ ở đâu?"</div>
        <p class="desc">Tự động đề xuất <strong>Stop Loss thích ứng</strong>, <strong>Take Profit</strong>, khối lượng chuẩn lô sàn HOSE và cho phép kiểm chứng ngược <strong>Backtest</strong>.</p>
      </div>
    </div>
    <div class="banner">
      <strong>Giá trị cốt lõi:</strong> &nbsp;Kết hợp <em>Phân tích Cơ bản + Phân tích Kỹ thuật + Kỷ luật Quản trị Vốn</em> nhằm loại bỏ tối đa quyết định mua bán theo cảm tính.
    </div>
  </div>
  {_footer(4)}
</section>

<!-- SLIDE 5: THU THẬP & XỬ LÝ DỮ LIỆU -->
<section class="slide">
  <div class="slide-header">
    <div>
      <div class="slide-kicker">04 · Dữ liệu &amp; Tiền xử lý</div>
      <div class="slide-title">Làm sạch dữ liệu đúng thực tế — Tuyệt đối không "nhìn trước tương lai"</div>
    </div>
    <div class="slide-num">05 / 10</div>
  </div>
  <div class="content">
    <div class="grid-4">
      <div class="card">
        <div class="big-num">01</div>
        <div class="card-title">Nguồn mở &amp; Minh bạch</div>
        <p class="desc" style="font-size:10pt;">Trích xuất trực tiếp từ các cổng API công khai miễn phí (giá giao dịch ngày + BCTC quý chuẩn ngân hàng).</p>
      </div>
      <div class="card accent">
        <div class="big-num">02</div>
        <div class="card-title">Độ trễ công bố BCTC</div>
        <p class="desc" style="font-size:10pt;">Cộng độ trễ công bố thực tế sau khi kết thúc quý rồi ghép lùi — đảm bảo mô hình không ăn gian số liệu chưa ra mắt.</p>
      </div>
      <div class="card">
        <div class="big-num">03</div>
        <div class="card-title">Đồng nhất &amp; Khử nhiễu</div>
        <p class="desc" style="font-size:10pt;">Quy đổi chỉ số tài chính khớp với giá điều chỉnh cổ tức chia tách; xử lý khuyết thiếu và ngoại lai an toàn.</p>
      </div>
      <div class="card accent">
        <div class="big-num">04</div>
        <div class="card-title">Chia theo thời gian</div>
        <p class="desc" style="font-size:10pt;">Phân chia nghiêm ngặt theo trình tự thời gian: Quá khứ để học &rarr; Tương lai để kiểm tra &rarr; Phiên gần nhất để thử nghiệm.</p>
      </div>
    </div>
    <div class="banner">
      <strong>Nguyên tắc chống rò rỉ (Data Leakage):</strong> &nbsp;Mọi bước điền khuyết và chuẩn hóa đều được đóng gói trong <code>Pipeline</code> — tuyệt đối không trộn lẫn thông tin tương lai vào quá trình huấn luyện.
    </div>
  </div>
  {_footer(5)}
</section>

<!-- SLIDE 6: CÁCH TRIỂN KHAI HỌC MÁY -->
<section class="slide">
  <div class="slide-header">
    <div>
      <div class="slide-kicker">05 · Phương pháp Học máy (ITA202)</div>
      <div class="slide-title">Áp dụng Học máy đúng bản chất — Không chạy theo mô hình phức tạp</div>
    </div>
    <div class="slide-num">06 / 10</div>
  </div>
  <div class="content">
    <div class="grid-2">
      <div class="card">
        <div class="card-title">Tách riêng 2 mục tiêu bài toán</div>
        <ul class="clean">
          <li><strong>Nhánh Định giá Cơ bản:</strong> Chỉ dùng chỉ số tài chính (<code>EPS, BVPS, ROE, Vốn hóa, Tăng trưởng LN...</code>), cố tình không đưa giá hôm qua để ước lượng Giá trị hợp lý độc lập.</li>
          <li><strong>Nhánh Dự báo Tổng hợp:</strong> Bổ sung thêm các đặc trưng kỹ thuật ngắn hạn để theo sát biến động từng phiên.</li>
          <li><strong>Phân cụm K-Means:</strong> Gom nhóm các ngân hàng theo khẩu vị rủi ro – sinh lời phục vụ phân bổ danh mục.</li>
        </ul>
      </div>
      <div class="card accent">
        <div class="card-title">Đối chiếu đa thuật toán &amp; Lý do chọn Ridge L2</div>
        <ul class="clean">
          <li><strong>Thử nghiệm đủ chuẩn ITA202:</strong> Tuyến tính cơ sở · Tuyến tính điều chuẩn (Ridge L2) · KNN · Cây quyết định · Rừng ngẫu nhiên.</li>
          <li><strong>Vì sao chọn Ridge L2 cho định giá?</strong> Ổn định khi các chỉ số tài chính tương quan cao với nhau (đa cộng tuyến) và <strong>ngoại suy tốt</strong> khi lợi nhuận ngân hàng tăng vượt đỉnh cũ.</li>
          <li><strong>Biên độ bất định:</strong> Kết hợp Rừng ngẫu nhiên tạo dải giá ước lượng thay vì chỉ đưa 1 điểm cứng.</li>
        </ul>
      </div>
    </div>
  </div>
  {_footer(6)}
</section>

<!-- SLIDE 7: CHIẾN LƯỢC KỸ THUẬT & QUẢN TRỊ RỦI RO -->
<section class="slide">
  <div class="slide-header">
    <div>
      <div class="slide-kicker">06 · Phân tích Kỹ thuật &amp; Quản trị Vốn</div>
      <div class="slide-title">Biến khuyến nghị chung chung thành kế hoạch giao dịch cụ thể</div>
    </div>
    <div class="slide-num">07 / 10</div>
  </div>
  <div class="content">
    <div class="grid-2">
      <div class="card">
        <div class="pill sky">BỘ LỌC 5-EMA + MACD (MODULE ĐỘC LẬP)</div>
        <div class="card-title">Chỉ phát tín hiệu khi đồng thuận cả 3 yếu tố</div>
        <ul class="clean">
          <li><strong>Vị thế xu hướng:</strong> Giá đóng cửa nằm hoàn toàn trên/dưới hệ thống 5 đường EMA (ngắn – trung – dài hạn).</li>
          <li><strong>Hành động giá:</strong> Nến bứt phá cắt đồng thời và cùng hướng dốc các đường EMA ngắn hạn.</li>
          <li><strong>Động lượng:</strong> Chỉ báo MACD đảo chiều xác nhận dòng tiền quay lại.</li>
        </ul>
      </div>
      <div class="card accent">
        <div class="pill">KỶ LUẬT QUẢN TRỊ VỐN SÁT SÀN HOSE</div>
        <div class="card-title">Tính sẵn SL, TP và Khối lượng trước khi mua</div>
        <ul class="clean">
          <li><strong>Cắt lỗ thích ứng:</strong> Tự điều chỉnh theo độ rung lắc riêng của từng mã (ATR) hoặc ngưỡng kỹ thuật (EMA 50 / Đáy gần nhất).</li>
          <li><strong>Chốt lời mục tiêu:</strong> Theo Giá trị hợp lý hoặc tỷ lệ Lời/Lỗ (R:R) tối thiểu 1:2.</li>
          <li><strong>Khối lượng theo % rủi ro:</strong> Khống chế khoản lỗ tối đa trong ngân sách cho phép &amp; làm tròn lô chẵn sàn HOSE.</li>
        </ul>
      </div>
    </div>
  </div>
  {_footer(7)}
</section>

<!-- SLIDE 8: KIẾN TRÚC & LUỒNG TRẢI NGHIỆM 5 BƯỚC -->
<section class="slide">
  <div class="slide-header">
    <div>
      <div class="slide-kicker">07 · Kiến trúc triển khai &amp; Luồng người dùng</div>
      <div class="slide-title">Từ Mô hình huấn luyện đến Ứng dụng Web mượt mà cho người dùng cuối</div>
    </div>
    <div class="slide-num">08 / 10</div>
  </div>
  <div class="content">
    <div style="font-size:10.5pt; font-weight:800; color:#475569; margin-bottom:2.5mm;">LUỒNG KỸ THUẬT (Nạp sẵn mô hình đã huấn luyện — phản hồi tức thì):</div>
    <div class="flow-row" style="margin-bottom:6mm;">
      <div class="flow-box slate-top"><div class="flow-t">API / File tĩnh</div><div class="flow-d">OHLCV &amp; BCTC Quý</div></div>
      <div class="flow-arrow">&rarr;</div>
      <div class="flow-box slate-top"><div class="flow-t">Tiền xử lý &amp; Train</div><div class="flow-d">Pipeline sạch</div></div>
      <div class="flow-arrow">&rarr;</div>
      <div class="flow-box slate-top"><div class="flow-t">Đóng gói (.pkl)</div><div class="flow-d">Lưu bằng joblib</div></div>
      <div class="flow-arrow">&rarr;</div>
      <div class="flow-box slate-top"><div class="flow-t">Backend FastAPI</div><div class="flow-d">RESTful API</div></div>
      <div class="flow-arrow">&rarr;</div>
      <div class="flow-box slate-top"><div class="flow-t">Web React SPA</div><div class="flow-d">Giao diện quyết định</div></div>
    </div>

    <div style="font-size:10.5pt; font-weight:800; color:#065f46; margin-bottom:2.5mm;">LUỒNG TRẢI NGHIỆM NGƯỜI DÙNG (5 bước tự nhiên trên HappiiValue v2):</div>
    <div class="flow-row">
      <div class="flow-box"><div class="flow-k">Bước 1</div><div class="flow-t">Sàng lọc</div><div class="flow-d">Tổng quan &amp; Bản đồ Cơ hội</div></div>
      <div class="flow-arrow">&rarr;</div>
      <div class="flow-box"><div class="flow-k">Bước 2</div><div class="flow-t">Thẩm định</div><div class="flow-d">Quick Drawer &amp; Ctrl+K</div></div>
      <div class="flow-arrow">&rarr;</div>
      <div class="flow-box"><div class="flow-k">Bước 3</div><div class="flow-t">Canh điểm</div><div class="flow-d">5-EMA + Zoom / Soi lệnh</div></div>
      <div class="flow-arrow">&rarr;</div>
      <div class="flow-box"><div class="flow-k">Bước 4</div><div class="flow-t">Kế hoạch vốn</div><div class="flow-d">SL/TP &amp; Phân bổ tự động</div></div>
      <div class="flow-arrow">&rarr;</div>
      <div class="flow-box"><div class="flow-k">Bước 5</div><div class="flow-t">Giám sát</div><div class="flow-d">Danh mục &amp; Cảnh báo SL</div></div>
    </div>
  </div>
  {_footer(8)}
</section>

<!-- SLIDE 9: MINH BẠCH, GIỚI HẠN & HƯỚNG MỞ RỘNG -->
<section class="slide">
  <div class="slide-header">
    <div>
      <div class="slide-kicker">08 · Minh bạch &amp; Tầm nhìn phát triển</div>
      <div class="slide-title">Trung thực với rủi ro thị trường — Rõ ràng lộ trình mở rộng</div>
    </div>
    <div class="slide-num">09 / 10</div>
  </div>
  <div class="content">
    <div class="grid-2">
      <div class="card warn">
        <div class="card-title">Nguyên tắc minh bạch &amp; Giới hạn thực tế</div>
        <ul class="clean">
          <li><strong>Minh bạch tối đa:</strong> Luôn công khai nguồn dữ liệu, ngày cập nhật mới nhất và biên độ bất định của ước lượng.</li>
          <li><strong>Vai trò trợ lý:</strong> Không kết nối đặt lệnh giao dịch trực tiếp; hỗ trợ quyết định khách quan.</li>
          <li><strong>Yếu tố ngoài mô hình:</strong> Tin tức vĩ mô đột xuất, cổ tức, quy định không bán khống &amp; chu kỳ thanh toán trên sàn HOSE.</li>
        </ul>
      </div>
      <div class="card accent">
        <div class="card-title">Hướng phát triển sản phẩm trong tương lai</div>
        <ul class="clean">
          <li><strong>Mở rộng đa ngành:</strong> Nhân bản kiến trúc định giá chuyên ngành sang <em>Chứng khoán</em> và <em>Bất động sản</em>.</li>
          <li><strong>AI Đọc tin tức (NLP):</strong> Phân tích sắc thái tin tức tài chính tiếng Việt giúp cảnh báo sớm sự kiện bất thường.</li>
          <li><strong>Cảnh báo &amp; Thương mại hóa:</strong> Gửi thông báo chạm vùng mua / cắt lỗ qua Telegram &amp; vận hành theo mô hình <strong>Freemium</strong>.</li>
        </ul>
      </div>
    </div>
  </div>
  {_footer(9)}
</section>

<!-- SLIDE 10: CẢM ƠN & CHUYỂN SANG DEMO TRỰC TIẾP -->
<section class="slide dark">
  <div style="display:flex; justify-content:space-between; align-items:center;">
    <div style="font-size:10pt; font-weight:700; color:#34d399; letter-spacing:0.8pt;">NHÓM HAPPII · LỚP AI21301 · FPT POLYTECHNIC TÂY NGUYÊN</div>
    <div style="font-size:10pt; color:#94a3b8;">Slide 10 / 10</div>
  </div>

  <div style="text-align:center; margin: 4mm 0;">
    <div style="display:inline-block; padding:2mm 6mm; border-radius:99pt; background:rgba(52,211,153,0.18); border:1pt solid rgba(52,211,153,0.45); color:#6ee7b7; font-size:11pt; font-weight:700; margin-bottom:5mm;">
      CHUYỂN SANG PHẦN DEMO TRỰC TIẾP SẢN PHẨM
    </div>
    <div style="font-size:34pt; font-weight:800; color:#ffffff; letter-spacing:0.5pt;">
      TRÂN TRỌNG CẢM ƠN!
    </div>
    <div style="font-size:13pt; color:#cbd5e1; margin-top:3mm;">
      Cảm ơn Thầy <strong style="color:#ffffff;">Lê Hồng Sơn</strong> và Hội đồng chấm bài đã lắng nghe phần trình bày của Nhóm Happii.
    </div>
  </div>

  <div class="card dark-card">
    <div style="font-size:11pt; font-weight:700; color:#6ee7b7; margin-bottom:2.5mm;">
      Nội dung trình diễn trực tiếp trên HappiiValue v2 (Kiểm chứng toàn bộ số liệu &amp; kết quả thực tế):
    </div>
    <div style="display:flex; gap:4mm; font-size:9.8pt; color:#e2e8f0; line-height:1.45;">
      <div style="flex:1;"><strong>1. Tổng quan &amp; Ctrl+K:</strong> Bản đồ Cơ hội, Ngăn xem nhanh &amp; Chi tiết mã.</div>
      <div style="flex:1;"><strong>2. Thêm mã NH mới:</strong> Chặn mã ngoài ngành &amp; nạp trực tuyến ngân hàng mới.</div>
      <div style="flex:1;"><strong>3. Danh mục &amp; Vốn nhỏ:</strong> Quản lý Holdings &amp; Phân bổ tự động theo khẩu vị.</div>
      <div style="flex:1;"><strong>4. Tín hiệu 5-EMA + MACD:</strong> Phóng to biểu đồ, Soi lệnh &amp; Nạp file CSV.</div>
      <div style="flex:1;"><strong>5. Backtest &amp; Live HOSE:</strong> Kiểm chứng lịch sử &amp; Minh bạch nguồn dữ liệu.</div>
    </div>
  </div>
</section>

</body>
</html>
"""

    weasyprint.HTML(string=html, base_url=str(PROJECT_ROOT)).write_pdf(str(OUT_PDF))
    print("Generated clean 10-slide storytelling deck:", OUT_PDF)
    return OUT_PDF


if __name__ == "__main__":
    build_slides()
