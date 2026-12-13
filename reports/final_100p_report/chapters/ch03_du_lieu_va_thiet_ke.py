"""Chương 3: Thu thập Dữ liệu, Kiến trúc Hệ thống và Luồng Trải nghiệm Người dùng."""

from __future__ import annotations

from pathlib import Path
import pandas as pd

from reports.final_100p_report.chapters.ch03_ux_screens_deep import render_ch03_ux_deep
from reports.final_100p_report.styles import (
    SVG_DATA_PIPELINE,
    SVG_SYSTEM_ARCHITECTURE,
    SVG_TA_STRATEGY_FLOW,
    SVG_USER_JOURNEY,
)

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent.parent

# Human-readable Vietnamese descriptions for the 45 columns in hose_banks_clean.csv
COL_DESCRIPTIONS = {
    "date": ("Ngày giao dịch", "Định danh thời gian"),
    "symbol": ("Mã cổ phiếu ngân hàng trên sàn HOSE (18 mã)", "Định danh"),
    "open": ("Giá mở cửa điều chỉnh (VND)", "OHLCV gốc"),
    "high": ("Giá cao nhất phiên điều chỉnh (VND)", "OHLCV gốc"),
    "low": ("Giá thấp nhất phiên điều chỉnh (VND)", "OHLCV gốc"),
    "close": ("Thị giá đóng cửa điều chỉnh (VND) — Biến mục tiêu y", "Biến mục tiêu (y)"),
    "volume": ("Khối lượng khớp lệnh trong phiên (cổ phiếu)", "OHLCV gốc"),
    "bank_name": ("Tên thương mại đầy đủ của ngân hàng", "Thông tin chung"),
    "bank_group": ("Phân nhóm ngân hàng (Quốc doanh / TMCP lớn / TMCP vừa)", "Thông tin chung"),
    "year": ("Năm của kỳ Báo cáo tài chính đang áp dụng", "BCTC Quý"),
    "quarter": ("Quý của Báo cáo tài chính đang áp dụng (1–4)", "BCTC Quý"),
    "report_date": ("Ngày kết thúc kỳ kế toán quý", "BCTC Quý"),
    "effective_date": ("Ngày hiệu lực công bố BCTC (report_date + 45 ngày)", "Chống rò rỉ dữ liệu"),
    "eps": ("Thu nhập trên mỗi cổ phiếu 4 quý gần nhất, đã điều chỉnh chia tách (VND)", "Đầu vào Cơ bản (X)"),
    "bvps": ("Giá trị sổ sách trên mỗi cổ phiếu, đã điều chỉnh chia tách (VND)", "Đầu vào Cơ bản (X)"),
    "roe_pct": ("Tỷ suất sinh lời trên vốn chủ sở hữu (%)", "Đầu vào Cơ bản (X)"),
    "roa_pct": ("Tỷ suất sinh lời trên tổng tài sản (%)", "Đầu vào Cơ bản (X)"),
    "nim_pct": ("Biên lãi thuần — Net Interest Margin (%)", "Đầu vào Cơ bản (X)"),
    "cir_pct": ("Tỷ lệ chi phí hoạt động trên thu nhập (%)", "Đầu vào Cơ bản (X)"),
    "market_cap_bn": ("Quy mô vốn hóa thị trường (Tỷ VND)", "Đầu vào Cơ bản (X)"),
    "profit_growth_pct": ("Tốc độ tăng trưởng lợi nhuận 4 quý so với cùng kỳ (%)", "Đầu vào Cơ bản (X)"),
    "pe_ratio": ("Hệ số giá trên thu nhập (Close / EPS)", "Chỉ số tham khảo"),
    "pb_ratio": ("Hệ số giá trên giá trị sổ sách (Close / BVPS)", "Chỉ số tham khảo"),
    "log_market_cap": ("Logarit tự nhiên của vốn hóa thị trường", "Đầu vào Cơ bản (X)"),
    "roe_vs_sector": ("Chênh lệch ROE của ngân hàng so với trung vị toàn ngành (%)", "Đặc trưng mới (FE)"),
    "lag_1": ("Giá đóng cửa phiên liền trước (t − 1)", "Đặc trưng kỹ thuật"),
    "lag_2": ("Giá đóng cửa 2 phiên trước (t − 2)", "Đặc trưng kỹ thuật"),
    "ma5": ("Đường trung bình trượt 5 phiên (tính từ t − 1)", "Đặc trưng kỹ thuật"),
    "ma20": ("Đường trung bình trượt 20 phiên (tính từ t − 1)", "Đặc trưng kỹ thuật"),
    "prev_price_range": ("Biên độ dao động trong ngày phiên trước (High − Low)", "Đặc trưng kỹ thuật"),
    "prev_return_pct": ("Tỷ suất sinh lời phiên trước (%)", "Đặc trưng kỹ thuật"),
    "atr_14": ("Biên độ biến động thực trung bình 14 phiên — dùng tính Stop Loss", "Quản trị rủi ro"),
    "atr_pct": ("Tỷ lệ ATR(14) so với thị giá đóng cửa (%)", "Quản trị rủi ro"),
    "volatility_20d_pct": ("Độ biến động giá quy năm dựa trên 20 phiên gần nhất (%)", "Quản trị rủi ro"),
    "volume_ma5_ratio": ("Tỷ lệ khối lượng phiên trước so với trung bình 5 phiên", "Đặc trưng kỹ thuật"),
    "vnindex_close": ("Điểm số đóng cửa chỉ số VN-Index cùng ngày", "Đối chiếu thị trường"),
    "vnindex_return_pct": ("Tỷ suất sinh lời ngày của VN-Index (%)", "Đối chiếu thị trường"),
    "split": ("Nhãn chia tập thời gian (train / test / live_20d)", "Phân chia dữ liệu"),
}


