"""Shared academic A4 CSS and clean monochrome SVG architectural diagrams."""

BASE_CSS = """
* {
    box-sizing: border-box;
}

body {
    font-family: "Times New Roman", "Liberation Serif", "Noto Serif", serif;
    font-size: 13pt;
    line-height: 1.5;
    color: #000000;
    margin: 0;
    padding: 0;
}

.cover-page {
    border: 2.5pt double #000000;
    padding: 1.3cm 1.2cm;
    height: 22.8cm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    text-align: center;
}
.cover-school { font-size: 14pt; font-weight: bold; text-transform: uppercase; }
.cover-dept { font-size: 13pt; font-weight: bold; text-transform: uppercase; margin-top: 4pt; }
.cover-rule { width: 6cm; border-top: 1pt solid #000000; margin: 10pt auto 0 auto; }
.cover-doc-type { font-size: 16pt; font-weight: bold; text-transform: uppercase; letter-spacing: 0.5pt; }
.cover-course { font-size: 13pt; margin-top: 6pt; font-weight: bold; }
.cover-title { font-size: 15.5pt; font-weight: bold; text-transform: uppercase; line-height: 1.45; margin-top: 1.1cm; padding: 0 0.3cm; }
.cover-subtitle { font-size: 13pt; font-style: italic; margin-top: 10pt; }
.cover-meta { text-align: left; margin: 0 auto; width: 92%; font-size: 12.5pt; line-height: 1.55; }
.cover-meta table { width: 100%; border-collapse: collapse; border: none; }
.cover-meta td { border: none; padding: 3pt 4pt; vertical-align: top; }
.cover-meta td.label { width: 40%; font-weight: bold; }
.cover-footer { font-size: 13pt; font-weight: bold; }

.page-break { page-break-before: always; }

h1.chapter-title {
    font-size: 15pt;
    font-weight: bold;
    text-transform: uppercase;
    text-align: center;
    margin: 0 0 14pt 0;
    line-height: 1.4;
    page-break-after: avoid;
}
h1.front-title {
    font-size: 14pt;
    font-weight: bold;
    text-transform: uppercase;
    text-align: center;
    margin: 0 0 14pt 0;
    page-break-after: avoid;
}
h2 {
    font-size: 13.5pt;
    font-weight: bold;
    margin: 14pt 0 6pt 0;
    text-align: left;
    page-break-after: avoid;
}
h3 {
    font-size: 13pt;
    font-weight: bold;
    font-style: italic;
    margin: 10pt 0 6pt 0;
    text-align: left;
    page-break-after: avoid;
}
h4 {
    font-size: 13pt;
    font-weight: bold;
    margin: 8pt 0 4pt 0;
    text-align: left;
    page-break-after: avoid;
}

p {
    text-align: justify;
    text-indent: 1.27cm;
    margin-top: 6pt;
    margin-bottom: 6pt;
}
p.no-indent { text-indent: 0; }

ul, ol {
    margin-top: 4pt;
    margin-bottom: 6pt;
    padding-left: 1.27cm;
}
li {
    text-align: justify;
    margin-bottom: 4pt;
}

.formula-box {
    text-align: center;
    font-style: italic;
    margin: 8pt 0;
    padding: 6pt 10pt;
    border-left: 2pt solid #000000;
    background: #fafafa;
    page-break-inside: avoid;
}

.info-box {
    border: 0.75pt solid #000000;
    padding: 8pt 12pt;
    margin: 10pt 0;
    background: #fafafa;
    page-break-inside: avoid;
}

.code-block {
    font-family: "DejaVu Sans Mono", "Liberation Mono", monospace;
    font-size: 9.5pt;
    line-height: 1.35;
    background: #f7f7f7;
    border: 0.5pt solid #888888;
    padding: 8pt 10pt;
    margin: 8pt 0;
    white-space: pre-wrap;
    page-break-inside: avoid;
}

.table-caption {
    text-align: center;
    text-indent: 0;
    font-weight: bold;
    font-size: 12pt;
    margin: 10pt 0 4pt 0;
    page-break-after: avoid;
}

table.std-table {
    width: 100%;
    table-layout: fixed;
    border-collapse: collapse;
    margin: 0 0 10pt 0;
    font-size: 10.5pt;
    line-height: 1.35;
}
table.std-table.compact {
    font-size: 9pt;
    line-height: 1.25;
}
table.std-table th,
table.std-table td {
    border: 0.75pt solid #000000;
    padding: 3.5pt 4pt;
    vertical-align: top;
    overflow-wrap: anywhere;
    word-wrap: break-word;
    word-break: break-word;
}
table.std-table.compact th,
table.std-table.compact td {
    padding: 3pt 3pt;
}
code {
    font-family: "DejaVu Sans Mono", "Liberation Mono", monospace;
    font-size: 9.5pt;
    overflow-wrap: anywhere;
    word-break: break-word;
}
table.std-table th {
    background-color: #efefef;
    font-weight: bold;
    text-align: center;
}
table.std-table td.num { text-align: right; }
table.std-table td.center { text-align: center; }
table.std-table tr { page-break-inside: avoid; }

.figure-block {
    text-align: center;
    margin: 10pt 0;
    page-break-inside: avoid;
}
.figure-block img {
    max-width: 98%;
    max-height: 11cm;
    border: 0.5pt solid #777777;
}
.figure-block svg {
    max-width: 100%;
    height: auto;
    border: 0.5pt solid #777777;
    background: #ffffff;
}
.figure-caption {
    text-align: center;
    text-indent: 0;
    font-style: italic;
    font-size: 11.5pt;
    margin-top: 4pt;
}

.toc-list { list-style: none; padding-left: 0; margin: 0; font-size: 12pt; }
.toc-item { display: flex; justify-content: space-between; margin-bottom: 4pt; border-bottom: 0.5pt dotted #555555; }
.toc-item.lvl1 { font-weight: bold; margin-top: 6pt; }
.toc-item.lvl2 { padding-left: 0.7cm; }
.toc-item.lvl3 { padding-left: 1.4cm; font-style: italic; }

.bank-profile-card {
    border: 0.75pt solid #000000;
    padding: 10pt 12pt;
    margin-bottom: 12pt;
    page-break-inside: avoid;
}
.bank-profile-header {
    font-size: 13pt;
    font-weight: bold;
    border-bottom: 1pt solid #000000;
    padding-bottom: 4pt;
    margin-bottom: 6pt;
}
"""


