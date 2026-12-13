"""Chương 5: Tài liệu Kiểm thử Hệ thống (Test Plan, 40 Test Cases, Unit Tests & Nhật ký Sửa lỗi)."""

from __future__ import annotations

TEST_CASES = [
    # Nhóm 1: Dữ liệu & Tiền xử lý (TC01 - TC08)
    ("TC01", "Dữ liệu & ETL", "Tải dữ liệu giá OHLCV 18 ngân hàng từ DNSE/VNDIRECT API", "Gọi fetch_ohlcv('CTG', '2021-01-01')", "Trả DataFrame đủ 6 cột chuẩn, >1.400 dòng, không rỗng", "1.480 dòng hợp lệ, sắp xếp tăng dần", "PASS"),
    ("TC02", "Dữ liệu & ETL", "Tải BCTC quý chuẩn tổ chức tín dụng từ Vietcap IQ", "Gọi fetch_quarterly_financials('VCB')", "Có đủ EPS, BVPS, ROE, ROA, NIM, CIR theo quý", "Đủ 20+ quý BCTC sạch, đúng đơn vị", "PASS"),
    ("TC03", "Dữ liệu & ETL", "Kiểm tra độ trễ công bố BCTC 45 ngày (Chống Leakage)", "So sánh effective_date với report_date trong file sạch", "effective_date = report_date + 45 ngày; không ghép BCTC tương lai", "Khớp chính xác 100% ở mọi dòng", "PASS"),
    ("TC04", "Dữ liệu & ETL", "Kiểm tra không có NaN/Inf/Trùng lặp sau tiền xử lý", "Kiểm tra hose_banks_clean.csv (25.859+ dòng)", "0 NaN ở các cột lõi, 0 Inf, 0 cặp (date, symbol) trùng", "0 NaN, 0 Inf, 0 trùng lặp", "PASS"),
    ("TC05", "Dữ liệu & ETL", "Kiểm tra xử lý ngoại lai Winsorization 1%–99%", "Kiểm tra phân phối EPS, ROE, profit_growth_pct", "Không mất dòng dữ liệu, các giá trị cực đoan được chặn mượt", "Giữ đủ số mẫu, không còn điểm nhiễu cực đoan", "PASS"),
    ("TC06", "Dữ liệu & ETL", "Kiểm tra chia tập Train / Test / Live 20 phiên theo thời gian", "Kiểm tra max(date) Train < min(date) Test < min(date) Live20", "Tuyệt đối không chồng lấn thời gian giữa 3 tập", "Train <= 12/2024 < Test < Live 20 phiên cuối", "PASS"),
    ("TC07", "Dữ liệu & ETL", "Kiểm tra tính năng Cập nhật Live từ sàn HOSE (/api/data/refresh)", "POST /api/data/refresh {mode: 'live'}", "Kéo phiên mới nhất, chạy lại preprocessing & cập nhật bộ nhớ", "HTTP 200, cập nhật dữ liệu đến phiên mới nhất (~15s)", "PASS"),
    ("TC08", "Dữ liệu & ETL", "Kiểm tra khôi phục mốc báo cáo (/api/data/refresh)", "POST /api/data/refresh {mode: 'restore'}", "Khôi phục sạch về mốc 13/11/2026 khớp báo cáo học thuật", "HTTP 200, khôi phục chính xác mốc chuẩn", "PASS"),

    # Nhóm 2: Mô hình Học máy & Định giá (TC09 - TC16)
    ("TC09", "Mô hình ML", "Kiểm tra chạy mượt toàn bộ 4 Jupyter Notebooks", "Chạy nbconvert --execute cho notebooks/01 đến 04", "Cả 4 notebook chạy từ đầu đến cuối với 0 cell lỗi", "0 lỗi trên cả 4 notebook, sinh đủ 12 biểu đồ", "PASS"),
    ("TC10", "Mô hình ML", "Kiểm tra nạp trực tiếp file mô hình .pkl vào Web Backend", "Khởi động FastAPI & gọi ValuationEngine()", "Nạp thành công valuation_model.pkl và valuation_rf_model.pkl bằng joblib", "Nạp tức thì <0.1s, không train lại khi chạy web", "PASS"),
    ("TC11", "Mô hình ML", "Kiểm tra dải biên độ bất định Fair Value Low/High", "Kiểm tra mọi mã trên /api/screener", "Luôn thỏa mãn fair_value_low < fair_value < fair_value_high", "Thỏa mãn 18/18 ngân hàng HOSE", "PASS"),
    ("TC12", "Mô hình ML", "Kiểm tra quy tắc phân loại tín hiệu BUY / HOLD / CAUTION", "Đối chiếu upside_pct với signal trên toàn bộ mã", ">= +15%: MUA; <= -10%: THẬN TRỌNG; còn lại: GIỮ", "Khớp 100% quy tắc trên mọi mã", "PASS"),
    ("TC13", "Mô hình ML", "Kiểm tra chấm điểm Sức khỏe Tài chính 4 trụ cột (/100)", "Kiểm tra BID, CTG, VCB trên /api/stocks/{sym}", "Mỗi trụ cột nằm trong [4, 25], dùng abs(CIR) không bị kẹt 25/25", "Điểm phân hóa hợp lý theo từng ngân hàng", "PASS"),
    ("TC14", "Mô hình ML", "Kiểm tra phân tách 2 bảng Dashboard (không trùng mã SHB)", "GET /api/dashboard", "Mã đã nằm ở Top Hấp dẫn không bị lặp ở Top Rủi ro cao", "0 mã trùng lặp giữa 2 bảng", "PASS"),
    ("TC15", "Mô hình ML", "Kiểm tra thêm sống mã ngân hàng ngoài HOSE (BAB)", "POST /api/stocks/add {symbol: 'BAB'}", "Tải giá + BCTC, xác nhận có NIM ngân hàng, định giá & thêm vào hệ thống", "HTTP 200, thêm thành công Bắc Á Bank (~4s)", "PASS"),
    ("TC16", "Mô hình ML", "Kiểm tra chặn mã không thuộc ngành Ngân hàng (FPT, HPG)", "POST /api/stocks/add {symbol: 'FPT'}", "Từ chối lịch sự bằng HTTP 400 kèm thông báo chỉ hỗ trợ ngành Ngân hàng", "HTTP 400, thông báo từ chối rõ ràng", "PASS"),

    # Nhóm 3: Module Tín hiệu Kỹ thuật 5-EMA + MACD (TC17 - TC26)
    ("TC17", "Tín hiệu Kỹ thuật", "Kiểm tra báo lỗi khi file CSV/JSON thiếu cột bắt buộc", "Nạp CSV chỉ có cột timestamp và close", "Trả ValueError / HTTP 400 liệt kê rõ các cột OHLCV bị thiếu", "Báo lỗi chính xác, không crash chương trình", "PASS"),
    ("TC18", "Tín hiệu Kỹ thuật", "Kiểm tra lọc NaN, trùng mốc thời gian và sắp xếp tăng dần", "Nạp CSV bị đảo ngược ngày, có dòng NaN và trùng ngày", "Tự sắp xếp cũ->mới, điền 0 cho Volume NaN, loại dòng lỗi OHLC", "PASS trong unittest test_ingestion_cleans_nan_and_sorts_ascending", "PASS"),
    ("TC19", "Tín hiệu Kỹ thuật", "Kiểm tra đọc file JSON định dạng bọc {data: [...]}", "Nạp JSON mẫu từ /api/ta-signals/sample/json", "Phân tích thành công, nhận diện đúng 400 nến CTG", "HTTP 200, valid_rows = 400", "PASS"),
    ("TC20", "Tín hiệu Kỹ thuật", "Kiểm tra ngoại lệ dữ liệu < 200 nến (không đủ tính EMA 200)", "Nạp CSV chỉ có 19 nến hoặc 120 nến", "Không crash; ema_200 = NaN; 0 tín hiệu; hiển thị cảnh báo rõ", "PASS cả unittest lẫn API HTTP 200 kèm cảnh báo", "PASS"),
    ("TC21", "Tín hiệu Kỹ thuật", "Kiểm tra tính chính xác 5 đường EMA (10, 20, 50, 100, 200) & MACD", "Chạy add_technical_indicators trên chuỗi 250 nến", "Giá trị EMA & MACD (12, 26, 9) khớp công thức chuẩn", "Khớp chuẩn xác, không phát sinh NaN sau nến 200", "PASS"),
    ("TC22", "Tín hiệu Kỹ thuật", "Kiểm tra kích hoạt đúng 3 điều kiện Tín hiệu MUA (BUY)", "Chuỗi tổng hợp kiểm soát 3 điều kiện tại nến 249", "Cả 3 cờ buy_checks = True và phát tín hiệu BUY đúng nến 249", "PASS trong test_exact_buy_signal_triggers_on_all_3_conditions", "PASS"),
    ("TC23", "Tín hiệu Kỹ thuật", "Kiểm tra kích hoạt đúng 3 điều kiện Tín hiệu BÁN (SELL)", "Chuỗi tổng hợp giảm kiểm soát 3 điều kiện tại nến 249", "Cả 3 cờ sell_checks = True và phát tín hiệu SELL đúng nến 249", "PASS trong test_exact_sell_signal_triggers_on_all_3_conditions", "PASS"),
    ("TC24", "Tín hiệu Kỹ thuật", "Kiểm tra công thức Position Sizing & R:R tối thiểu 1:2", "Vốn 100tr, Rủi ro 2%, R:R 2.5; thử nhập R:R = 1.5", "Rủi ro thực <= 2tr; TP = Entry + 2.5*|Entry-SL|; từ chối R:R < 2.0", "PASS hoàn toàn trong unittest", "PASS"),
    ("TC25", "Tín hiệu Kỹ thuật", "Kiểm tra bảo vệ chia cho 0 khi giá đi ngang tuyệt đối (Entry == SL)", "Chạy build_trade_plan trên chuỗi 210 nến giá phẳng 100.0", "Tự kích hoạt cơ chế đệm SL dự phòng, không lỗi ZeroDivisionError", "PASS, SL < Entry, khối lượng hữu hạn", "PASS"),
    ("TC26", "Tín hiệu Kỹ thuật", "Kiểm tra chạy độc lập qua Console CLI (src.ta_signals.cli)", "Chạy python -m src.ta_signals.cli --source csv --symbol CTG --hose-lot", "In bảng kế hoạch đầy đủ 6 cột trên Terminal, mã thoát 0", "In sạch 8 tín hiệu CTG, Exit code 0", "PASS"),

    # Nhóm 4: Quản trị vốn, Danh mục & Backtest (TC27 - TC33)
    ("TC27", "Quản trị rủi ro", "Kiểm tra tính Stop Loss động ATR(14) và cố định % (/api/risk-plan)", "POST /api/risk-plan cho CTG với mode='atr' và mode='fixed'", "SL nằm trong biên [-12%, -4%], khối lượng là bội số 100 CP", "Trả đủ SL, TP, R:R, lỗ tối đa & lãi ước tính", "PASS"),
    ("TC28", "Quản trị rủi ro", "Kiểm tra không hiển thị tỷ lệ R:R âm với mã đang đắt (STB)", "POST /api/risk-plan cho STB (Thị giá > Fair Value)", "Tỷ lệ R:R kẹp >= 0.0 kèm nhận định 'Không có biên an toàn'", "R:R = 0.0:1, không còn số âm", "PASS"),
    ("TC29", "Danh mục", "Kiểm tra Phân bổ Danh mục tự động với vốn nhỏ 2 triệu đồng", "POST /api/portfolio-builder {capital_vnd: 2000000}", "Tự chọn mã giá phù hợp mua tối thiểu 1 lô 100 CP, không bị 0 CP", "Phân bổ thành công 100–200 CP hợp lệ", "PASS"),
    ("TC30", "Danh mục", "Kiểm tra cảnh báo Rủi ro Tập trung trên Portfolio", "POST /api/portfolio/analyze với 1 mã chiếm > 40% tổng vốn", "Tự động bật cảnh báo rủi ro tập trung và tính khoảng cách tới SL", "Cảnh báo chính xác, hiển thị biểu đồ tỷ trọng", "PASS"),
    ("TC31", "Backtest", "Kiểm tra Backtest Walk-Forward vốn 100 triệu (01/2025 – 11/2026)", "POST /api/backtest {initial_capital: 100000000}", "Tính đủ phí 0.15%, bán 0.25%, T+2.5; trả đường cong tài sản & Alpha", "Tổng lãi +43.21% vs +29.0% ngành (Alpha +14.20%)", "PASS"),
    ("TC32", "Backtest", "Kiểm tra Backtest với tài khoản nhỏ 2 triệu đồng", "POST /api/backtest {initial_capital: 2000000}", "Tự co giãn số vị thế tối đa để đủ tiền mua lô 100 CP, không bị 0 lệnh", "Phát sinh lệnh bình thường, sinh lời +41.94%", "PASS"),
    ("TC33", "Backtest", "Kiểm tra so sánh 2 chế độ cắt lỗ ATR(14) vs Cố định -7%", "Chạy Backtest đổi stop_loss_mode='fixed', fixed_stop_pct=7", "Kết quả thay đổi nhất quán, không lỗi dữ liệu", "Chạy mượt cả 2 chế độ trong <0.5s", "PASS"),

    # Nhóm 5: Giao diện Web, Biểu đồ & Trải nghiệm Người dùng (TC34 - TC40)
    ("TC34", "Giao diện UX/UI", "Kiểm tra biên dịch gói sản xuất Frontend (Vite Build)", "Chạy npm run build tại webapp/frontend", "Build thành công 0 lỗi cú pháp, xuất gói dist/ gọn nhẹ", "Built in 2.55s, 0 errors", "PASS"),
    ("TC35", "Giao diện UX/UI", "Kiểm tra phím tắt Tìm nhanh Ctrl+K / Cmd+K", "Nhấn Ctrl+K từ bất kỳ tab nào và gõ 'MBB'", "Mở hộp thoại tìm nhanh, bấm chọn mở ngay Ngăn xem nhanh MBB", "Phản hồi tức thì, không tải lại trang", "PASS"),
    ("TC36", "Giao diện UX/UI", "Kiểm tra luồng Ngăn xem nhanh (Quick Drawer) không mất bộ lọc", "Lọc 'Định giá rẻ' ở Khám phá -> bấm CTG -> đóng Drawer", "Bộ lọc và vị trí cuộn trang Khám phá được giữ nguyên vẹn", "Giữ nguyên trạng thái bộ lọc 100%", "PASS"),
    ("TC37", "Giao diện UX/UI", "Kiểm tra Bản đồ Cơ hội không bị chồng chữ nhãn mã", "Mở trang Tổng quan, kiểm tra cụm mã CTG/BID, VIB/HDB, LPB/EIB", "Biểu đồ trải rộng toàn khung, nhãn mã tách biệt rõ nhờ thuật toán 8 hướng", "Dễ đọc, không còn nhãn đè lên nhau", "PASS"),
    ("TC38", "Giao diện UX/UI", "Kiểm tra Biểu đồ Chi tiết mã (đường bậc thang & 4 nhãn chú giải)", "Mở trang Chi tiết SHB / CTG và di chuột xem Tooltip", "Không trùng dòng 'Giá trị ước tính', nhãn Cắt lỗ không đè đường giá đen", "Tooltip sạch, 4 đường phân biệt rõ ràng", "PASS"),
    ("TC39", "Giao diện UX/UI", "Kiểm tra phóng to biểu đồ 5-EMA + MACD & nút Soi lệnh", "Kéo chuột quét 1 khoảng trên biểu đồ Giá & bấm nút 'Soi lệnh'", "Cả biểu đồ Giá và MACD phóng to đồng bộ; thanh trượt Brush cập nhật theo", "Phóng to/thu nhỏ/đặt lại mượt mà", "PASS"),
    ("TC40", "Giao diện UX/UI", "Kiểm tra nguyên tắc không lộ thuật ngữ ML phức tạp trên UI chính", "Rà soát 5 màn hình giao dịch chính (Tổng quan, Khám phá, Chi tiết, Danh mục, Theo dõi)", "Không hiển thị Confusion Matrix, Boxplot, Heatmap, Train/Test Split, Hyperparameters", "Tuân thủ 100% nguyên tắc thiết kế UX", "PASS"),
]