def _build_data_dictionary_rows() -> str:
    clean_csv = PROJECT_ROOT / "data" / "processed" / "hose_banks_clean.csv"
    df = pd.read_csv(clean_csv, nrows=5)
    rows = []
    for idx, col in enumerate(df.columns, 1):
        dtype = str(df[col].dtype)
        desc, role = COL_DESCRIPTIONS.get(col, (f"Chỉ tiêu tài chính / dẫn xuất ({col})", "Thuộc tính bổ trợ"))
        rows.append(
            f"<tr>"
            f"<td class='center'>{idx}</td>"
            f"<td><code>{col}</code></td>"
            f"<td class='center'>{dtype}</td>"
            f"<td>{role}</td>"
            f"<td>{desc}</td>"
            f"</tr>"
        )
    return "\n".join(rows)


def render_ch03() -> str:
    dict_rows = _build_data_dictionary_rows()
    return f"""
<section class="chapter page-break" id="ch3">
  <h1 class="chapter-title" id="sec-3" data-toc="1" data-title="CHƯƠNG 3: THU THẬP DỮ LIỆU, KIẾN TRÚC HỆ THỐNG VÀ LUỒNG NGƯỜI DÙNG">
    CHƯƠNG 3: THU THẬP DỮ LIỆU, KIẾN TRÚC HỆ THỐNG VÀ LUỒNG NGƯỜI DÙNG
  </h1>

  <h2 id="sec-3-1" data-toc="2" data-title="3.1. Kiến trúc tổng thể 4 tầng của hệ thống HappiiValue v2">
    3.1. Kiến trúc tổng thể 4 tầng của hệ thống HappiiValue v2
  </h2>
  <p>
    Hệ thống HappiiValue v2 được thiết kế theo kiến trúc tách tầng rõ ràng (<em>Layered Architecture</em>), cho phép tách biệt
    hoàn toàn phần nghiên cứu học máy (Jupyter Notebooks &amp; kịch bản huấn luyện ngoại tuyến) với phần vận hành phục vụ người
    dùng cuối (FastAPI + React). Nhờ đó, mô hình sau khi huấn luyện chỉ cần lưu ra file <code>.pkl</code> bằng thư viện
    <code>joblib</code> một lần duy nhất; khi người dùng mở trang web, máy chủ chỉ cần nạp mô hình đã huấn luyện và trả kết quả
    định giá gần như tức thì (dưới 0.1 giây).
  </p>

  <div class="figure-block" id="fig-3-1" data-lof="Hình 3.1: Sơ đồ kiến trúc tổng thể 4 tầng của hệ thống HappiiValue v2">
    {SVG_SYSTEM_ARCHITECTURE}
    <div class="figure-caption">Hình 3.1: Sơ đồ kiến trúc tổng thể 4 tầng của hệ thống HappiiValue v2.</div>
  </div>

  <h2 id="sec-3-2" data-toc="2" data-title="3.2. Nguồn dữ liệu thực tế miễn phí và cơ chế đảm bảo minh bạch">
    3.2. Nguồn dữ liệu thực tế miễn phí và cơ chế đảm bảo minh bạch
  </h2>
  <p>
    Một thách thức thực tế khi thực hiện dự án dữ liệu chứng khoán Việt Nam là nhiều thư viện phổ biến (chẳng hạn phiên bản mới
    của <code>vnstock</code>) yêu cầu đăng ký khóa API trả phí hoặc bị chặn bởi lớp bảo vệ chống bot. Nhóm đã chủ động khảo sát
    và tích hợp trực tiếp các cổng dữ liệu công khai, miễn phí 100% và ổn định cao của các tổ chức tài chính uy tín tại Việt Nam:
  </p>
  <ul>
    <li><strong>Dữ liệu giá giao dịch lịch sử theo ngày (OHLCV):</strong> Trích xuất trực tiếp từ <strong>DNSE EntradeX Chart API</strong>
      (có cơ chế tự động chuyển sang nguồn dự phòng <strong>VNDIRECT dchart API</strong> khi cần). Dữ liệu đã được điều chỉnh theo
      cổ tức tiền mặt và chia tách cổ phiếu, bao phủ giai đoạn từ ngày 01/01/2021 đến tháng 11/2026 (và cập nhật trực tuyến tới phiên gần nhất).</li>
    <li><strong>Dữ liệu Báo cáo tài chính &amp; chỉ số quý:</strong> Trích xuất từ <strong>Vietcap IQ Insight API</strong> — nguồn dữ liệu
      báo cáo tài chính chuẩn Tổ chức tín dụng Việt Nam (VAS), cung cấp đầy đủ lợi nhuận sau thuế, vốn chủ sở hữu, tổng tài sản,
      EPS, BVPS, ROE, ROA, NIM và CIR theo từng quý.</li>
    <li><strong>Dữ liệu tĩnh bổ trợ (cho Module Kỹ thuật):</strong> Hỗ trợ người dùng tải lên trực tiếp file <code>.csv</code> hoặc
      <code>.json</code> chuẩn OHLCV bất kỳ để kiểm chứng bộ lọc 5-EMA + MACD mà không phụ thuộc kết nối mạng.</li>
  </ul>
  <p>
    Để giải quyết băn khoăn của khách hàng về độ tin cậy dữ liệu, ứng dụng thiết kế riêng hộp thoại <strong>"Nguồn HOSE · Minh bạch"</strong>
    ở góc dưới thanh điều hướng: công khai rõ nguồn gốc API, ngày chốt dữ liệu gần nhất, số lượng phiên lịch sử, kỳ BCTC đang áp dụng
    và cung cấp nút <strong>"Cập nhật Live mới nhất từ sàn HOSE"</strong> (tự động tải phiên mới, chạy lại tiền xử lý và chấm điểm toàn bộ
    hệ thống trong khoảng 15 giây) cùng nút <strong>"Khôi phục mốc báo cáo"</strong> để thuận tiện đối chiếu khi chấm điểm.
  </p>

  <h2 id="sec-3-3" data-toc="2" data-title="3.3. Quy trình tiền xử lý dữ liệu và 3 kỹ thuật chống rò rỉ dữ liệu">
    3.3. Quy trình tiền xử lý dữ liệu và 3 kỹ thuật chống rò rỉ dữ liệu
  </h2>
  <p>
    Trong bài toán tài chính chuỗi thời gian, sai lầm nghiêm trọng nhất làm kết quả mô hình "đẹp giả tạo" trên giấy nhưng thất bại
    ngoài đời là <strong>rò rỉ dữ liệu tương lai (Data Leakage)</strong>. Nhóm áp dụng đồng thời 3 lớp bảo vệ chặt chẽ trong
    <code>src/preprocessing.py</code>:
  </p>
  <ol>
    <li><strong>Áp dụng độ trễ công bố Báo cáo tài chính 45 ngày:</strong> Báo cáo tài chính Quý 1 kết thúc ngày 31/03 nhưng ngoài
      thực tế phải tới cuối tháng 4 hoặc đầu tháng 5 mới được công bố rộng rãi. Nhóm cộng thêm <strong>45 ngày</strong> vào ngày kết
      thúc kỳ kế toán để tạo cột <code>effective_date</code> rồi ghép với bảng giá ngày bằng phép nối lùi
      <code>pd.merge_asof(..., direction='backward')</code>. Nhờ đó, tại mọi ngày giao dịch, mô hình chỉ được phép sử dụng đúng báo cáo
      tài chính mà nhà đầu tư ngoài đời thực sự đã nhìn thấy.</li>
    <li><strong>Đồng nhất chia tách cổ phiếu (Split-Adjusted Fundamentals):</strong> Các ngân hàng Việt Nam thường xuyên chia cổ tức
      bằng cổ phiếu tỷ lệ 15%–35%/năm khiến số lượng cổ phiếu lưu hành tăng nhanh qua các năm. Nếu lấy thị giá đã điều chỉnh chia cho
      EPS/BVPS chưa điều chỉnh sẽ tạo ra sai lệch nghiêm trọng. Nhóm quy đổi đồng nhất EPS và BVPS về cùng cơ sở số lượng cổ phiếu lưu
      hành hiện tại để đồng bộ hoàn toàn với chuỗi giá điều chỉnh.</li>
    <li><strong>Xử lý ngoại lai an toàn &amp; đóng gói <code>Pipeline</code> theo trình tự thời gian:</strong> Phát hiện ngoại lai bằng
      quy tắc <strong>IQR</strong> và cắt ngọn nhẹ (<em>Winsorization</em>) ở ngưỡng phân vị 1%–99% (giữ nguyên số lượng mẫu lịch sử thay vì
      xóa bỏ dòng dữ liệu). Tập dữ liệu sạch được chia nghiêm ngặt theo trình tự thời gian: <strong>Train</strong> (<code>02/2021 – 12/2024</code>),
      <strong>Test</strong> (<code>01/2025 – 10/2026</code>) và <strong>20 phiên cuối</strong> dành riêng cho kiểm thử thực tế Lab 8. Mọi bước
      điền khuyết (<code>SimpleImputer</code>) và chuẩn hóa (<code>StandardScaler</code>) đều nằm bên trong <code>Pipeline</code> nên chỉ học
      tham số trên tập Train.</li>
  </ol>

  <div class="figure-block" id="fig-3-2" data-lof="Hình 3.2: Sơ đồ quy trình tiền xử lý dữ liệu và 3 lớp chống rò rỉ dữ liệu tương lai">
    {SVG_DATA_PIPELINE}
    <div class="figure-caption">Hình 3.2: Sơ đồ quy trình tiền xử lý dữ liệu và 3 lớp chống rò rỉ dữ liệu tương lai.</div>
  </div>

  <div class="figure-block" id="fig-3-3" data-lof="Hình 3.3: Sơ đồ luồng xử lý 4 tầng của Module Phân tích Kỹ thuật 5-EMA + MACD">
    {SVG_TA_STRATEGY_FLOW}
    <div class="figure-caption">Hình 3.3: Sơ đồ luồng xử lý 4 tầng của Module Phân tích Kỹ thuật 5-EMA + MACD.</div>
  </div>

  <h2 id="sec-3-4" data-toc="2" data-title="3.4. Từ điển dữ liệu chi tiết tập dữ liệu sạch">
    3.4. Từ điển dữ liệu chi tiết tập dữ liệu sạch
  </h2>
  <p>
    Sau khi hợp nhất và tạo đặc trưng, tập dữ liệu sạch <code>data/processed/hose_banks_clean.csv</code> chứa hơn 25.800 dòng
    (gần 6 năm giao dịch của 18 ngân hàng HOSE) với đầy đủ các nhóm thuộc tính như mô tả chi tiết trong Bảng 3.1.
  </p>

  <div class="table-caption" id="tbl-3-1" data-lot="Bảng 3.1: Từ điển dữ liệu chi tiết các cột trong tập hose_banks_clean.csv">
    Bảng 3.1: Từ điển dữ liệu chi tiết các cột trong tập <code>hose_banks_clean.csv</code>
  </div>
  <table class="std-table compact">
    <thead>
      <tr>
        <th style="width: 6%;">STT</th>
        <th style="width: 22%;">Tên thuộc tính</th>
        <th style="width: 11%;">Kiểu</th>
        <th style="width: 19%;">Vai trò</th>
        <th style="width: 42%;">Ý nghĩa kinh tế / kỹ thuật</th>
      </tr>
    </thead>
    <tbody>
      {dict_rows}
    </tbody>
  </table>

  <h2 id="sec-3-5" data-toc="2" data-title="3.5. Thiết kế trải nghiệm người dùng (UX/UI) hướng quyết định">
    3.5. Thiết kế trải nghiệm người dùng (UX/UI) hướng quyết định
  </h2>
  <p>
    Một nguyên tắc thiết kế xuyên suốt khi xây dựng Web App HappiiValue v2 là <strong>"Tách biệt hoàn toàn giao diện người dùng cuối với
    tài liệu nghiên cứu học máy"</strong>. Người dùng bình thường tìm đến ứng dụng không muốn nhìn thấy ma trận nhầm lẫn, biểu đồ Histogram,
    Boxplot, Heatmap tương quan hay bảng siêu tham số <code>n_estimators</code>, <code>max_depth</code>. Toàn bộ nội dung nghiên cứu đó
    thuộc về Jupyter Notebook và Báo cáo học thuật; còn trên Web App, mọi thành phần đều hướng thẳng tới quyết định đầu tư.
  </p>

  <div class="figure-block" id="fig-3-4" data-lof="Hình 3.4: Hành trình ra quyết định 5 bước của người dùng trên HappiiValue v2">
    {SVG_USER_JOURNEY}
    <div class="figure-caption">Hình 3.4: Hành trình ra quyết định 5 bước của người dùng trên HappiiValue v2.</div>
  </div>

  <h3>3.5.1. Đánh giá 3 phương án bố cục UX và lý do chọn Phương án A (Sidebar + Quick Drawer + Ctrl+K)</h3>
  <p>
    Trước khi lập trình giao diện React, nhóm đã thiết kế thử nghiệm 3 phương án luồng điều hướng (<em>Interactive UX Prototypes</em>) và đánh giá
    trực tiếp trên góc nhìn người dùng thực tế như trình bày trong Bảng 3.2.
  </p>
  <div class="table-caption" id="tbl-3-2" data-lot="Bảng 3.2: Đối chiếu 3 phương án thiết kế luồng giao diện và lý do lựa chọn Phương án A">
    Bảng 3.2: Đối chiếu 3 phương án thiết kế luồng giao diện và lý do lựa chọn Phương án A
  </div>
  <table class="std-table compact">
    <thead>
      <tr>
        <th style="width: 22%;">Phương án thiết kế</th>
        <th style="width: 34%;">Ưu điểm</th>
        <th style="width: 28%;">Nhược điểm</th>
        <th style="width: 16%;">Quyết định</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Phương án A (Được chọn):</strong> Sidebar trái + Ngăn xem nhanh (Quick Drawer) + Tìm nhanh <code>Ctrl+K</code></td>
        <td>Chuyển mục nhanh trong 1 cú nhấp; xem nhanh chi tiết mã mà <strong>không mất bộ lọc hay vị trí cuộn trang</strong>; giống chuẩn các nền tảng Fintech hiện đại.</td>
        <td>Cần tối ưu thanh điều hướng gọn trên màn hình điện thoại nhỏ.</td>
        <td class="center"><strong>Lựa chọn chính thức</strong></td>
      </tr>
      <tr>
        <td><strong>Phương án B:</strong> Thanh điều hướng ngang trên cùng + chuyển trang toàn phần</td>
        <td>Bố cục quen thuộc với các trang tin tức truyền thống.</td>
        <td>Mỗi lần bấm xem 1 mã rồi quay lại đều bị mất vị trí cuộn trang và tốn nhiều thao tác.</td>
        <td class="center">Loại</td>
      </tr>
      <tr>
        <td><strong>Phương án C:</strong> Một trang dài cuộn liên tục (Single-Page Dashboard)</td>
        <td>Không cần chuyển tab.</td>
        <td>Quá tải thông tin khi có tới 7 nhóm chức năng (Định giá, Danh mục, Kỹ thuật, Backtest...).</td>
        <td class="center">Loại</td>
      </tr>
    </tbody>
  </table>

  <h3>3.5.2. Nguyên tắc trình bày minh bạch và kiểm soát trạng thái giao diện</h3>
  <p>
    Mọi thành phần giao diện trên HappiiValue v2 tuân thủ 5 nguyên tắc trải nghiệm cốt lõi: (1) <strong>Phân cấp thị giác rõ ràng</strong>
    (con số quan trọng như Thị giá, Giá trị hợp lý, Upside và Stop Loss luôn nổi bật nhất); (2) <strong>Trạng thái rỗng hữu ích (Useful Empty States)</strong>
    — ví dụ khi người dùng mới chưa nhập danh mục hay Watchlist, hệ thống gợi ý nút <em>"Dùng thử danh mục mẫu 3 mã"</em> hoặc <em>"Thêm Top 3 mã hấp dẫn"</em>
    thay vì để màn hình trống; (3) <strong>Trạng thái tải và báo lỗi rõ ràng</strong> bằng tiếng Việt thân thiện; (4) <strong>Chỉ báo độ tươi mới dữ liệu</strong>
    luôn hiển thị ở thanh bên trái; và (5) <strong>Không che giấu sự bất định</strong> (luôn công khai biên độ ước lượng &plusmn;16% và tuyên bố không đặt lệnh).
  </p>

  <h3>3.5.3. Cấu trúc 7 màn hình chức năng chính trên Web App</h3>
  <div class="table-caption" id="tbl-3-3" data-lot="Bảng 3.3: Phân rã 7 màn hình chức năng và mục đích phục vụ người dùng">
    Bảng 3.3: Phân rã 7 màn hình chức năng và mục đích phục vụ người dùng
  </div>
  <table class="std-table">
    <thead>
      <tr>
        <th style="width: 20%;">Màn hình (Tab)</th>
        <th style="width: 38%;">Chức năng cốt lõi</th>
        <th style="width: 42%;">Giá trị thực tế cho người dùng</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>1. Tổng quan (Dashboard)</strong></td>
        <td>Chỉ số tổng quan ngành ngân hàng, Top cổ phiếu định giá hấp dẫn, Top cổ phiếu rủi ro cao (tách bạch không trùng mã), Biến động 5 phiên và Bản đồ Cơ hội (Rẻ vs An toàn).</td>
        <td>Nắm toàn cảnh sức khỏe và cơ hội của cả ngành ngân hàng chỉ trong 10 giây đầu tiên mở app.</td>
      </tr>
      <tr>
        <td><strong>2. Khám phá (Stock Discovery)</strong></td>
        <td>Tìm kiếm &amp; lọc đa tiêu chí (Mã, Định giá, Xu hướng, Mức rủi ro), gắn sao Watchlist, So sánh trực tiếp 2–4 ngân hàng cạnh nhau và thêm mã ngân hàng mới.</td>
        <td>Thu hẹp nhanh từ 18+ ngân hàng xuống 2–3 ứng viên phù hợp nhất với khẩu vị cá nhân.</td>
      </tr>
      <tr>
        <td><strong>3. Chi tiết cổ phiếu &amp; Công cụ Rủi ro</strong></td>
        <td>Biểu đồ Giá + Vùng mua tham chiếu + Fair Value + Stop Loss; Chấm điểm Sức khỏe Tài chính 4 trụ cột (/100); Công cụ Tính Kế hoạch &amp; Rủi ro; Chất lượng dữ liệu.</td>
        <td>Hiểu rõ vì sao cổ phiếu rẻ/đắt, nhập số vốn &amp; giá mua để nhận ngay mức SL, TP, R:R và số lượng lô 100 CP.</td>
      </tr>
      <tr>
        <td><strong>4. Danh mục (Portfolio)</strong></td>
        <td>Gồm 2 phân hệ: (a) Quản lý Holdings đang nắm giữ (Lãi/Lỗ, Khoảng cách tới SL, Rủi ro tập trung, có nút "Danh mục mẫu 3 mã"); (b) Gợi ý phân bổ tự động từ 2 triệu đồng.</td>
        <td>Giúp cả người vốn nhỏ (từ 2 triệu) lẫn người đã có danh mục kiểm soát được rủi ro tập trung và kỷ luật cắt lỗ.</td>
      </tr>
      <tr>
        <td><strong>5. Theo dõi (Watchlist)</strong></td>
        <td>Danh sách các mã quan tâm kèm biến động giá 5 phiên, thay đổi định giá và hệ thống cảnh báo hành động cụ thể.</td>
        <td>Theo dõi sát các mã chưa tới điểm mua đẹp để kịp thời giải ngân khi vào vùng chiết khấu an toàn.</td>
      </tr>
      <tr>
        <td><strong>6. Tín hiệu Kỹ thuật (5-EMA + MACD)</strong></td>
        <td>Nạp dữ liệu từ API HOSE hoặc file <code>.csv</code>/<code>.json</code>; tự tính 5 EMA &amp; MACD; quét 3 điều kiện MUA/BÁN; biểu đồ có kéo chuột phóng to &amp; soi lệnh; bảng kế hoạch Entry/SL/TP/Khối lượng &amp; xuất CSV.</td>
        <td>Hỗ trợ chọn đúng thời điểm bấm nút mua/thoát lệnh và quản trị vốn cứng theo tỷ lệ % rủi ro trên mỗi lệnh.</td>
      </tr>
      <tr>
        <td><strong>7. Kiểm chứng &amp; Mô hình AI</strong></td>
        <td>(a) Backtest Walk-Forward tùy chỉnh vốn/ngày/ngưỡng; (b) Giải thích dễ hiểu 5 mô hình ML, độ chính xác (%) và lý do chọn Ridge L2.</td>
        <td>Xây dựng niềm tin minh bạch bằng con số kiểm chứng thực tế thay vì "hộp đen" thiếu giải thích.</td>
      </tr>
    </tbody>
  </table>

  <h2 id="sec-3-6" data-toc="2" data-title="3.6. Đặc tả các ca sử dụng chính (Use Case Specifications)">
    3.6. Đặc tả các ca sử dụng chính (Use Case Specifications)
  </h2>
  <p>
    Để làm rõ luồng tương tác giữa nhà đầu tư và hệ thống, Bảng 3.3 trình bày đặc tả chi tiết 8 ca sử dụng (<em>Use Cases</em>)
    trọng tâm từ bước tìm kiếm cơ hội cho tới bước quản trị danh mục và cập nhật dữ liệu trực tuyến.
  </p>

  <div class="table-caption" id="tbl-3-4" data-lot="Bảng 3.4: Đặc tả 8 ca sử dụng (Use Cases) cốt lõi của ứng dụng HappiiValue v2">
    Bảng 3.4: Đặc tả 8 ca sử dụng (Use Cases) cốt lõi của ứng dụng HappiiValue v2
  </div>
  <table class="std-table compact">
    <thead>
      <tr>
        <th style="width: 8%;">Mã UC</th>
        <th style="width: 19%;">Tên Ca sử dụng</th>
        <th style="width: 22%;">Tiền điều kiện &amp; Đầu vào</th>
        <th style="width: 31%;">Luồng xử lý chính</th>
        <th style="width: 20%;">Kết quả đầu ra</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td class="center"><strong>UC01</strong></td>
        <td>Sàng lọc &amp; Khám phá ngân hàng rẻ</td>
        <td>Người dùng mở tab Khám phá; nhập từ khóa hoặc chọn bộ lọc Định giá / Xu hướng / Rủi ro.</td>
        <td>Hệ thống gọi <code>/api/screener</code>, lọc tức thì danh sách ngân hàng theo tiêu chí, hỗ trợ sắp xếp theo biên an toàn Upside và gắn sao Watchlist.</td>
        <td>Danh sách ngân hàng phù hợp kèm tín hiệu MUA/GIỮ/THẬN TRỌNG.</td>
      </tr>
      <tr>
        <td class="center"><strong>UC02</strong></td>
        <td>Xem chi tiết &amp; Tính kế hoạch rủi ro 1 mã</td>
        <td>Người dùng chọn 1 mã (hoặc dùng <code>Ctrl+K</code>); nhập giá mua dự kiến, số vốn và kiểu cắt lỗ.</td>
        <td>Mở Quick Drawer hoặc toàn trang Chi tiết; gọi <code>/api/stocks/{{sym}}</code> và <code>/api/risk-plan</code> tính SL động ATR(14) hoặc % cố định và lô 100 CP.</td>
        <td>Biểu đồ 4 lớp, điểm Sức khỏe /100, mức SL, TP, R:R và số lượng CP.</td>
      </tr>
      <tr>
        <td class="center"><strong>UC03</strong></td>
        <td>Thêm mã Ngân hàng mới ngoài danh mục</td>
        <td>Người dùng bấm <em>Thêm mã Ngân hàng mới</em> và nhập mã (ví dụ <code>BAB</code>, <code>ABB</code>).</td>
        <td>Backend tải giá + BCTC quý, kiểm tra chỉ tiêu NIM đặc thù ngân hàng (chặn mã khác ngành như FPT), chạy tiền xử lý &amp; định giá bằng mô hình <code>.pkl</code>.</td>
        <td>Mã mới xuất hiện ngay trên toàn bộ màn hình Web App (~4 giây).</td>
      </tr>
      <tr>
        <td class="center"><strong>UC04</strong></td>
        <td>Phân bổ Danh mục tự động từ 2 triệu đồng</td>
        <td>Người dùng mở tab Danh mục → Gợi ý phân bổ; nhập số vốn (&ge; 2 triệu) và khẩu vị rủi ro.</td>
        <td>Gọi <code>/api/portfolio-builder</code> lọc mã định giá rẻ khớp cụm K-Means, dùng thuật toán tham lam đảm bảo tối thiểu 1 lô 100 CP/mã.</td>
        <td>Bảng phân bổ khối lượng, tỷ trọng, cắt lỗ và lãi/lỗ dự kiến.</td>
      </tr>
      <tr>
        <td class="center"><strong>UC05</strong></td>
        <td>Quản lý Holdings &amp; Cảnh báo cắt lỗ</td>
        <td>Người dùng nhập danh mục đang giữ (hoặc bấm <em>Danh mục mẫu 3 mã</em>).</td>
        <td>Lưu vào trình duyệt, gọi <code>/api/portfolio/analyze</code> tính lãi/lỗ tạm tính, khoảng cách tới SL và tỷ trọng từng mã.</td>
        <td>Biểu đồ tròn phân bổ và cảnh báo rủi ro tập trung (&gt; 40%/mã).</td>
      </tr>
      <tr>
        <td class="center"><strong>UC06</strong></td>
        <td>Quét tín hiệu kỹ thuật 5-EMA + MACD</td>
        <td>Người dùng chọn mã HOSE hoặc tải lên file <code>.csv</code>/<code>.json</code>; cấu hình vốn, % rủi ro, R:R.</td>
        <td>Gọi <code>/api/ta-signals/analyze</code> kiểm tra tính hợp lệ OHLCV, tính 5 EMA &amp; MACD, quét 3 điều kiện MUA/BÁN và tính khối lượng theo % rủi ro.</td>
        <td>Biểu đồ 5-EMA + MACD có phóng to/soi lệnh và bảng kế hoạch xuất CSV.</td>
      </tr>
      <tr>
        <td class="center"><strong>UC07</strong></td>
        <td>Kiểm chứng ngược Walk-Forward Backtest</td>
        <td>Người dùng nhập số vốn (&ge; 2tr), khoảng ngày, chế độ SL và ngưỡng mua rẻ (%).</td>
        <td>Chạy mô phỏng tuần tự từng phiên trên <code>/api/backtest</code> với phí mua 0.15%, bán 0.25%, lô 100 CP và quy tắc T+2.5.</td>
        <td>Đường cong tăng trưởng so với Ngành Ngân hàng, VN-Index và Alpha.</td>
      </tr>
      <tr>
        <td class="center"><strong>UC08</strong></td>
        <td>Kiểm tra minh bạch &amp; Cập nhật Live HOSE</td>
        <td>Người dùng bấm thẻ <em>Nguồn HOSE · Minh bạch</em> ở góc dưới Sidebar.</td>
        <td>Hiển thị xuất xứ API và bằng chứng tin cậy; khi bấm <em>Cập nhật Live</em> gọi <code>/api/data/refresh</code> tải phiên mới nhất.</td>
        <td>Cập nhật toàn bộ dữ liệu tới ngày hiện tại hoặc khôi phục mốc báo cáo.</td>
      </tr>
    </tbody>
  </table>

  <h2 id="sec-3-7" data-toc="2" data-title="3.7. Đặc tả giao diện lập trình ứng dụng (RESTful API Backend)">
    3.7. Đặc tả giao diện lập trình ứng dụng (RESTful API Backend)
  </h2>
  <p>
    Tầng máy chủ FastAPI (<code>webapp/backend/main.py</code>) cung cấp 14 điểm cuối API theo chuẩn RESTful JSON, được kiểm tra
    dữ liệu đầu vào tự động bằng thư viện <code>Pydantic</code> và đồng thời phục vụ gói giao diện React đã biên dịch (<code>dist/</code>)
    trên cùng một cổng <code>http://127.0.0.1:8000</code> để người dùng khởi chạy chỉ bằng một câu lệnh <code>./run_app.sh</code>.
  </p>

  <div class="table-caption" id="tbl-3-5" data-lot="Bảng 3.5: Danh sách các API Endpoint chính của hệ thống HappiiValue v2">
    Bảng 3.5: Danh sách các API Endpoint chính của hệ thống HappiiValue v2
  </div>
  <table class="std-table compact">
    <thead>
      <tr>
        <th style="width: 10%;">Phương thức</th>
        <th style="width: 30%;">Đường dẫn Endpoint</th>
        <th style="width: 60%;">Chức năng phục vụ trên hệ thống</th>
      </tr>
    </thead>
    <tbody>
      <tr><td class="center"><code>GET</code></td><td><code>/api/health</code></td><td>Kiểm tra trạng thái hoạt động của máy chủ và mốc dữ liệu mới nhất.</td></tr>
      <tr><td class="center"><code>GET</code></td><td><code>/api/data/status</code></td><td>Trả thông tin minh bạch nguồn dữ liệu, số lượng phiên, số ngân hàng và bằng chứng tin cậy.</td></tr>
      <tr><td class="center"><code>POST</code></td><td><code>/api/data/refresh</code></td><td>Đồng bộ trực tuyến (Live Sync) dữ liệu HOSE mới nhất hoặc khôi phục mốc báo cáo.</td></tr>
      <tr><td class="center"><code>GET</code></td><td><code>/api/dashboard</code></td><td>Tổng hợp KPI toàn ngành, Top Hấp dẫn, Top Rủi ro cao (không trùng mã), Bản đồ Cơ hội.</td></tr>
      <tr><td class="center"><code>GET</code></td><td><code>/api/screener</code></td><td>Danh sách đầy đủ các ngân hàng kèm định giá, xu hướng, rủi ro, sức khỏe tài chính và cảnh báo.</td></tr>
      <tr><td class="center"><code>GET</code></td><td><code>/api/stocks/{{symbol}}</code></td><td>Chi tiết chuyên sâu 1 mã: lịch sử giá &amp; Fair Value, 4 trụ cột sức khỏe, giải thích định giá, chất lượng dữ liệu.</td></tr>
      <tr><td class="center"><code>POST</code></td><td><code>/api/stocks/add</code></td><td>Thêm trực tiếp 1 mã ngân hàng Việt Nam mới (tự kiểm tra chỉ số NIM để chặn mã khác ngành).</td></tr>
      <tr><td class="center"><code>GET</code></td><td><code>/api/compare</code></td><td>So sánh song song 2–4 mã ngân hàng theo giá, Fair Value, Upside, P/B, ROE, NIM, rủi ro.</td></tr>
      <tr><td class="center"><code>POST</code></td><td><code>/api/risk-plan</code></td><td>Tính kế hoạch giao dịch 1 mã: Stop Loss (ATR/cố định), Take Profit, R:R, khối lượng lô 100 CP.</td></tr>
      <tr><td class="center"><code>POST</code></td><td><code>/api/portfolio/analyze</code></td><td>Phân tích danh mục Holdings: lãi/lỗ, khoảng cách tới cắt lỗ, tỷ trọng và cảnh báo rủi ro tập trung.</td></tr>
      <tr><td class="center"><code>POST</code></td><td><code>/api/portfolio-builder</code></td><td>Gợi ý phân bổ danh mục tự động theo số vốn (từ 2 triệu đồng) và khẩu vị rủi ro.</td></tr>
      <tr><td class="center"><code>POST</code></td><td><code>/api/backtest</code></td><td>Chạy mô phỏng Walk-Forward Backtest sát sàn HOSE (phí 0.15%, bán 0.25%, T+2.5).</td></tr>
      <tr><td class="center"><code>POST</code></td><td><code>/api/ta-signals/analyze</code></td><td>Module kỹ thuật 5-EMA + MACD: nhận API HOSE hoặc file CSV/JSON, trả tín hiệu &amp; kế hoạch vốn.</td></tr>
      <tr><td class="center"><code>GET</code></td><td><code>/api/ta-signals/sample/{{fmt}}</code></td><td>Tải nhanh file dữ liệu mẫu chuẩn OHLCV (<code>.csv</code> hoặc <code>.json</code>) để kiểm thử nạp file.</td></tr>
    </tbody>
  </table>
  {render_ch03_ux_deep()}
</section>
"""
