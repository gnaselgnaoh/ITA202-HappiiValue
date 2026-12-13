"""
Master academic PDF compiler for HappiiValue v2 Full Final Report (>= 100 pages).

Features:
- Pure Vietnamese student academic A4 portrait format (no flashy colors)
- Times New Roman / Liberation Serif 13pt, 1.5 line spacing, justify, 1.27cm first-line indent
- Margins: Left 3cm, Right 2cm, Top/Bottom 2.5cm
- Page numbering: Cover (none) -> Frontmatter (Roman i, ii, ...) -> Main (Arabic 1, 2, ...)
- Automatic exact page-number extraction for TOC, List of Tables, and List of Figures
- Reads all editable placeholders (group members, lecturer, video link) from report_config.json
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Tuple

import weasyprint

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from reports.final_100p_report.chapters.ch01_dat_van_de import render_ch01
from reports.final_100p_report.chapters.ch02_co_so_ly_thuyet import render_ch02
from reports.final_100p_report.chapters.ch03_du_lieu_va_thiet_ke import render_ch03
from reports.final_100p_report.chapters.ch04_ket_qua_dat_duoc import render_ch04
from reports.final_100p_report.chapters.ch05_tai_lieu_kiem_thu import render_ch05
from reports.final_100p_report.chapters.ch06_dong_gop_va_ket_luan import render_ch06
from reports.final_100p_report.chapters.ch07_tham_khao_va_phu_luc import render_references_and_appendices
from reports.final_100p_report.styles import BASE_CSS

REPORT_DIR = Path(__file__).resolve().parent
CONFIG_PATH = REPORT_DIR / "report_config.json"
OUT_PDF = REPORT_DIR / "Bao_Cao_Tong_Ket_HappiiValue_Full.pdf"


def _wrap(body_html: str, page_css: str) -> str:
    return (
        "<!DOCTYPE html><html lang='vi'><head><meta charset='utf-8' />"
        f"<style>{BASE_CSS}\n{page_css}</style></head><body>{body_html}</body></html>"
    )


def _extract_anchor_pages(doc: weasyprint.Document) -> Dict[str, int]:
    """Map HTML element IDs to their exact 1-based page number inside a rendered WeasyPrint Document."""
    anchor_map: Dict[str, int] = {}
    for page_idx, page in enumerate(doc.pages, start=1):
        for anchor_name in page.anchors.keys():
            if anchor_name not in anchor_map:
                anchor_map[anchor_name] = page_idx
    return anchor_map


def _parse_metadata_items(html: str) -> Tuple[List[Tuple[str, int, str]], List[Tuple[str, str]], List[Tuple[str, str]]]:
    """Extract ordered (id, level, title) for TOC, (id, title) for LOT, and (id, title) for LOF."""
    toc_items = re.findall(r'id="([^"]+)"\s+data-toc="(\d+)"\s+data-title="([^"]+)"', html)
    lot_items = re.findall(r'id="([^"]+)"\s+data-lot="([^"]+)"', html)
    lof_items = re.findall(r'id="([^"]+)"\s+data-lof="([^"]+)"', html)
    return (
        [(i, int(lvl), t) for i, lvl, t in toc_items],
        [(i, t) for i, t in lot_items],
        [(i, t) for i, t in lof_items],
    )


def _render_cover(cfg: Dict[str, Any]) -> str:
    members_html = "<br/>".join(
        f"{i}. {m['name']} – {m['student_id']}" for i, m in enumerate(cfg.get("members", []), 1)
    )
    return f"""
<div class="cover-page">
  <div class="cover-top">
    <div class="cover-school">{cfg['school']}</div>
    <div class="cover-dept">{cfg['department']}</div>
    <div class="cover-dept" style="font-size: 12pt; margin-top: 2pt;">{cfg.get('major', '')}</div>
    <div class="cover-rule"></div>
  </div>

  <div class="cover-middle">
    <div class="cover-doc-type">BÁO CÁO TỔNG KẾT DỰ ÁN MÔN HỌC</div>
    <div class="cover-course">Môn học: {cfg['course']}</div>
    <div class="cover-title">{cfg.get('title', '')}</div>
    <div class="cover-subtitle">{cfg.get('subtitle', '')}</div>
  </div>

  <div class="cover-meta">
    <table>
      <tr><td class="label">Giảng viên hướng dẫn:</td><td>{cfg['lecturer']}</td></tr>
      <tr><td class="label">Nhóm thực hiện:</td><td>{cfg['group_name']}</td></tr>
      <tr><td class="label">Danh sách thành viên:</td><td>{members_html}</td></tr>
    </table>
  </div>

  <div class="cover-footer">{cfg['location_date']}</div>
