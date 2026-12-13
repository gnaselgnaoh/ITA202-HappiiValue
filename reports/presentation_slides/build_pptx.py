"""
Generate a natively editable 10-slide 16:9 PowerPoint (.pptx) deck for HappiiValue v2.
Matches the exact storytelling deck (zero dry result metrics — reserved for Live Demo),
with real FPT Polytechnic Tay Nguyen / Nhom Happii (AI21301) info.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import List, Tuple

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
SLIDES_DIR = Path(__file__).resolve().parent
ASSETS_DIR = SLIDES_DIR / "assets"
CONFIG_PATH = PROJECT_ROOT / "reports" / "final_100p_report" / "report_config.json"
OUT_PPTX = SLIDES_DIR / "Slide_Thuyet_Trinh_HappiiValue.pptx"

# Brand Palette (Projector-friendly Slate + Emerald + White)
C_NAVY = RGBColor(15, 23, 42)        # #0f172a
C_SLATE = RGBColor(51, 65, 85)       # #334155
C_MUTED = RGBColor(100, 116, 139)    # #64748b
C_LIGHT_BG = RGBColor(248, 250, 252) # #f8fafc
C_BORDER = RGBColor(203, 213, 225)   # #cbd5e1
C_EMERALD = RGBColor(5, 150, 105)    # #059669
C_EMERALD_DARK = RGBColor(6, 95, 70) # #065f46
C_EMERALD_BG = RGBColor(236, 253, 245) # #ecfdf5
C_EMERALD_LT = RGBColor(110, 231, 183) # #6ee7b7
C_AMBER_BG = RGBColor(255, 251, 235) # #fffbeb
C_AMBER_DARK = RGBColor(146, 64, 14) # #92400e
C_AMBER_BD = RGBColor(253, 230, 138) # #fde68a
C_WHITE = RGBColor(255, 255, 255)
C_DARK_CARD = RGBColor(30, 41, 59)   # #1e293b
FONT_NAME = "Arial"


def _set_bg(slide, color: RGBColor):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def _add_rect(slide, left, top, width, height, fill_color, border_color=None, rounded=True):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(shape_type, Inches(left), Inches(top), Inches(width), Inches(height))
    if rounded:
        shp.adjustments[0] = 0.05
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill_color
    if border_color:
        shp.line.color.rgb = border_color
        shp.line.width = Pt(1.0)
    else:
        shp.line.fill.background()
    return shp


def _add_text(
    slide,
    left,
    top,
    width,
    height,
    text: str,
    size: int = 14,
    bold: bool = False,
    color: RGBColor = C_NAVY,
    align=PP_ALIGN.LEFT,
):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.name = FONT_NAME
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    return tb


def _add_bullets(
    slide,
    left,
    top,
    width,
    height,
    items: List[Tuple[str, str]],
    size: int = 13,
    text_color: RGBColor = C_SLATE,
    bold_color: RGBColor = C_NAVY,
):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    for i, (lead, body) in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(8)
        p.line_spacing = 1.25
        r_bul = p.add_run()
        r_bul.text = "• "
        r_bul.font.name = FONT_NAME
        r_bul.font.size = Pt(size)
        r_bul.font.bold = True
        r_bul.font.color.rgb = C_EMERALD

        if lead:
            r1 = p.add_run()
            r1.text = lead + " "
            r1.font.name = FONT_NAME
            r1.font.size = Pt(size)
            r1.font.bold = True
            r1.font.color.rgb = bold_color

        r2 = p.add_run()
        r2.text = body
        r2.font.name = FONT_NAME
        r2.font.size = Pt(size)
        r2.font.color.rgb = text_color
    return tb


def _add_header_footer(slide, kicker: str, title: str, num: int, total: int = 10):
    _set_bg(slide, C_WHITE)
    _add_text(slide, 0.7, 0.4, 10.5, 0.3, kicker.upper(), size=10, bold=True, color=C_EMERALD)
    _add_text(slide, 0.7, 0.7, 11.0, 0.55, title, size=22, bold=True, color=C_NAVY)
    _add_text(slide, 11.8, 0.45, 0.85, 0.35, f"{num:02d} / {total}", size=11, bold=True, color=C_MUTED, align=PP_ALIGN.RIGHT)
    # Divider line
    _add_rect(slide, 0.7, 1.32, 11.93, 0.02, C_BORDER, rounded=False)
    # Footer
    _add_rect(slide, 0.7, 6.95, 11.93, 0.015, C_BORDER, rounded=False)
    _add_text(slide, 0.7, 7.02, 9.5, 0.3, "HappiiValue v2 · Học máy cơ bản (ITA202) · Nhóm Happii — Lớp AI21301", size=9.5, color=C_MUTED)
    _add_text(slide, 11.2, 7.02, 1.43, 0.3, f"Slide {num} / {total}", size=9.5, color=C_MUTED, align=PP_ALIGN.RIGHT)


def _add_banner(slide, top: float, lead: str, body: str):
    _add_rect(slide, 0.7, top, 11.93, 0.9, C_NAVY, rounded=True)
    tb = slide.shapes.add_textbox(Inches(0.95), Inches(top + 0.14), Inches(11.4), Inches(0.65))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.line_spacing = 1.25
    r1 = p.add_run()
    r1.text = lead + "  "
    r1.font.name = FONT_NAME
    r1.font.size = Pt(12.5)
    r1.font.bold = True
    r1.font.color.rgb = C_EMERALD_LT
    r2 = p.add_run()
    r2.text = body
    r2.font.name = FONT_NAME
    r2.font.size = Pt(12.5)
    r2.font.color.rgb = C_WHITE


def build_pptx() -> Path:
    cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    members_inline = "  ·  ".join(f"{m['name']} ({m['student_id']})" for m in cfg.get("members", []))

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # --- SLIDE 1: TRANG BÌA (with full-bleed fintech cover art) ---
    s1 = prs.slides.add_slide(blank)
    _set_bg(s1, C_NAVY)
    cover_img = ASSETS_DIR / "art_cover.jpg"
    if cover_img.exists():
        s1.shapes.add_picture(str(cover_img), Inches(0), Inches(0), width=Inches(13.333), height=Inches(7.5))
    _add_rect(s1, 0, 0, 13.333, 0.12, C_EMERALD, rounded=False)
    _add_text(s1, 0.75, 0.55, 9.2, 0.35, cfg["school"], size=13, bold=True, color=C_EMERALD_LT)
    _add_text(s1, 0.75, 0.92, 9.5, 0.35, f"{cfg['department']}  |  {cfg['major']}", size=11, color=C_BORDER)
    _add_rect(s1, 10.2, 0.55, 2.4, 0.42, C_DARK_CARD, border_color=C_EMERALD)
    _add_text(s1, 10.25, 0.63, 2.3, 0.3, cfg["course"], size=11, bold=True, color=C_EMERALD_LT, align=PP_ALIGN.CENTER)

    _add_text(s1, 0.75, 1.85, 11.5, 0.35, "BÁO CÁO DỰ ÁN MÔN HỌC", size=12, bold=True, color=C_EMERALD_LT)
    _add_text(s1, 0.75, 2.25, 11.8, 1.65, cfg["title"], size=28, bold=True, color=C_WHITE)
    _add_text(s1, 0.75, 4.05, 11.5, 0.45, f"Sản phẩm phần mềm: {cfg['subtitle'].replace('Sản phẩm phần mềm: ', '')}", size=15, color=C_BORDER)

    _add_rect(s1, 0.75, 5.25, 11.83, 1.5, C_DARK_CARD, border_color=C_SLATE)
    _add_text(s1, 1.0, 5.45, 9.2, 0.35, f"Giảng viên hướng dẫn: {cfg['lecturer']}    |    Nhóm: {cfg['group_name']}", size=12.5, bold=True, color=C_EMERALD_LT)
    _add_text(s1, 1.0, 5.9, 9.5, 0.65, f"Thành viên: {members_inline}", size=12, color=C_WHITE)
    _add_text(s1, 10.1, 5.85, 2.3, 0.4, cfg["location_date"], size=10.5, color=C_BORDER, align=PP_ALIGN.RIGHT)

    # --- SLIDE 2: ĐẶT VẤN ĐỀ ---
    s2 = prs.slides.add_slide(blank)
    _add_header_footer(s2, "01 · Đặt vấn đề", "Bối cảnh & 3 điểm nghẽn khi đầu tư cổ phiếu Ngân hàng", 2)
    pains = [
        ("01", "Không biết Rẻ hay Đắt", "Mua theo cảm tính, tin đồn hoặc đà tăng ngắn hạn — thiếu một mức Giá trị hợp lý làm điểm neo đối chiếu."),
        ("02", "Đúng mã nhưng Sai thời điểm", "Giải ngân khi xu hướng giá vẫn đang giảm — dễ rơi vào trạng thái kẹp vốn kéo dài dù doanh nghiệp làm ăn tốt."),
        ("03", "Thiếu kỷ luật Cắt lỗ & Vốn", "Không xác định trước điểm dừng lỗ và khối lượng cổ phiếu phù hợp với số vốn thực có trước khi bấm nút mua."),
    ]
    for idx, (num_txt, c_title, c_desc) in enumerate(pains):
        x = 0.7 + idx * 4.08
        _add_rect(s2, x, 1.85, 3.78, 3.35, C_LIGHT_BG, border_color=C_BORDER)
        _add_text(s2, x + 0.25, 2.05, 1.2, 0.55, num_txt, size=28, bold=True, color=C_EMERALD)
        _add_text(s2, x + 0.25, 2.75, 3.3, 0.45, c_title, size=15, bold=True, color=C_NAVY)
        _add_text(s2, x + 0.25, 3.3, 3.3, 1.65, c_desc, size=13, color=C_SLATE)
    _add_banner(
        s2,
        5.55,
        "Vì sao tập trung chuyên sâu ngành Ngân hàng?",
        "Nhóm trụ cột thị trường · Thanh khoản cao · Báo cáo tài chính minh bạch và đồng nhất theo chuẩn chung — lý tưởng để xây dựng hệ thống định giá theo ngành.",
    )

    # --- SLIDE 3: TIẾP CẬN NGƯỜI DÙNG ---
    s3 = prs.slides.add_slide(blank)
    _add_header_footer(s3, "02 · Tiếp cận người dùng", "Đặt người dùng làm trung tâm — Tách biệt Nghiên cứu và Sản phẩm", 3)
    _add_rect(s3, 0.7, 1.8, 5.75, 3.45, C_LIGHT_BG, border_color=C_BORDER)
    _add_text(s3, 0.95, 2.0, 5.2, 0.35, "NHÓM NGƯỜI DÙNG 1", size=10, bold=True, color=C_EMERALD)
    _add_text(s3, 0.95, 2.35, 5.2, 0.4, "Nhà đầu tư mới (F0 / Vốn nhỏ)", size=16, bold=True, color=C_NAVY)
    _add_bullets(s3, 0.95, 2.9, 5.2, 2.1, [
        ("", "Ít thời gian theo dõi bảng điện, ngại thuật ngữ chuyên sâu."),
        ("Mục tiêu:", "Cần biết nhanh ngân hàng nào đang rẻ & khỏe."),
        ("Kỳ vọng:", "Gợi ý rõ số lượng mua vừa túi tiền và điểm cắt lỗ an toàn."),
    ], size=13)

    _add_rect(s3, 6.88, 1.8, 5.75, 3.45, C_LIGHT_BG, border_color=C_BORDER)
    _add_text(s3, 7.13, 2.0, 5.2, 0.35, "NHÓM NGƯỜI DÙNG 2", size=10, bold=True, color=C_EMERALD)
    _add_text(s3, 7.13, 2.35, 5.2, 0.4, "Nhà đầu tư chủ động", size=16, bold=True, color=C_NAVY)
    _add_bullets(s3, 7.13, 2.9, 5.2, 2.1, [
        ("", "Cần sàng lọc nhanh và đặt nhiều ngân hàng cạnh nhau so sánh."),
        ("Mục tiêu:", "Cần bộ lọc kỹ thuật giúp canh điểm vào / thoát lệnh rõ ràng."),
        ("Kỳ vọng:", "Tự kiểm chứng lại chiến lược trên dữ liệu lịch sử trước khi tin dùng."),
    ], size=13)
    _add_banner(
        s3,
        5.55,
        "Nguyên tắc thiết kế HappiiValue v2:",
        "Tuyệt đối không nhồi bảng thông số ML kỹ thuật (Heatmap, Boxplot, siêu tham số...) lên giao diện chính — chuyển hóa thành lời giải thích dễ hiểu và con số hành động.",
    )

    # --- SLIDE 4: HƯỚNG GIẢI 3 TRỤ CỘT ---
    s4 = prs.slides.add_slide(blank)
    _add_header_footer(s4, "03 · Hướng giải tổng thể", "Giải quyết trọn vẹn 3 câu hỏi đầu tư trong một hệ thống duy nhất", 4)
    pillars = [
        ("TRỤ CỘT 1 · ĐỊNH GIÁ AI", '"Nên mua ngân hàng nào đang rẻ?"', "Dùng mô hình Học máy học từ dữ liệu báo cáo tài chính nhiều năm để ước lượng Giá trị hợp lý và biên an toàn của từng ngân hàng.", C_EMERALD_BG, C_EMERALD, C_EMERALD_DARK),
        ("TRỤ CỘT 2 · PHÂN TÍCH KỸ THUẬT", '"Khi nào là điểm vào / thoát lệnh?"', "Dùng hệ thống 5 đường EMA kết hợp động lượng MACD để xác nhận dòng tiền đồng thuận trước khi giải ngân.", C_LIGHT_BG, C_BORDER, C_NAVY),
        ("TRỤ CỘT 3 · QUẢN TRỊ VỐN", '"Đi bao nhiêu tiền & cắt lỗ ở đâu?"', "Tự động đề xuất Stop Loss thích ứng, Take Profit, khối lượng chuẩn lô sàn HOSE và cho phép kiểm chứng ngược Backtest.", C_AMBER_BG, C_AMBER_BD, C_AMBER_DARK),
    ]
    for idx, (tag, q, d, bg_c, bd_c, t_c) in enumerate(pillars):
        x = 0.7 + idx * 4.08
        _add_rect(s4, x, 1.85, 3.78, 3.35, bg_c, border_color=bd_c)
        _add_text(s4, x + 0.25, 2.1, 3.3, 0.35, tag, size=10, bold=True, color=t_c)
        _add_text(s4, x + 0.25, 2.55, 3.3, 0.7, q, size=15.5, bold=True, color=t_c)
        _add_text(s4, x + 0.25, 3.35, 3.3, 1.6, d, size=13, color=C_SLATE)
    _add_banner(
        s4,
        5.55,
        "Giá trị cốt lõi:",
        "Kết hợp Phân tích Cơ bản + Phân tích Kỹ thuật + Kỷ luật Quản trị Vốn nhằm loại bỏ tối đa quyết định mua bán theo cảm tính.",
    )

    # --- SLIDE 5: DỮ LIỆU & TIỀN XỬ LÝ ---
    s5 = prs.slides.add_slide(blank)
    _add_header_footer(s5, "04 · Dữ liệu & Tiền xử lý", 'Làm sạch dữ liệu đúng thực tế — Không "nhìn trước tương lai"', 5)
    dsteps = [
        ("01", "Nguồn mở & Minh bạch", "Trích xuất trực tiếp từ các cổng API công khai miễn phí (giá giao dịch ngày + BCTC quý chuẩn ngân hàng).", C_LIGHT_BG, C_BORDER),
        ("02", "Độ trễ công bố BCTC", "Cộng độ trễ công bố thực tế sau khi kết thúc quý rồi ghép lùi — đảm bảo mô hình không ăn gian số liệu chưa ra mắt.", C_EMERALD_BG, C_EMERALD),
        ("03", "Đồng nhất & Khử nhiễu", "Quy đổi chỉ số tài chính khớp với giá điều chỉnh cổ tức chia tách; xử lý khuyết thiếu và ngoại lai an toàn.", C_LIGHT_BG, C_BORDER),
        ("04", "Chia theo thời gian", "Phân chia nghiêm ngặt theo trình tự thời gian: Quá khứ để học -> Tương lai kiểm tra -> Phiên gần nhất thử nghiệm.", C_EMERALD_BG, C_EMERALD),
    ]
    for idx, (n_txt, t_txt, d_txt, bg_c, bd_c) in enumerate(dsteps):
        x = 0.7 + idx * 3.04
        _add_rect(s5, x, 1.85, 2.82, 3.35, bg_c, border_color=bd_c)
        _add_text(s5, x + 0.2, 2.05, 1.0, 0.5, n_txt, size=24, bold=True, color=C_EMERALD)
        _add_text(s5, x + 0.2, 2.65, 2.42, 0.55, t_txt, size=13.5, bold=True, color=C_NAVY)
        _add_text(s5, x + 0.2, 3.25, 2.42, 1.8, d_txt, size=11.5, color=C_SLATE)
    _add_banner(
        s5,
        5.55,
        "Nguyên tắc chống rò rỉ (Data Leakage):",
        "Mọi bước điền khuyết và chuẩn hóa đều được đóng gói trong Pipeline — tuyệt đối không trộn lẫn thông tin tương lai vào quá trình huấn luyện.",
    )

    # --- SLIDE 6: TRIỂN KHAI HỌC MÁY ---
    s6 = prs.slides.add_slide(blank)
    _add_header_footer(s6, "05 · Phương pháp Học máy (ITA202)", "Áp dụng Học máy đúng bản chất — Không chạy theo mô hình phức tạp", 6)
    _add_rect(s6, 0.7, 1.75, 5.75, 4.75, C_LIGHT_BG, border_color=C_BORDER)
    _add_text(s6, 0.95, 2.0, 5.25, 0.45, "Tách riêng 2 mục tiêu bài toán", size=16, bold=True, color=C_NAVY)
    _add_bullets(s6, 0.95, 2.6, 5.25, 3.6, [
        ("Nhánh Định giá Cơ bản:", "Chỉ dùng chỉ số tài chính (EPS, BVPS, ROE, Vốn hóa, Tăng trưởng LN...), cố tình không đưa giá hôm qua để ước lượng Giá trị hợp lý độc lập."),
        ("Nhánh Dự báo Tổng hợp:", "Bổ sung thêm các đặc trưng kỹ thuật ngắn hạn để theo sát biến động từng phiên."),
        ("Phân cụm K-Means:", "Gom nhóm các ngân hàng theo khẩu vị rủi ro – sinh lời phục vụ phân bổ danh mục."),
    ], size=13)

    _add_rect(s6, 6.88, 1.75, 5.75, 4.75, C_EMERALD_BG, border_color=C_EMERALD)
    _add_text(s6, 7.13, 2.0, 5.25, 0.45, "Đối chiếu đa thuật toán & Lý do chọn Ridge L2", size=16, bold=True, color=C_EMERALD_DARK)
    _add_bullets(s6, 7.13, 2.6, 5.25, 3.6, [
        ("Thử nghiệm đủ chuẩn ITA202:", "Tuyến tính cơ sở · Tuyến tính điều chuẩn (Ridge L2) · KNN · Cây quyết định · Rừng ngẫu nhiên."),
        ("Vì sao chọn Ridge L2?", "Ổn định khi các chỉ số tài chính tương quan cao với nhau (đa cộng tuyến) và ngoại suy tốt khi lợi nhuận ngân hàng tăng vượt đỉnh cũ."),
        ("Biên độ bất định:", "Kết hợp Rừng ngẫu nhiên tạo dải giá ước lượng thay vì chỉ đưa 1 điểm cứng."),
    ], size=13)

    # --- SLIDE 7: CHIẾN LƯỢC KỸ THUẬT & QUẢN TRỊ RỦI RO ---
    s7 = prs.slides.add_slide(blank)
    _add_header_footer(s7, "06 · Phân tích Kỹ thuật & Quản trị Vốn", "Biến khuyến nghị chung chung thành kế hoạch giao dịch cụ thể", 7)
    _add_rect(s7, 0.7, 1.75, 5.75, 4.75, C_LIGHT_BG, border_color=C_BORDER)
    _add_text(s7, 0.95, 2.0, 5.25, 0.35, "BỘ LỌC 5-EMA + MACD (MODULE ĐỘC LẬP)", size=10, bold=True, color=C_EMERALD)
    _add_text(s7, 0.95, 2.35, 5.25, 0.45, "Chỉ phát tín hiệu khi đồng thuận cả 3 yếu tố", size=15.5, bold=True, color=C_NAVY)
    _add_bullets(s7, 0.95, 2.95, 5.25, 3.3, [
        ("Vị thế xu hướng:", "Giá đóng cửa nằm hoàn toàn trên/dưới hệ thống 5 đường EMA (ngắn – trung – dài hạn)."),
        ("Hành động giá:", "Nến bứt phá cắt đồng thời và cùng hướng dốc các đường EMA ngắn hạn."),
        ("Động lượng:", "Chỉ báo MACD đảo chiều xác nhận dòng tiền quay lại."),
    ], size=13.5)

    _add_rect(s7, 6.88, 1.75, 5.75, 4.75, C_EMERALD_BG, border_color=C_EMERALD)
    _add_text(s7, 7.13, 2.0, 5.25, 0.35, "KỶ LUẬT QUẢN TRỊ VỐN SÁT SÀN HOSE", size=10, bold=True, color=C_EMERALD_DARK)
    _add_text(s7, 7.13, 2.35, 5.25, 0.45, "Tính sẵn SL, TP và Khối lượng trước khi mua", size=15.5, bold=True, color=C_EMERALD_DARK)
    _add_bullets(s7, 7.13, 2.95, 5.25, 3.3, [
        ("Cắt lỗ thích ứng:", "Tự điều chỉnh theo độ rung lắc riêng từng mã (ATR) hoặc ngưỡng kỹ thuật (EMA 50 / Đáy gần nhất)."),
        ("Chốt lời mục tiêu:", "Theo Giá trị hợp lý hoặc tỷ lệ Lời/Lỗ (R:R) tối thiểu 1:2."),
        ("Khối lượng theo % rủi ro:", "Khống chế khoản lỗ tối đa trong ngân sách cho phép & làm tròn lô chẵn sàn HOSE."),
    ], size=13.5)

    # --- SLIDE 8: KIẾN TRÚC & LUỒNG 5 BƯỚC ---
    s8 = prs.slides.add_slide(blank)
    _add_header_footer(s8, "07 · Kiến trúc triển khai & Luồng người dùng", "Từ Mô hình huấn luyện đến Ứng dụng Web mượt mà cho người dùng cuối", 8)
    _add_text(s8, 0.7, 1.65, 11.9, 0.35, "LUỒNG KỸ THUẬT (Nạp sẵn mô hình đã huấn luyện — phản hồi tức thì):", size=11.5, bold=True, color=C_SLATE)
    tech_steps = [
        ("API / File tĩnh", "OHLCV & BCTC Quý"),
        ("Tiền xử lý & Train", "Pipeline sạch"),
        ("Đóng gói (.pkl)", "Lưu bằng joblib"),
        ("Backend FastAPI", "RESTful API"),
        ("Web React SPA", "Giao diện quyết định"),
    ]
    for idx, (t, d) in enumerate(tech_steps):
        x = 0.7 + idx * 2.44
        _add_rect(s8, x, 2.08, 2.16, 1.35, C_WHITE, border_color=C_NAVY)
        _add_rect(s8, x, 2.08, 2.16, 0.1, C_NAVY, rounded=False)
        _add_text(s8, x + 0.1, 2.35, 1.96, 0.4, t, size=12.5, bold=True, color=C_NAVY, align=PP_ALIGN.CENTER)
        _add_text(s8, x + 0.1, 2.82, 1.96, 0.45, d, size=10.5, color=C_MUTED, align=PP_ALIGN.CENTER)
        if idx < 4:
            _add_text(s8, x + 2.16, 2.52, 0.28, 0.4, "→", size=16, bold=True, color=C_EMERALD, align=PP_ALIGN.CENTER)

    _add_text(s8, 0.7, 3.85, 11.9, 0.35, "LUỒNG TRẢI NGHIỆM NGƯỜI DÙNG (5 bước tự nhiên trên HappiiValue v2):", size=11.5, bold=True, color=C_EMERALD_DARK)
    ux_steps = [
        ("BƯỚC 1", "Sàng lọc", "Tổng quan & Bản đồ Cơ hội"),
        ("BƯỚC 2", "Thẩm định", "Quick Drawer & Ctrl+K"),
        ("BƯỚC 3", "Canh điểm", "5-EMA + Zoom / Soi lệnh"),
        ("BƯỚC 4", "Kế hoạch vốn", "SL/TP & Phân bổ tự động"),
        ("BƯỚC 5", "Giám sát", "Danh mục & Cảnh báo SL"),
    ]
    for idx, (k, t, d) in enumerate(ux_steps):
        x = 0.7 + idx * 2.44
        _add_rect(s8, x, 4.3, 2.16, 1.9, C_LIGHT_BG, border_color=C_EMERALD)
        _add_rect(s8, x, 4.3, 2.16, 0.1, C_EMERALD, rounded=False)
        _add_text(s8, x + 0.1, 4.52, 1.96, 0.3, k, size=9.5, bold=True, color=C_EMERALD, align=PP_ALIGN.CENTER)
        _add_text(s8, x + 0.1, 4.85, 1.96, 0.4, t, size=13, bold=True, color=C_NAVY, align=PP_ALIGN.CENTER)
        _add_text(s8, x + 0.1, 5.32, 1.96, 0.7, d, size=10.5, color=C_SLATE, align=PP_ALIGN.CENTER)
        if idx < 4:
            _add_text(s8, x + 2.16, 5.0, 0.28, 0.4, "→", size=16, bold=True, color=C_EMERALD, align=PP_ALIGN.CENTER)

    # --- SLIDE 9: MINH BẠCH, GIỚI HẠN & MỞ RỘNG ---
    s9 = prs.slides.add_slide(blank)
    _add_header_footer(s9, "08 · Minh bạch & Tầm nhìn phát triển", "Trung thực với rủi ro thị trường — Rõ ràng lộ trình mở rộng", 9)
    _add_rect(s9, 0.7, 1.75, 5.75, 4.75, C_AMBER_BG, border_color=C_AMBER_BD)
    _add_text(s9, 0.95, 2.0, 5.25, 0.45, "Nguyên tắc minh bạch & Giới hạn thực tế", size=16, bold=True, color=C_AMBER_DARK)
    _add_bullets(s9, 0.95, 2.65, 5.25, 3.6, [
        ("Minh bạch tối đa:", "Luôn công khai nguồn dữ liệu, ngày cập nhật mới nhất và biên độ bất định của ước lượng."),
        ("Vai trò trợ lý:", "Không kết nối đặt lệnh giao dịch trực tiếp; hỗ trợ quyết định khách quan."),
        ("Yếu tố ngoài mô hình:", "Tin tức vĩ mô đột xuất, cổ tức, quy định không bán khống & chu kỳ thanh toán trên sàn HOSE."),
    ], size=13.5)

    _add_rect(s9, 6.88, 1.75, 5.75, 4.75, C_EMERALD_BG, border_color=C_EMERALD)
    _add_text(s9, 7.13, 2.0, 5.25, 0.45, "Hướng phát triển sản phẩm trong tương lai", size=16, bold=True, color=C_EMERALD_DARK)
    _add_bullets(s9, 7.13, 2.65, 5.25, 3.6, [
        ("Mở rộng đa ngành:", "Nhân bản kiến trúc định giá chuyên ngành sang Chứng khoán và Bất động sản."),
        ("AI Đọc tin tức (NLP):", "Phân tích sắc thái tin tức tài chính tiếng Việt giúp cảnh báo sớm sự kiện bất thường."),
        ("Cảnh báo & Thương mại hóa:", "Gửi thông báo chạm vùng mua / cắt lỗ qua Telegram & vận hành theo mô hình Freemium."),
    ], size=13.5)

    # --- SLIDE 10: CẢM ƠN & CHUYỂN DEMO (with full-bleed cover art) ---
    s10 = prs.slides.add_slide(blank)
    _set_bg(s10, C_NAVY)
    if cover_img.exists():
        s10.shapes.add_picture(str(cover_img), Inches(0), Inches(0), width=Inches(13.333), height=Inches(7.5))
    _add_rect(s10, 0, 0, 13.333, 0.12, C_EMERALD, rounded=False)
    _add_text(s10, 0.75, 0.5, 9.5, 0.35, "NHÓM HAPPII · LỚP AI21301 · FPT POLYTECHNIC TÂY NGUYÊN", size=11, bold=True, color=C_EMERALD_LT)
    _add_text(s10, 11.2, 0.5, 1.4, 0.35, "Slide 10 / 10", size=11, color=C_BORDER, align=PP_ALIGN.RIGHT)

    _add_rect(s10, 3.6, 1.55, 6.13, 0.5, C_DARK_CARD, border_color=C_EMERALD)
    _add_text(s10, 3.7, 1.65, 5.93, 0.35, "CHUYỂN SANG PHẦN DEMO TRỰC TIẾP SẢN PHẨM", size=12, bold=True, color=C_EMERALD_LT, align=PP_ALIGN.CENTER)

    _add_text(s10, 0.75, 2.3, 11.83, 0.9, "TRÂN TRỌNG CẢM ƠN!", size=40, bold=True, color=C_WHITE, align=PP_ALIGN.CENTER)
    _add_text(s10, 0.75, 3.3, 11.83, 0.5, f"Cảm ơn Thầy {cfg['lecturer']} và Hội đồng chấm bài đã lắng nghe phần trình bày của Nhóm Happii.", size=15, color=C_BORDER, align=PP_ALIGN.CENTER)

    _add_rect(s10, 0.75, 4.45, 11.83, 2.35, C_DARK_CARD, border_color=C_SLATE)
    _add_text(s10, 1.0, 4.65, 11.3, 0.4, "Nội dung trình diễn trực tiếp trên HappiiValue v2 (Kiểm chứng toàn bộ số liệu & kết quả thực tế):", size=12.5, bold=True, color=C_EMERALD_LT)
    demo_items = [
        ("1. Tổng quan & Ctrl+K", "Bản đồ Cơ hội, Ngăn xem nhanh & Chi tiết mã."),
        ("2. Thêm mã NH mới", "Chặn mã ngoài ngành & nạp trực tuyến ngân hàng mới."),
        ("3. Danh mục & Vốn nhỏ", "Quản lý Holdings & Phân bổ tự động theo khẩu vị."),
        ("4. Tín hiệu 5-EMA + MACD", "Phóng to biểu đồ, Soi lệnh & Nạp file CSV."),
        ("5. Backtest & Live HOSE", "Kiểm chứng lịch sử & Minh bạch nguồn dữ liệu."),
    ]
    for idx, (dt, dd) in enumerate(demo_items):
        x = 1.0 + idx * 2.28
        _add_text(s10, x, 5.15, 2.15, 0.4, dt, size=11, bold=True, color=C_WHITE)
        _add_text(s10, x, 5.6, 2.15, 0.95, dd, size=10, color=C_BORDER)

    prs.save(str(OUT_PPTX))
    print("Generated editable 10-slide PPTX:", OUT_PPTX)
    return OUT_PPTX


if __name__ == "__main__":
    build_pptx()