SVG_SYSTEM_ARCHITECTURE = """
<svg viewBox="0 0 760 320" xmlns="http://www.w3.org/2000/svg" font-family="Liberation Serif, Noto Serif, serif">
  <rect x="10" y="10" width="740" height="300" fill="#ffffff" stroke="#000000" stroke-width="1"/>
  <text x="380" y="32" text-anchor="middle" font-size="13" font-weight="bold">KIẾN TRÚC TỔNG THỂ 4 TẦNG CỦA HỆ THỐNG HAPPIIVALUE V2</text>

  <!-- Layer 1: Data Sources -->
  <rect x="30" y="50" width="160" height="235" fill="#f7f7f7" stroke="#000000" stroke-width="1"/>
  <text x="110" y="70" text-anchor="middle" font-size="11" font-weight="bold">TẦNG 1: NGUỒN DỮ LIỆU</text>
  <rect x="44" y="85" width="132" height="46" fill="#ffffff" stroke="#000000"/>
  <text x="110" y="104" text-anchor="middle" font-size="10" font-weight="bold">DNSE / VNDIRECT API</text>
  <text x="110" y="120" text-anchor="middle" font-size="9">Giá OHLCV ngày (HOSE)</text>
  <rect x="44" y="145" width="132" height="46" fill="#ffffff" stroke="#000000"/>
  <text x="110" y="164" text-anchor="middle" font-size="10" font-weight="bold">Vietcap IQ API</text>
  <text x="110" y="180" text-anchor="middle" font-size="9">BCTC Quý chuẩn VAS</text>
  <rect x="44" y="205" width="132" height="46" fill="#ffffff" stroke="#000000"/>
  <text x="110" y="224" text-anchor="middle" font-size="10" font-weight="bold">File tĩnh .CSV / .JSON</text>
  <text x="110" y="240" text-anchor="middle" font-size="9">Nạp dữ liệu kiểm thử TA</text>

  <!-- Arrow 1->2 -->
  <line x1="190" y1="168" x2="218" y2="168" stroke="#000000" stroke-width="1.2"/>
  <polygon points="218,164 226,168 218,172" fill="#000000"/>

  <!-- Layer 2: ML & TA Core -->
  <rect x="226" y="50" width="185" height="235" fill="#f7f7f7" stroke="#000000" stroke-width="1"/>
  <text x="318" y="70" text-anchor="middle" font-size="11" font-weight="bold">TẦNG 2: LÕI ML &amp; TA</text>
  <rect x="240" y="85" width="157" height="42" fill="#ffffff" stroke="#000000"/>
  <text x="318" y="103" text-anchor="middle" font-size="10" font-weight="bold">Tiền xử lý &amp; Độ trễ 45 ngày</text>
  <text x="318" y="118" text-anchor="middle" font-size="9">Split-Adj · Winsorize · Pipeline</text>
  <rect x="240" y="137" width="157" height="42" fill="#ffffff" stroke="#000000"/>
  <text x="318" y="155" text-anchor="middle" font-size="10" font-weight="bold">Mô hình Học máy (.pkl)</text>
  <text x="318" y="170" text-anchor="middle" font-size="9">Ridge L2 · RF Band · K-Means</text>
  <rect x="240" y="189" width="157" height="42" fill="#ffffff" stroke="#000000"/>
  <text x="318" y="207" text-anchor="middle" font-size="10" font-weight="bold">Module Kỹ thuật (ta_signals)</text>
  <text x="318" y="222" text-anchor="middle" font-size="9">5-EMA · MACD · Sizing % Rủi ro</text>
  <rect x="240" y="241" width="157" height="34" fill="#ffffff" stroke="#000000"/>
  <text x="318" y="262" text-anchor="middle" font-size="9.5" font-weight="bold">Backtest HOSE (Phí/Thuế/T+2.5)</text>

  <!-- Arrow 2->3 -->
  <line x1="411" y1="168" x2="439" y2="168" stroke="#000000" stroke-width="1.2"/>
  <polygon points="439,164 447,168 439,172" fill="#000000"/>

  <!-- Layer 3: FastAPI -->
  <rect x="447" y="50" width="128" height="235" fill="#f7f7f7" stroke="#000000" stroke-width="1"/>
  <text x="511" y="70" text-anchor="middle" font-size="11" font-weight="bold">TẦNG 3: API</text>
  <rect x="458" y="92" width="106" height="165" fill="#ffffff" stroke="#000000"/>
  <text x="511" y="114" text-anchor="middle" font-size="10.5" font-weight="bold">FastAPI Server</text>
  <text x="511" y="136" text-anchor="middle" font-size="9">/api/dashboard</text>
  <text x="511" y="152" text-anchor="middle" font-size="9">/api/screener</text>
  <text x="511" y="168" text-anchor="middle" font-size="9">/api/stocks/{sym}</text>
  <text x="511" y="184" text-anchor="middle" font-size="9">/api/risk-plan</text>
  <text x="511" y="200" text-anchor="middle" font-size="9">/api/portfolio/*</text>
  <text x="511" y="216" text-anchor="middle" font-size="9">/api/ta-signals/*</text>
  <text x="511" y="232" text-anchor="middle" font-size="9">/api/backtest</text>
  <text x="511" y="248" text-anchor="middle" font-size="9">/api/data/refresh</text>

  <!-- Arrow 3->4 -->
  <line x1="575" y1="168" x2="603" y2="168" stroke="#000000" stroke-width="1.2"/>
  <polygon points="603,164 611,168 603,172" fill="#000000"/>

  <!-- Layer 4: React SPA -->
  <rect x="611" y="50" width="124" height="235" fill="#f7f7f7" stroke="#000000" stroke-width="1"/>
  <text x="673" y="70" text-anchor="middle" font-size="11" font-weight="bold">TẦNG 4: WEB UI</text>
  <rect x="622" y="92" width="102" height="165" fill="#ffffff" stroke="#000000"/>
  <text x="673" y="114" text-anchor="middle" font-size="10.5" font-weight="bold">React + Vite</text>
  <text x="673" y="136" text-anchor="middle" font-size="9">1. Tổng quan</text>
  <text x="673" y="152" text-anchor="middle" font-size="9">2. Khám phá</text>
  <text x="673" y="168" text-anchor="middle" font-size="9">3. Danh mục</text>
  <text x="673" y="184" text-anchor="middle" font-size="9">4. Theo dõi</text>
  <text x="673" y="200" text-anchor="middle" font-size="9">5. Tín hiệu TA</text>
  <text x="673" y="216" text-anchor="middle" font-size="9">6. Kiểm chứng</text>
  <text x="673" y="232" text-anchor="middle" font-size="9">7. Mô hình AI</text>
  <text x="673" y="248" text-anchor="middle" font-size="9">+ Quick Drawer</text>
</svg>
"""