</div>
"""


def _render_frontmatter(
    cfg: Dict[str, Any],
    toc_items: List[Tuple[str, int, str]],
    lot_items: List[Tuple[str, str]],
    lof_items: List[Tuple[str, str]],
    anchor_pages: Dict[str, int],
) -> str:
    toc_li = "\n".join(
        f"<li class='toc-item lvl{lvl}'><span>{title}</span><span>{anchor_pages.get(aid, '')}</span></li>"
        for aid, lvl, title in toc_items
    )
    lot_li = "\n".join(
        f"<li class='toc-item'><span>{title}</span><span>{anchor_pages.get(aid, '')}</span></li>"
        for aid, title in lot_items
    )
    lof_li = "\n".join(
        f"<li class='toc-item'><span>{title}</span><span>{anchor_pages.get(aid, '')}</span></li>"
        for aid, title in lof_items
    )

    return f"""
<h1 class="front-title">LỜI CẢM ƠN VÀ THÔNG TIN SẢN PHẨM NỘP BÀI</h1>
<p>
  Trong quá trình học tập học phần <strong>{cfg['course']}</strong> và triển khai dự án <strong>HappiiValue v2</strong>,
  nhóm thực hiện đã nhận được nhiều sự hướng dẫn tận tình về mặt phương pháp luận, chuẩn mực nghiên cứu khoa học
  cũng như góc nhìn thực tiễn từ phía giảng viên bộ môn. Nhóm xin gửi lời cảm ơn chân thành tới
  <strong>{cfg['lecturer']}</strong> đã định hướng rõ ràng giúp nhóm không chỉ hoàn thiện phần mô hình học máy
  mà còn đóng gói được một ứng dụng web thực tế, hướng trực tiếp tới nhu cầu của nhà đầu tư cá nhân.
</p>
<p>
  Nhóm cũng xin cảm ơn các tổ chức đã cung cấp cổng dữ liệu tài chính công khai, minh bạch (DNSE, VNDIRECT, Vietcap IQ)
  cùng cộng đồng mã nguồn mở Python, Scikit-learn, FastAPI và React. Mặc dù nhóm đã nỗ lực kiểm chứng dữ liệu, rà soát
  công thức và kiểm thử kỹ lưỡng toàn bộ hệ thống, báo cáo chắc chắn không thể tránh khỏi những thiếu sót nhất định.
  Nhóm rất mong nhận được các ý kiến đóng góp quý báu từ Hội đồng chấm bài.
</p>

<div class="info-box">
  <p class="no-indent"><strong>Thông tin sản phẩm bàn giao và Video Demo chức năng:</strong></p>
  <ul>
    <li><strong>Video Demo chức năng (Link trực tiếp):</strong> {cfg['video_demo_link']}</li>
    <li><strong>Mã nguồn hoàn chỉnh &amp; Tài liệu nộp:</strong> {cfg['repo_link']}</li>
    <li><strong>Cấu trúc sản phẩm:</strong> Dữ liệu thô &amp; sạch (<code>.csv</code>), 4 Jupyter Notebooks (<code>.ipynb</code>), 6 mô hình đã huấn luyện (<code>.pkl</code>), Module Phân tích Kỹ thuật độc lập (<code>src/ta_signals/</code>), Ứng dụng Web (FastAPI + React) và Báo cáo tổng kết này.</li>
  </ul>
</div>

<div class="page-break"></div>
<h1 class="front-title">MỤC LỤC</h1>
<ul class="toc-list">
  {toc_li}
</ul>

<div class="page-break"></div>
<h1 class="front-title">DANH MỤC BẢNG BIỂU</h1>
<ul class="toc-list">
  {lot_li}
</ul>

<div class="page-break"></div>
<h1 class="front-title">DANH MỤC HÌNH ẢNH</h1>
<ul class="toc-list">
  {lof_li}
</ul>