BUGFIX_LOG = [
    ("BUG-01", "Chỉ số CIR từ Vietcap IQ mang dấu âm (-20% đến -67%)", "Hàm chấm điểm hiệu quả dùng 55 - CIR khiến mọi ngân hàng đều đạt kịch trần 25/25 điểm.", "Chuẩn hóa abs(cir_pct) khi chấm điểm và hiển thị (giữ nguyên CSV gốc để không lệch mô hình .pkl).", "Đã khắc phục"),
    ("BUG-02", "Backtest tài khoản nhỏ 2 triệu bị 0% lợi nhuận (0 lệnh)", "Chia đều 2 triệu cho 5 vị thế (400k/vị thế) thấp hơn giá 1 lô 100 CP HOSE.", "Tự động tính effective_slots = min(open_slots, max(1, cash // lot_cost)) trong src/backtester.py.", "Đã khắc phục"),
    ("BUG-03", "Mã SHB xuất hiện đồng thời ở cả 2 bảng Hấp dẫn & Rủi ro cao", "SHB vừa có Upside cao (+94.9%) vừa có biến động năm cao (37.2%).", "Ưu tiên mã Rủi ro Thấp/TB vào bảng Hấp dẫn và loại trừ mã đã xuất hiện khỏi bảng Rủi ro cao.", "Đã khắc phục"),
    ("BUG-04", "Chữ nhãn mã bị chồng lên nhau trên Bản đồ Cơ hội", "Biểu đồ đặt nửa màn hình khiến các cặp CTG/BID, VIB/HDB, LPB/EIB dính chữ.", "Mở rộng biểu đồ full-width (h-80), thêm thuật toán đẩy nhãn 8 hướng chống va chạm + viền trắng SVG.", "Đã khắc phục"),
    ("BUG-05", "Tỷ lệ R:R bị số âm (-11.12:1) trên mã đang định giá cao (STB)", "Khi Fair Value < Thị giá, phép tính (FairValue - Entry) ra số âm.", "Kẹp rr_ratio >= 0.0 trong src/risk_management.py kèm kết luận 'Không có biên an toàn'.", "Đã khắc phục"),
    ("BUG-06", "Tooltip biểu đồ Chi tiết mã bị lặp 2 dòng 'Giá trị ước tính'", "Dùng Area cho fair_value_high trùng nhãn hiển thị với đường fair_value.", "Gỡ lớp Area phủ đáy, đổi sang đường stepAfter chuẩn BCTC quý và đặt lại vị trí nhãn Cắt lỗ.", "Đã khắc phục"),
    ("BUG-07", "API công khai vnstock v6 yêu cầu API Key trả phí & TCBS lỗi 403", "Không thể tải dữ liệu miễn phí tự động bằng thư viện cũ.", "Chuyển hoàn toàn sang cổng API mở miễn phí DNSE EntradeX, VNDIRECT và Vietcap IQ.", "Đã khắc phục"),
    ("BUG-08", "File dữ liệu < 200 nến hoặc giá phẳng gây lỗi chia 0 ở Module TA", "EMA 200 chưa xác định hoặc Entry == SL có thể gây NaN/ZeroDivisionError.", "Thêm kiểm tra min_periods=200, cảnh báo mềm cho người dùng và lớp chặn SL dự phòng.", "Đã khắc phục"),
]