SVG_USER_JOURNEY = """
<svg viewBox="0 0 760 200" xmlns="http://www.w3.org/2000/svg" font-family="Liberation Serif, Noto Serif, serif">
  <rect x="5" y="5" width="750" height="190" fill="#ffffff" stroke="#000000"/>
  <text x="380" y="28" text-anchor="middle" font-size="12.5" font-weight="bold">HÀNH TRÌNH RA QUYẾT ĐỊNH CỦA NHÀ ĐẦU TƯ TRÊN HAPPIIVALUE V2</text>

  <!-- 5 boxes -->
  <rect x="20" y="50" width="128" height="115" fill="#f7f7f7" stroke="#000000"/>
  <text x="84" y="70" text-anchor="middle" font-size="10.5" font-weight="bold">BƯỚC 1: SÀNG LỌC</text>
  <text x="84" y="92" text-anchor="middle" font-size="9.5">Mở Tổng quan /</text>
  <text x="84" y="107" text-anchor="middle" font-size="9.5">Khám phá hoặc Ctrl+K</text>
  <text x="84" y="128" text-anchor="middle" font-size="9" font-style="italic">Tìm ngân hàng rẻ</text>
  <text x="84" y="143" text-anchor="middle" font-size="9" font-style="italic">(Upside &ge; +15%)</text>

  <line x1="148" y1="108" x2="165" y2="108" stroke="#000000" stroke-width="1.2"/>
  <polygon points="165,104 173,108 165,112" fill="#000000"/>

  <rect x="173" y="50" width="128" height="115" fill="#f7f7f7" stroke="#000000"/>
  <text x="237" y="70" text-anchor="middle" font-size="10.5" font-weight="bold">BƯỚC 2: THẨM ĐỊNH</text>
  <text x="237" y="92" text-anchor="middle" font-size="9.5">Mở Quick Drawer /</text>
  <text x="237" y="107" text-anchor="middle" font-size="9.5">Trang Chi tiết mã</text>
  <text x="237" y="128" text-anchor="middle" font-size="9" font-style="italic">Xem Fair Value, 4 trụ</text>
  <text x="237" y="143" text-anchor="middle" font-size="9" font-style="italic">cột sức khỏe &amp; lý do</text>

  <line x1="301" y1="108" x2="318" y2="108" stroke="#000000" stroke-width="1.2"/>
  <polygon points="318,104 326,108 318,112" fill="#000000"/>

  <rect x="326" y="50" width="128" height="115" fill="#f7f7f7" stroke="#000000"/>
  <text x="390" y="70" text-anchor="middle" font-size="10.5" font-weight="bold">BƯỚC 3: CANH ĐIỂM</text>
  <text x="390" y="92" text-anchor="middle" font-size="9.5">Tab Tín hiệu Kỹ thuật</text>
  <text x="390" y="107" text-anchor="middle" font-size="9.5">(5-EMA + MACD)</text>
  <text x="390" y="128" text-anchor="middle" font-size="9" font-style="italic">Xác nhận điểm vào,</text>
  <text x="390" y="143" text-anchor="middle" font-size="9" font-style="italic">SL/TP &amp; soi lệnh</text>

  <line x1="454" y1="108" x2="471" y2="108" stroke="#000000" stroke-width="1.2"/>
  <polygon points="471,104 479,108 471,112" fill="#000000"/>

  <rect x="479" y="50" width="128" height="115" fill="#f7f7f7" stroke="#000000"/>
  <text x="543" y="70" text-anchor="middle" font-size="10.5" font-weight="bold">BƯỚC 4: LẬP KẾ HOẠCH</text>
  <text x="543" y="92" text-anchor="middle" font-size="9.5">Tính khối lượng CP,</text>
  <text x="543" y="107" text-anchor="middle" font-size="9.5">SL ATR(14) &amp; R:R</text>
  <text x="543" y="128" text-anchor="middle" font-size="9" font-style="italic">Hoặc Phân bổ tự động</text>
  <text x="543" y="143" text-anchor="middle" font-size="9" font-style="italic">từ 2 triệu đồng</text>

  <line x1="607" y1="108" x2="624" y2="108" stroke="#000000" stroke-width="1.2"/>
  <polygon points="624,104 632,108 624,112" fill="#000000"/>

  <rect x="632" y="50" width="110" height="115" fill="#f7f7f7" stroke="#000000"/>
  <text x="687" y="70" text-anchor="middle" font-size="10.5" font-weight="bold">BƯỚC 5: GIÁM SÁT</text>
  <text x="687" y="92" text-anchor="middle" font-size="9.5">Lưu Danh mục &amp;</text>
  <text x="687" y="107" text-anchor="middle" font-size="9.5">Watchlist</text>
  <text x="687" y="128" text-anchor="middle" font-size="9" font-style="italic">Theo dõi lỗ/lãi &amp;</text>
  <text x="687" y="143" text-anchor="middle" font-size="9" font-style="italic">khoảng cách SL</text>
</svg>
"""