<div class="page-break"></div>
<h1 class="front-title">DANH MỤC TỪ VIẾT TẮT</h1>
<table class="std-table">
  <thead>
    <tr>
      <th style="width: 22%;">Từ viết tắt</th>
      <th style="width: 36%;">Tiếng Anh đầy đủ</th>
      <th style="width: 42%;">Giải nghĩa tiếng Việt</th>
    </tr>
  </thead>
  <tbody>
    <tr><td class="center"><strong>HOSE</strong></td><td>Ho Chi Minh City Stock Exchange</td><td>Sở Giao dịch Chứng khoán TP. Hồ Chí Minh</td></tr>
    <tr><td class="center"><strong>OHLCV</strong></td><td>Open, High, Low, Close, Volume</td><td>Giá mở cửa, cao nhất, thấp nhất, đóng cửa và khối lượng</td></tr>
    <tr><td class="center"><strong>BCTC</strong></td><td>Financial Statements</td><td>Báo cáo tài chính (theo quý / năm)</td></tr>
    <tr><td class="center"><strong>EPS</strong></td><td>Earnings Per Share</td><td>Thu nhập ròng trên mỗi cổ phiếu</td></tr>
    <tr><td class="center"><strong>BVPS</strong></td><td>Book Value Per Share</td><td>Giá trị sổ sách trên mỗi cổ phiếu</td></tr>
    <tr><td class="center"><strong>ROE / ROA</strong></td><td>Return on Equity / Assets</td><td>Tỷ suất sinh lời trên vốn chủ sở hữu / tổng tài sản</td></tr>
    <tr><td class="center"><strong>NIM</strong></td><td>Net Interest Margin</td><td>Biên lãi thuần đặc thù ngành ngân hàng</td></tr>
    <tr><td class="center"><strong>CIR</strong></td><td>Cost-to-Income Ratio</td><td>Tỷ lệ chi phí hoạt động trên tổng thu nhập</td></tr>
    <tr><td class="center"><strong>EMA</strong></td><td>Exponential Moving Average</td><td>Đường trung bình động hàm mũ</td></tr>
    <tr><td class="center"><strong>MACD</strong></td><td>Moving Average Convergence Divergence</td><td>Chỉ báo hội tụ – phân kỳ trung bình động</td></tr>
    <tr><td class="center"><strong>ATR</strong></td><td>Average True Range</td><td>Biên độ biến động thực trung bình</td></tr>
    <tr><td class="center"><strong>SL / TP</strong></td><td>Stop Loss / Take Profit</td><td>Điểm cắt lỗ / Điểm chốt lời mục tiêu</td></tr>
    <tr><td class="center"><strong>R:R</strong></td><td>Risk : Reward Ratio</td><td>Tỷ lệ Rủi ro trên Lợi nhuận kỳ vọng</td></tr>
    <tr><td class="center"><strong>EDA</strong></td><td>Exploratory Data Analysis</td><td>Phân tích khám phá dữ liệu</td></tr>
    <tr><td class="center"><strong>ML</strong></td><td>Machine Learning</td><td>Học máy</td></tr>
    <tr><td class="center"><strong>API / SPA</strong></td><td>Application Programming Interface / Single Page App</td><td>Giao diện lập trình ứng dụng / Ứng dụng web trang đơn</td></tr>
  </tbody>
</table>
"""


def build_full_report() -> Path:
    cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))

    # 1. Assemble Main Content (Chapters 1-6 + References + Appendices A & B)
    main_html = "\n".join(
        [
            render_ch01(),
            render_ch02(),
            render_ch03(),
            render_ch04(),
            render_ch05(),
            render_ch06(cfg),
            render_references_and_appendices(),
        ]
    )

    cover_page_css = "@page { size: A4 portrait; margin: 2cm 2cm 2cm 3cm; @bottom-center { content: none; } }"
    front_page_css = (
        "@page { size: A4 portrait; margin: 2.5cm 2cm 2.5cm 3cm; "
        "@bottom-center { content: counter(page, lower-roman); font-family: 'Times New Roman','Liberation Serif','Noto Serif',serif; font-size: 12pt; } }"
    )
    main_page_css = (
        "@page { size: A4 portrait; margin: 2.5cm 2cm 2.5cm 3cm; "
        "@bottom-center { content: counter(page, decimal); font-family: 'Times New Roman','Liberation Serif','Noto Serif',serif; font-size: 12pt; } }"
    )

    print("1/4 Rendering Main Content to compute exact TOC/LOT/LOF page numbers...")
    doc_main = weasyprint.HTML(string=_wrap(main_html, main_page_css), base_url=str(PROJECT_ROOT)).render()
    anchor_pages = _extract_anchor_pages(doc_main)
    toc_items, lot_items, lof_items = _parse_metadata_items(main_html)

    print("2/4 Rendering Cover Page...")
    doc_cover = weasyprint.HTML(string=_wrap(_render_cover(cfg), cover_page_css), base_url=str(PROJECT_ROOT)).render()

    print("3/4 Rendering Frontmatter (Roman numerals i, ii, ...)...")
    front_html = _render_frontmatter(cfg, toc_items, lot_items, lof_items, anchor_pages)
    doc_front = weasyprint.HTML(string=_wrap(front_html, front_page_css), base_url=str(PROJECT_ROOT)).render()

    print("4/4 Merging Cover + Frontmatter + Main Content into final PDF...")
    all_pages = doc_cover.pages + doc_front.pages + doc_main.pages
    doc_cover.copy(all_pages).write_pdf(str(OUT_PDF))

    print(
        f"SUCCESS! Generated: {OUT_PDF}\n"
        f"  Cover pages:       {len(doc_cover.pages)}\n"
        f"  Frontmatter pages: {len(doc_front.pages)} (i .. {len(doc_front.pages)})\n"
        f"  Main pages:        {len(doc_main.pages)} (1 .. {len(doc_main.pages)})\n"
        f"  TOTAL PAGES:       {len(all_pages)}"
    )
    return OUT_PDF


if __name__ == "__main__":
    build_full_report()