def render_ch05() -> str:
    tc_rows = []
    for tc in TEST_CASES:
        tc_rows.append(
            f"<tr>"
            f"<td class='center'><strong>{tc[0]}</strong></td>"
            f"<td>{tc[1]}</td>"
            f"<td>{tc[2]}</td>"
            f"<td>{tc[3]}</td>"
            f"<td>{tc[4]}</td>"
            f"<td>{tc[5]}</td>"
            f"<td class='center'><strong>{tc[6]}</strong></td>"
            f"</tr>"
        )

    bug_rows = []
    for b in BUGFIX_LOG:
        bug_rows.append(
            f"<tr>"
            f"<td class='center'><strong>{b[0]}</strong></td>"
            f"<td>{b[1]}</td>"
            f"<td>{b[2]}</td>"
            f"<td>{b[3]}</td>"
            f"<td class='center'><strong>{b[4]}</strong></td>"
            f"</tr>"
        )

    return f"""
<section class="chapter page-break" id="ch5">
  <h1 class="chapter-title" id="sec-5" data-toc="1" data-title="CHƯƠNG 5: TÀI LIỆU KIỂM THỬ HỆ THỐNG">
    CHƯƠNG 5: TÀI LIỆU KIỂM THỬ HỆ THỐNG
  </h1>

  <h2 id="sec-5-1" data-toc="2" data-title="5.1. Chiến lược, phạm vi và môi trường kiểm thử">
    5.1. Chiến lược, phạm vi và môi trường kiểm thử
  </h2>
  <p>
    Nhằm đảm bảo sản phẩm HappiiValue v2 vận hành ổn định, công thức tài chính chính xác tuyệt đối và không phát sinh lỗi khi trình diễn
    trước Hội đồng, nhóm thiết kế quy trình kiểm thử 4 cấp độ bao phủ toàn bộ vòng đời hệ thống:
  </p>
  <ol>
    <li><strong>Kiểm thử Đơn vị tự động (Unit Testing):</strong> Kiểm tra độc lập các hàm đọc dữ liệu, tính 5 EMA, MACD, logic quét 3 điều
      kiện BUY/SELL, công thức Position Sizing và các trường hợp biên (<code>&lt; 200</code> nến, thiếu cột, NaN, chia cho 0) tại file
      <code>tests/test_ta_signals.py</code> bằng thư viện chuẩn <code>unittest</code>.</li>
    <li><strong>Kiểm thử Tích hợp API (API Integration Testing):</strong> Sử dụng <code>FastAPI TestClient</code> kiểm tra toàn bộ 14 điểm cuối
      RESTful (bao gồm trạng thái HTTP 200/400, cấu trúc JSON phản hồi, tính năng thêm mã ngân hàng mới <code>BAB</code> và chặn mã ngoài
      ngành <code>FPT</code>).</li>
    <li><strong>Kiểm thử Dữ liệu &amp; Notebook (Pipeline &amp; Reproducibility Testing):</strong> Thực thi toàn bộ 4 Jupyter Notebooks từ đầu đến
      cuối bằng <code>jupyter nbconvert --execute</code> để đảm bảo 0 lỗi thực thi và số liệu nhất quán giữa Notebook, file mô hình <code>.pkl</code>
      và Web App.</li>
    <li><strong>Kiểm thử Giao diện &amp; Tình huống Người dùng (End-to-End UX Testing):</strong> Đóng vai nhà đầu tư vốn nhỏ (2 triệu đồng) và
      nhà đầu tư chủ động (100 triệu đồng) thao tác trực tiếp trên toàn bộ 7 màn hình, kiểm tra hiển thị biểu đồ, phóng to/soi lệnh và xuất file CSV.</li>
  </ol>

  <div class="table-caption" id="tbl-5-1" data-lot="Bảng 5.1: Thông số môi trường kiểm thử hệ thống">
    Bảng 5.1: Thông số môi trường kiểm thử hệ thống
  </div>
  <table class="std-table">
    <thead>
      <tr>
        <th style="width: 30%;">Thành phần</th>
        <th style="width: 70%;">Cấu hình thực tế sử dụng kiểm thử</th>
      </tr>
    </thead>
    <tbody>
      <tr><td><strong>Hệ điều hành &amp; Python</strong></td><td>Linux 64-bit · Python 3.12 (môi trường ảo độc lập <code>.venv/</code>)</td></tr>
      <tr><td><strong>Thư viện ML &amp; Dữ liệu</strong></td><td><code>pandas</code>, <code>numpy</code>, <code>scikit-learn</code>, <code>joblib</code>, <code>matplotlib</code>, <code>seaborn</code></td></tr>
      <tr><td><strong>Backend &amp; Frontend</strong></td><td><code>FastAPI</code> + <code>Uvicorn</code> (cổng 8000) · <code>React 18</code> + <code>Vite 6</code> + <code>Tailwind CSS</code> + <code>Recharts</code></td></tr>
      <tr><td><strong>Công cụ kiểm thử</strong></td><td><code>unittest</code> (7 ca kiểm thử tự động), <code>FastAPI TestClient</code>, <code>nbconvert</code>, trình duyệt Chrome</td></tr>
    </tbody>
  </table>

  <h2 id="sec-5-2" data-toc="2" data-title="5.2. Kết quả chạy kiểm thử đơn vị tự động (Unit Tests)">
    5.2. Kết quả chạy kiểm thử đơn vị tự động (Unit Tests)
  </h2>
  <p>
    Toàn bộ 7 bộ kiểm thử tự động trong <code>tests/test_ta_signals.py</code> đều vượt qua 100% trong thời gian <code>0.126 giây</code>.
    Đoạn nhật ký thực thi thực tế từ dòng lệnh được trích dẫn bên dưới:
  </p>
  <div class="code-block">$ .venv/bin/python -m unittest tests/test_ta_signals.py -v
test_exact_buy_signal_triggers_on_all_3_conditions ... ok
test_exact_sell_signal_triggers_on_all_3_conditions ... ok
test_ingestion_cleans_nan_and_sorts_ascending ... ok
test_ingestion_json_formats ... ok
test_ingestion_missing_columns_raises ... ok
test_less_than_200_candles_no_crash_zero_signals ... ok
test_position_sizing_formula_and_edge_cases ... ok
----------------------------------------------------------------------
Ran 7 tests in 0.126s — OK (100% PASS)</div>

  <h2 id="sec-5-3" data-toc="2" data-title="5.3. Bảng chi tiết 40 ca kiểm thử chức năng và phi chức năng (Test Cases)">
    5.3. Bảng chi tiết 40 ca kiểm thử chức năng và phi chức năng (Test Cases)
  </h2>
  <p>
    Bảng 5.2 trình bày đầy đủ 40 ca kiểm thử (<code>TC01</code> – <code>TC40</code>) trải đều trên 5 phân hệ cốt lõi của dự án.
    Tỷ lệ vượt qua đạt <strong>40/40 (100% PASS)</strong> sau khi hoàn tất các vòng rà soát và sửa lỗi.
  </p>

  <div class="table-caption" id="tbl-5-2" data-lot="Bảng 5.2: Danh sách 40 ca kiểm thử chi tiết toàn hệ thống HappiiValue v2">
    Bảng 5.2: Danh sách 40 ca kiểm thử chi tiết toàn hệ thống HappiiValue v2 (TC01 – TC40)
  </div>
  <table class="std-table compact">
    <thead>
      <tr>
        <th style="width: 7%;">Mã</th>
        <th style="width: 11%;">Phân hệ</th>
        <th style="width: 17%;">Tên ca kiểm thử</th>
        <th style="width: 17%;">Đầu vào / Thao tác</th>
        <th style="width: 21%;">Kết quả mong đợi</th>
        <th style="width: 19%;">Kết quả thực tế</th>
        <th style="width: 8%;">KQ</th>
      </tr>
    </thead>
    <tbody>
      {"".join(tc_rows)}
    </tbody>
  </table>

  <h2 id="sec-5-4" data-toc="2" data-title="5.4. Nhật ký các lỗi thực tế đã phát hiện và khắc phục (Bugfix Log)">
    5.4. Nhật ký các lỗi thực tế đã phát hiện và khắc phục (Bugfix Log)
  </h2>
  <p>
    Trong quá trình kiểm thử thực tế trên dữ liệu thật của sàn HOSE và trải nghiệm người dùng, nhóm đã chủ động phát hiện và xử lý triệt để
    8 lỗi quan trọng (từ lỗi đơn vị dữ liệu BCTC cho tới lỗi hiển thị biểu đồ và trường hợp vốn nhỏ). Bảng 5.3 ghi nhận đầy đủ quá trình
    chẩn đoán và khắc phục nhằm minh chứng tính nghiêm túc của khâu kiểm thử.
  </p>

  <div class="table-caption" id="tbl-5-3" data-lot="Bảng 5.3: Nhật ký 8 lỗi thực tế đã phát hiện và xử lý triệt để trong quá trình phát triển">
    Bảng 5.3: Nhật ký 8 lỗi thực tế đã phát hiện và xử lý triệt để trong quá trình phát triển
  </div>
  <table class="std-table compact">
    <thead>
      <tr>
        <th style="width: 10%;">Mã lỗi</th>
        <th style="width: 22%;">Mô tả vấn đề phát hiện</th>
        <th style="width: 24%;">Nguyên nhân gốc rễ</th>
        <th style="width: 32%;">Giải pháp khắc phục</th>
        <th style="width: 12%;">Trạng thái</th>
      </tr>
    </thead>
    <tbody>
      {"".join(bug_rows)}
    </tbody>
  </table>

  <h2 id="sec-5-5" data-toc="2" data-title="5.5. Tổng kết nghiệm thu kiểm thử theo phân hệ">
    5.5. Tổng kết nghiệm thu kiểm thử theo phân hệ
  </h2>
  <p>
    Bảng 5.4 tổng hợp kết quả kiểm thử cuối cùng trước khi bàn giao. Toàn bộ 5 phân hệ đều đạt tỷ lệ vượt qua 100%, không còn lỗi
    nghiêm trọng (Critical/Major) nào tồn đọng.
  </p>
  <div class="table-caption" id="tbl-5-4" data-lot="Bảng 5.4: Tổng hợp kết quả nghiệm thu kiểm thử theo 5 phân hệ chính">
    Bảng 5.4: Tổng hợp kết quả nghiệm thu kiểm thử theo 5 phân hệ chính
  </div>
  <table class="std-table">
    <thead>
      <tr>
        <th>Phân hệ kiểm thử</th>
        <th>Số lượng Test Case</th>
        <th>Đạt (PASS)</th>
        <th>Không đạt (FAIL)</th>
        <th>Tỷ lệ đạt</th>
      </tr>
    </thead>
    <tbody>
      <tr><td>1. Dữ liệu, API &amp; Tiền xử lý (TC01–TC08)</td><td class="center">8</td><td class="center">8</td><td class="center">0</td><td class="center"><strong>100%</strong></td></tr>
      <tr><td>2. Mô hình Học máy &amp; Định giá (TC09–TC16)</td><td class="center">8</td><td class="center">8</td><td class="center">0</td><td class="center"><strong>100%</strong></td></tr>
      <tr><td>3. Module Tín hiệu Kỹ thuật 5-EMA + MACD (TC17–TC26)</td><td class="center">10</td><td class="center">10</td><td class="center">0</td><td class="center"><strong>100%</strong></td></tr>
      <tr><td>4. Quản trị vốn, Danh mục &amp; Backtest (TC27–TC33)</td><td class="center">7</td><td class="center">7</td><td class="center">0</td><td class="center"><strong>100%</strong></td></tr>
      <tr><td>5. Giao diện Web, Biểu đồ &amp; UX/UI (TC34–TC40)</td><td class="center">7</td><td class="center">7</td><td class="center">0</td><td class="center"><strong>100%</strong></td></tr>
      <tr><td><strong>TỔNG CỘNG TOÀN HỆ THỐNG</strong></td><td class="center"><strong>40</strong></td><td class="center"><strong>40</strong></td><td class="center"><strong>0</strong></td><td class="center"><strong>100%</strong></td></tr>
    </tbody>
  </table>

  <h2 id="sec-5-6" data-toc="2" data-title="5.6. Kiểm thử Chấp nhận Người dùng (6 Kịch bản UAT thực tế)">
    5.6. Kiểm thử Chấp nhận Người dùng (6 Kịch bản UAT thực tế)
  </h2>
  <p>
    Bên cạnh 40 ca kiểm thử kỹ thuật theo từng chức năng riêng lẻ, nhóm tiến hành kiểm thử chấp nhận người dùng đầu–cuối
    (<em>User Acceptance Testing — UAT</em>) mô phỏng đúng 6 tình huống sử dụng thực tế của nhà đầu tư Việt Nam từ lúc mở trình duyệt
    cho tới khi hoàn tất kế hoạch đầu tư. Kết quả chi tiết được tổng hợp tại Bảng 5.5.
  </p>

  <div class="table-caption" id="tbl-5-5" data-lot="Bảng 5.5: Kết quả thực thi 6 kịch bản Kiểm thử Chấp nhận Người dùng (UAT-01 – UAT-06)">
    Bảng 5.5: Kết quả thực thi 6 kịch bản Kiểm thử Chấp nhận Người dùng (UAT-01 – UAT-06)
  </div>
  <table class="std-table compact">
    <thead>
      <tr>
        <th style="width: 9%;">Mã UAT</th>
        <th style="width: 21%;">Tình huống người dùng</th>
        <th style="width: 34%;">Chuỗi thao tác thực tế</th>
        <th style="width: 26%;">Tiêu chí chấp nhận</th>
        <th style="width: 10%;">Kết quả</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td class="center"><strong>UAT-01</strong></td>
        <td>Người mới vốn 2 triệu đồng lần đầu vào app</td>
        <td>Mở Tổng quan &rarr; Danh mục &rarr; Gợi ý Phân bổ tự động &rarr; Nhập 2.000.000đ &rarr; Chọn An toàn.</td>
        <td>Phân bổ được ít nhất 1 lô chẵn 100 CP hợp lệ, hiển thị rõ tiền dư và mức cắt lỗ.</td>
        <td class="center"><strong>PASS</strong></td>
      </tr>
      <tr>
        <td class="center"><strong>UAT-02</strong></td>
        <td>Lọc mã rẻ và so sánh nhanh không mất trang</td>
        <td>Mở Khám phá &rarr; Lọc Định giá rẻ &rarr; Bấm CTG mở Quick Drawer &rarr; Đóng Drawer &rarr; Chọn CTG, BID, MBB bấm So sánh.</td>
        <td>Giữ nguyên bộ lọc khi đóng Drawer; bảng So sánh hiển thị song song 3 mã rõ ràng.</td>
        <td class="center"><strong>PASS</strong></td>
      </tr>
      <tr>
        <td class="center"><strong>UAT-03</strong></td>
        <td>Tự thêm ngân hàng ngoài HOSE và thử mã sai ngành</td>
        <td>Bấm Thêm mã Ngân hàng mới &rarr; Gõ FPT (kiểm tra chặn) &rarr; Gõ BAB (kiểm tra thêm sống).</td>
        <td>Từ chối FPT lịch sự; tải và định giá thành công BAB trong ~4 giây.</td>
        <td class="center"><strong>PASS</strong></td>
      </tr>
      <tr>
        <td class="center"><strong>UAT-04</strong></td>
        <td>Quét tín hiệu 5-EMA + MACD bằng cả API và File tĩnh</td>
        <td>Mở Tín hiệu Kỹ thuật &rarr; Quét CTG từ API &rarr; Kéo chuột phóng to biểu đồ &rarr; Bấm Soi lệnh &rarr; Tải mẫu CSV rồi Upload lại.</td>
        <td>Biểu đồ Giá + MACD phóng to đồng bộ; Upload CSV chạy sạch; xuất CSV thành công.</td>
        <td class="center"><strong>PASS</strong></td>
      </tr>
      <tr>
        <td class="center"><strong>UAT-05</strong></td>
        <td>Kiểm chứng Backtest và cập nhật Live HOSE</td>
        <td>Mở Kiểm chứng chạy vốn 100tr &rarr; Mở Nguồn HOSE bấm Cập nhật Live &rarr; Khôi phục mốc báo cáo.</td>
        <td>Backtest trả Alpha +14.20%; Live Sync cập nhật tới phiên mới nhất không lỗi.</td>
        <td class="center"><strong>PASS</strong></td>
      </tr>
      <tr>
        <td class="center"><strong>UAT-06</strong></td>
        <td>Quản lý danh mục đang nắm giữ và theo dõi cắt lỗ</td>
        <td>Mở Danh mục của tôi &rarr; Bấm Dùng thử danh mục mẫu 3 mã &rarr; Thêm 1 mã chiếm &gt;40% vốn.</td>
        <td>Tự tính lãi/lỗ, khoảng cách SL và bật cảnh báo Rủi ro Tập trung ngay lập tức.</td>
        <td class="center"><strong>PASS</strong></td>
      </tr>
    </tbody>
  </table>

  <h2 id="sec-5-7" data-toc="2" data-title="5.7. Kiểm thử hiệu năng phản hồi và độ an toàn dữ liệu đầu vào">
    5.7. Kiểm thử hiệu năng phản hồi và độ an toàn dữ liệu đầu vào
  </h2>
  <p>
    Nhờ kiến trúc nạp trước các file mô hình <code>.pkl</code> và bảng dữ liệu sạch vào bộ nhớ RAM ngay lúc khởi động máy chủ FastAPI,
    toàn bộ các truy vấn phân tích trên ứng dụng đều đạt độ trễ rất thấp. Đồng thời, mọi đầu vào từ người dùng đều được lớp kiểm tra
    <code>Pydantic</code> xác thực nghiêm ngặt (chặn số vốn &le; 0, chặn tỷ lệ R:R &lt; 2.0 ở module TA, chặn file thiếu cột OHLCV và
    chặn mã ngoài ngành Ngân hàng) để bảo đảm máy chủ không bao giờ bị sập trong quá trình sử dụng thực tế.
  </p>

  <div class="table-caption" id="tbl-5-6" data-lot="Bảng 5.6: Kết quả đo tốc độ phản hồi trung bình của các nhóm API chính trên máy chủ cục bộ">
    Bảng 5.6: Kết quả đo tốc độ phản hồi trung bình của các nhóm API chính trên máy chủ cục bộ
  </div>
  <table class="std-table compact">
    <thead>
      <tr>
        <th style="width: 30%;">Nhóm API Endpoint</th>
        <th style="width: 18%;">Thời gian TB</th>
        <th style="width: 18%;">Ngưỡng mục tiêu</th>
        <th style="width: 34%;">Nhận xét kỹ thuật</th>
      </tr>
    </thead>
    <tbody>
      <tr><td><code>/api/dashboard</code>, <code>/api/screener</code></td><td class="center">~18 ms</td><td class="center">&lt; 150 ms</td><td>Phục vụ từ DataFrame đã chấm điểm sẵn trong RAM.</td></tr>
      <tr><td><code>/api/stocks/{{sym}}</code>, <code>/api/risk-plan</code></td><td class="center">~24 ms</td><td class="center">&lt; 150 ms</td><td>Tính tức thì biểu đồ lịch sử, 4 trụ cột &amp; SL ATR(14).</td></tr>
      <tr><td><code>/api/portfolio-builder</code>, <code>/api/portfolio/analyze</code></td><td class="center">~30 ms</td><td class="center">&lt; 200 ms</td><td>Phân bổ lô 100 CP và tính tỷ trọng danh mục tức thì.</td></tr>
      <tr><td><code>/api/backtest</code> (gần 2 năm HOSE)</td><td class="center">~380 ms</td><td class="center">&lt; 1.000 ms</td><td>Mô phỏng tuần tự 460+ phiên giao dịch có phí &amp; T+2.5.</td></tr>
      <tr><td><code>/api/ta-signals/analyze</code> (1.480 nến)</td><td class="center">~120 ms</td><td class="center">&lt; 500 ms</td><td>Tính 5 EMA, MACD, quét 3 điều kiện &amp; trả chuỗi biểu đồ.</td></tr>
      <tr><td><code>/api/stocks/add</code> (tải trực tuyến API)</td><td class="center">~3,8 s</td><td class="center">&lt; 10 s</td><td>Phụ thuộc độ trễ mạng DNSE &amp; Vietcap IQ khi tải mã mới.</td></tr>
    </tbody>
  </table>

  <h2 id="sec-5-8" data-toc="2" data-title="5.8. Phân tích chi tiết kiểm thử 5 tình huống biên quan trọng nhất">
    5.8. Phân tích chi tiết kiểm thử 5 tình huống biên quan trọng nhất
  </h2>
  <p>
    Trong các hệ thống phân tích tài chính, lỗi nghiêm trọng nhất thường không xảy ra ở luồng bình thường mà xuất hiện tại các tình huống biên
    (<em>Edge Cases</em>). Dưới đây là biên bản phân tích chi tiết 5 tình huống biên quan trọng nhất đã được nhóm kiểm thử thực tế:
  </p>
  <ol>
    <li><strong>Tình huống biên 1 — Dữ liệu đầu vào ít hơn 200 nến ở Module Kỹ thuật 5-EMA + MACD:</strong>
      Khi người dùng tải lên một file CSV chỉ có 19 nến hoặc 120 nến, đường trung bình dài hạn <code>EMA 200</code> chưa đủ chu kỳ tính toán.
      Thay vì để chương trình lỗi hoặc tính ra giá trị EMA 200 sai lệch từ vài chục nến, hệ thống đặt <code>min_periods=200</code>, giữ
      <code>ema_200 = NaN</code>, trả về 0 tín hiệu và hiển thị hộp cảnh báo màu vàng giải thích rõ lý do cho người dùng.</li>
    <li><strong>Tình huống biên 2 — Chuỗi giá đi ngang tuyệt đối gây nguy cơ chia cho 0 (<code>Entry == Stop Loss</code>):</strong>
      Khi kiểm thử trên bộ dữ liệu nhân tạo 210 nến có giá phẳng <code>100.0</code>, khoảng cách <code>|Entry &minus; SL|</code> bằng 0 có thể làm
      công thức tính khối lượng vào lệnh phát sinh lỗi <code>ZeroDivisionError</code> hoặc giá trị vô cực <code>Inf</code>. Nhóm đã bổ sung cơ chế
      đệm SL dự phòng (tối thiểu 2% dưới Entry cho BUY và 2% trên Entry cho SELL) kèm chốt chặn <code>risk_per_unit &lt;= 1e-9</code> giúp hệ thống
      luôn trả về kết quả hữu hạn an toàn.</li>
    <li><strong>Tình huống biên 3 — Tài khoản vốn nhỏ 2.000.000đ trên sàn HOSE (Lô chẵn 100 CP):</strong>
      Ở phiên bản đầu, việc chia đều 2 triệu đồng cho 5 vị thế (400.000đ/vị thế) thấp hơn giá mua 1 lô 100 CP dẫn đến Backtest trả về 0 lệnh (0.0% lợi nhuận)
      và Portfolio Builder trả về 0 cổ phiếu. Sau khi cải tiến thuật toán co giãn số vị thế động <code>effective_slots</code> và ưu tiên mã thị giá phù hợp,
      tài khoản 2 triệu đồng vẫn giao dịch bình thường và đạt mức sinh lời kiểm chứng <code>+41,94%</code>.</li>
    <li><strong>Tình huống biên 4 — Người dùng nhập mã không thuộc ngành Ngân hàng khi thêm mã mới:</strong>
      Khi thử nhập <code>FPT</code> hoặc <code>HPG</code> vào chức năng <em>Thêm mã Ngân hàng mới</em>, máy chủ kiểm tra chỉ tiêu biên lãi thuần
      <code>NIM</code> từ API Vietcap IQ. Do doanh nghiệp phi tài chính không có chỉ tiêu NIM ngân hàng, hệ thống trả về mã HTTP 400 cùng thông báo
      rõ ràng từ chối thêm mã nhằm bảo vệ tính đúng đắn của mô hình định giá ngành Ngân hàng.</li>
    <li><strong>Tình huống biên 5 — Chỉ số CIR âm từ nguồn BCTC và tỷ lệ R:R âm trên cổ phiếu định giá cao:</strong>
      Kiểm thử trên dữ liệu thật phát hiện Vietcap IQ xuất tỷ lệ chi phí CIR dưới dạng số âm (ví dụ <code>-35%</code>) khiến điểm trụ cột Hiệu quả của
      mọi ngân hàng bị kẹt ở mức tối đa <code>25/25</code>, đồng thời mã đang đắt như <code>STB</code> xuất hiện tỷ lệ R:R âm (<code>-11.12:1</code>).
      Cả hai lỗi đã được chuẩn hóa bằng <code>abs(cir_pct)</code> và kẹp <code>rr_ratio &gt;= 0.0</code>, giúp điểm số và cảnh báo trở nên chính xác tuyệt đối.</li>
  </ol>

  <h2 id="sec-5-9" data-toc="2" data-title="5.9. Kiểm thử hồi quy (Regression Testing) sau các đợt hoàn thiện sản phẩm">
    5.9. Kiểm thử hồi quy (Regression Testing) sau các đợt hoàn thiện sản phẩm
  </h2>
  <p>
    Mỗi khi bổ sung tính năng mới (như nâng cấp giao diện 7 màn hình, thêm tính năng nạp mã ngân hàng mới, thêm module kỹ thuật 5-EMA + MACD
    và bổ sung tính năng phóng to biểu đồ), nhóm đều thực hiện kiểm thử hồi quy toàn diện trên cả 7 bộ Unit Tests, 14 API Endpoint và gói build
    Frontend để chắc chắn các cải tiến mới không gây phá vỡ chức năng cũ. Bảng 5.7 đối chiếu trạng thái trước và sau khi tối ưu trên 6 hạng mục quan trọng.
  </p>
  <div class="table-caption" id="tbl-5-7" data-lot="Bảng 5.7: Đối chiếu kết quả kiểm thử hồi quy trước và sau khi tối ưu 6 hạng mục trọng yếu">
    Bảng 5.7: Đối chiếu kết quả kiểm thử hồi quy trước và sau khi tối ưu 6 hạng mục trọng yếu
  </div>
  <table class="std-table compact">
    <thead>
      <tr>
        <th style="width: 24%;">Hạng mục kiểm thử hồi quy</th>
        <th style="width: 34%;">Trạng thái ban đầu (Trước sửa)</th>
        <th style="width: 32%;">Trạng thái sau tối ưu (Sau sửa)</th>
        <th style="width: 10%;">Kết quả</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Chấm điểm trụ cột Hiệu quả (NIM/CIR)</td>
        <td>Mọi ngân hàng đều kẹt điểm tuyệt đối 25/25 do CIR mang dấu âm.</td>
        <td>Điểm phân hóa thực chất theo hiệu quả vận hành từng ngân hàng.</td>
        <td class="center"><strong>PASS</strong></td>
      </tr>
      <tr>
        <td>Backtest &amp; Phân bổ vốn nhỏ 2 triệu</td>
        <td>Backtest 0 lệnh (0% lãi); Portfolio yêu cầu tối thiểu 20 triệu.</td>
        <td>Backtest sinh lời +41.94%; Portfolio phân bổ sạch từ 2 triệu đồng.</td>
        <td class="center"><strong>PASS</strong></td>
      </tr>
      <tr>
        <td>Hai bảng Tổng quan Hấp dẫn vs. Rủi ro</td>
        <td>Mã SHB bị lặp ở cả hai bảng gây mâu thuẫn cho người đọc.</td>
        <td>Loại trừ chéo hoàn toàn, 0 mã trùng lặp giữa 2 bảng.</td>
        <td class="center"><strong>PASS</strong></td>
      </tr>
      <tr>
        <td>Bản đồ Cơ hội &amp; Biểu đồ Chi tiết</td>
        <td>Nhãn CTG/BID, VIB/HDB chồng chữ; Tooltip lặp 2 dòng Fair Value.</td>
        <td>Biểu đồ toàn khung, đẩy nhãn 8 hướng, 4 đường tách bạch rõ ràng.</td>
        <td class="center"><strong>PASS</strong></td>
      </tr>
      <tr>
        <td>Tỷ lệ R:R trên mã đắt (STB)</td>
        <td>Hiển thị R:R âm (-11.12:1) gây khó hiểu cho người dùng mới.</td>
        <td>Kẹp R:R = 0.0:1 kèm nhận định 'Không có biên an toàn'.</td>
        <td class="center"><strong>PASS</strong></td>
      </tr>
      <tr>
        <td>Phạm vi ngành &amp; Phóng to biểu đồ TA</td>
        <td>Chưa hỗ trợ kéo phóng to biểu đồ 5-EMA + MACD; có nguồn ngoài ngành.</td>
        <td>Tập trung 100% ngành Ngân hàng; kéo chuột phóng to &amp; soi lệnh mượt.</td>
        <td class="center"><strong>PASS</strong></td>
      </tr>
    </tbody>
  </table>
</section>
"""