SVG_DATA_PIPELINE = """
<svg viewBox="0 0 760 220" xmlns="http://www.w3.org/2000/svg" font-family="Liberation Serif, Noto Serif, serif">
  <rect x="5" y="5" width="750" height="210" fill="#ffffff" stroke="#000000"/>
  <text x="380" y="28" text-anchor="middle" font-size="12.5" font-weight="bold">QUY TRÌNH TIỀN XỬ LÝ DỮ LIỆU VÀ CHỐNG RÒ RỈ (DATA LEAKAGE PREVENTION)</text>

  <rect x="20" y="48" width="145" height="62" fill="#f7f7f7" stroke="#000000"/>
  <text x="92" y="70" text-anchor="middle" font-size="10" font-weight="bold">1. Giá OHLCV Ngày</text>
  <text x="92" y="88" text-anchor="middle" font-size="9">DNSE / VNDIRECT</text>
  <text x="92" y="102" text-anchor="middle" font-size="8.5">(Giá điều chỉnh cổ tức)</text>

  <rect x="20" y="128" width="145" height="62" fill="#f7f7f7" stroke="#000000"/>
  <text x="92" y="150" text-anchor="middle" font-size="10" font-weight="bold">2. BCTC Quý (VAS)</text>
  <text x="92" y="168" text-anchor="middle" font-size="9">Vietcap IQ API</text>
  <text x="92" y="182" text-anchor="middle" font-size="8.5">(+45 ngày công bố)</text>

  <line x1="165" y1="79" x2="205" y2="112" stroke="#000000" stroke-width="1.2"/>
  <line x1="165" y1="159" x2="205" y2="126" stroke="#000000" stroke-width="1.2"/>
  <polygon points="202,114 210,119 202,124" fill="#000000"/>

  <rect x="210" y="65" width="155" height="108" fill="#ffffff" stroke="#000000"/>
  <text x="287" y="88" text-anchor="middle" font-size="10" font-weight="bold">3. Ghép lùi &amp; Làm sạch</text>
  <text x="287" y="108" text-anchor="middle" font-size="9">merge_asof(backward)</text>
  <text x="287" y="125" text-anchor="middle" font-size="9">Split-Adj EPS / BVPS</text>
  <text x="287" y="142" text-anchor="middle" font-size="9">Winsorize IQR 1%–99%</text>
  <text x="287" y="159" text-anchor="middle" font-size="9">Khử NaN &amp; Trùng lặp</text>

  <line x1="365" y1="119" x2="395" y2="119" stroke="#000000" stroke-width="1.2"/>
  <polygon points="395,115 403,119 395,123" fill="#000000"/>

  <rect x="403" y="65" width="155" height="108" fill="#ffffff" stroke="#000000"/>
  <text x="480" y="88" text-anchor="middle" font-size="10" font-weight="bold">4. Tạo đặc trưng (FE)</text>
  <text x="480" y="108" text-anchor="middle" font-size="9">Lag_1, Lag_2, MA5, MA20</text>
  <text x="480" y="125" text-anchor="middle" font-size="9">High-Low, Return, ATR14</text>
  <text x="480" y="142" text-anchor="middle" font-size="9">Log(Vốn hóa), ROE ngành</text>
  <text x="480" y="159" text-anchor="middle" font-size="9">(Độ trễ nghiêm ngặt t-1)</text>

  <line x1="558" y1="119" x2="588" y2="119" stroke="#000000" stroke-width="1.2"/>
  <polygon points="588,115 596,119 588,123" fill="#000000"/>

  <rect x="596" y="55" width="144" height="128" fill="#f7f7f7" stroke="#000000"/>
  <text x="668" y="76" text-anchor="middle" font-size="10" font-weight="bold">5. Chia theo thời gian</text>
  <rect x="608" y="86" width="120" height="24" fill="#ffffff" stroke="#000000"/>
  <text x="668" y="102" text-anchor="middle" font-size="8.8">Train: 02/21 – 12/24</text>
  <rect x="608" y="116" width="120" height="24" fill="#ffffff" stroke="#000000"/>
  <text x="668" y="132" text-anchor="middle" font-size="8.8">Test: 01/25 – 10/26</text>
  <rect x="608" y="146" width="120" height="24" fill="#ffffff" stroke="#000000"/>
  <text x="668" y="162" text-anchor="middle" font-size="8.8">Live: 20 phiên cuối</text>
</svg>
"""


SVG_TA_STRATEGY_FLOW = """
<svg viewBox="0 0 760 215" xmlns="http://www.w3.org/2000/svg" font-family="Liberation Serif, Noto Serif, serif">
  <rect x="5" y="5" width="750" height="205" fill="#ffffff" stroke="#000000"/>
  <text x="380" y="28" text-anchor="middle" font-size="12.5" font-weight="bold">LUỒNG XỬ LÝ MODULE GỢI Ý GIAO DỊCH KỸ THUẬT (5-EMA + MACD &amp; QUẢN TRỊ VỐN)</text>

  <rect x="20" y="55" width="130" height="120" fill="#f7f7f7" stroke="#000000"/>
  <text x="85" y="76" text-anchor="middle" font-size="10" font-weight="bold">TẦNG 1: NẠP OHLCV</text>
  <text x="85" y="98" text-anchor="middle" font-size="9">API HOSE hoặc</text>
  <text x="85" y="113" text-anchor="middle" font-size="9">File .CSV / .JSON</text>
  <text x="85" y="134" text-anchor="middle" font-size="8.5">Lọc NaN · Sort cũ&rarr;mới</text>
  <text x="85" y="150" text-anchor="middle" font-size="8.5">Kiểm tra &ge; 200 nến</text>

  <line x1="150" y1="115" x2="175" y2="115" stroke="#000000" stroke-width="1.2"/>
  <polygon points="175,111 183,115 175,119" fill="#000000"/>

  <rect x="183" y="55" width="145" height="120" fill="#ffffff" stroke="#000000"/>
  <text x="255" y="76" text-anchor="middle" font-size="10" font-weight="bold">TẦNG 2: CHỈ BÁO</text>
  <text x="255" y="98" text-anchor="middle" font-size="9">5 đường EMA:</text>
  <text x="255" y="113" text-anchor="middle" font-size="9">10, 20, 50, 100, 200</text>
  <text x="255" y="134" text-anchor="middle" font-size="9">MACD (12, 26, 9)</text>
  <text x="255" y="150" text-anchor="middle" font-size="9">ATR (14) Wilder</text>

  <line x1="328" y1="115" x2="353" y2="115" stroke="#000000" stroke-width="1.2"/>
  <polygon points="353,111 361,115 353,119" fill="#000000"/>

  <rect x="361" y="55" width="175" height="120" fill="#ffffff" stroke="#000000"/>
  <text x="448" y="76" text-anchor="middle" font-size="10" font-weight="bold">TẦNG 3: QUÉT 3 ĐIỀU KIỆN</text>
  <text x="448" y="98" text-anchor="middle" font-size="9">1. Close trên/dưới 5 EMA</text>
  <text x="448" y="116" text-anchor="middle" font-size="9">2. Cắt &amp; Dốc EMA 10/20/50</text>
  <text x="448" y="134" text-anchor="middle" font-size="9">3. MACD đảo chiều xu hướng</text>
  <text x="448" y="156" text-anchor="middle" font-size="8.8" font-style="italic">&rarr; Xác nhận BUY / SELL</text>

  <line x1="536" y1="115" x2="561" y2="115" stroke="#000000" stroke-width="1.2"/>
  <polygon points="561,111 569,115 561,119" fill="#000000"/>

  <rect x="569" y="55" width="171" height="120" fill="#f7f7f7" stroke="#000000"/>
  <text x="654" y="76" text-anchor="middle" font-size="10" font-weight="bold">TẦNG 4: QUẢN TRỊ VỐN</text>
  <text x="654" y="98" text-anchor="middle" font-size="9">Entry = Close nến tín hiệu</text>
  <text x="654" y="114" text-anchor="middle" font-size="9">SL: EMA50 / ATR / Swing</text>
  <text x="654" y="130" text-anchor="middle" font-size="9">TP: tự động R:R &ge; 1:2</text>
  <text x="654" y="148" text-anchor="middle" font-size="8.8" font-weight="bold">KL = (Vốn &times; %RR) / |E&minus;SL|</text>
  <text x="654" y="164" text-anchor="middle" font-size="8.5">(Chống chia 0 · Lô 100 CP)</text>
</svg>
"""

