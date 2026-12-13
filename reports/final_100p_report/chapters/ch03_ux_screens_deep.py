"""Deep screen-by-screen UX & interaction design specifications for Chapter 3 (Section 3.8)."""

from __future__ import annotations


def render_ch03_ux_deep() -> str:
    screens = [
        (
            "3.8.1. Màn hình 1 — Tổng quan Ngành Ngân hàng (Dashboard)",
            "Giúp nhà đầu tư nắm bắt toàn cảnh bức tranh định giá và mức độ rủi ro của toàn bộ 18 ngân hàng HOSE chỉ trong 10 giây đầu tiên mở ứng dụng, từ đó biết ngay nên bấm vào mã nào trước.",
            [
                ("Khối 4 thẻ KPI tổng quan phía trên", "Hiển thị tổng số ngân hàng đang theo dõi, số lượng mã đang có định giá hấp dẫn (Upside >= +15%), trung vị biên an toàn toàn ngành và ngày cập nhật dữ liệu mới nhất."),
                ("Hai danh sách tách bạch hoàn toàn", "Bên trái là 'Cổ phiếu Định giá Hấp dẫn nhất' (ưu tiên các mã vừa rẻ vừa có rủi ro Thấp/Trung bình); bên phải là 'Cổ phiếu Rủi ro cao / Định giá cao'. Hai bảng được lập trình loại trừ lẫn nhau để tuyệt đối không xảy ra tình trạng cùng một mã vừa được khen hấp dẫn vừa bị cảnh báo rủi ro cao."),
                ("Khối Thay đổi Giá & Định giá nổi bật (5 phiên)", "Tổng hợp 6 mã có biến động thị giá mạnh nhất trong 5 phiên giao dịch gần nhất kèm mức thay đổi biên an toàn, giúp người dùng nhận ra mã nào vừa giảm về vùng giá hấp dẫn."),
                ("Bản đồ Cơ hội (Rẻ vs. An toàn) toàn chiều rộng", "Biểu đồ phân tán 2 trục: trục ngang là độ biến động giá năm (càng sang trái càng an toàn), trục dọc là biên an toàn Upside % (càng lên cao càng rẻ). Góc trên bên trái là vùng cơ hội lý tưởng nhất. Nhóm tích hợp thuật toán chống va chạm nhãn 8 hướng và viền trắng SVG để 18 mã ngân hàng luôn tách bạch, dễ đọc."),
            ],
            "Khi người dùng bấm vào bất kỳ mã cổ phiếu nào trên danh sách, thẻ biến động hay chấm tròn trên Bản đồ Cơ hội, Ngăn xem nhanh (Quick Drawer) lập tức trượt ra bên phải để xem chi tiết mà không làm rời khỏi trang Tổng quan. Nếu mất kết nối máy chủ, hệ thống hiển thị thông báo lỗi thân thiện kèm nút thử lại.",
        ),
        (
            "3.8.2. Màn hình 2 — Khám phá, Sàng lọc & So sánh Ngân hàng (Stock Discovery)",
            "Phục vụ nhu cầu tìm kiếm có chủ đích: lọc ra đúng 2–4 ngân hàng khớp với tiêu chí cá nhân (ví dụ: đang rẻ + xu hướng tăng + rủi ro thấp) và đặt cạnh nhau để so sánh trực tiếp trước khi chọn mua.",
            [
                ("Thanh tìm kiếm & Bộ lọc đa chiều", "Lọc tức thì theo mã cổ phiếu, trạng thái định giá (Rẻ / Hợp lý / Đắt), xu hướng ngắn hạn (Xu hướng tăng / Đi ngang / Xu hướng giảm) và mức độ rủi ro (Thấp / Trung bình / Cao)."),
                ("Bảng danh sách ngân hàng đầy đủ", "Hiển thị gọn gàng Mã CP, Thị giá, Giá trị hợp lý, Biên an toàn (Upside %), Điểm sức khỏe tài chính (/100), Xu hướng, Rủi ro, nút gắn sao Watchlist và ô chọn So sánh."),
                ("Hộp thoại So sánh trực tiếp (2–4 mã)", "Khi người dùng tích chọn từ 2 đến 4 ngân hàng, thanh hành động nổi phía dưới cho phép mở bảng đối chiếu song song mọi chỉ tiêu cốt lõi (Thị giá, Fair Value, Upside, P/B, ROE, NIM, CIR, Biến động năm, Cắt lỗ ATR)."),
                ("Tính năng Thêm mã Ngân hàng mới (+ Thêm mã NH)", "Cho phép người dùng tự nhập một mã ngân hàng Việt Nam ngoài 18 mã HOSE (như BAB, ABB, KLB, VAB, BVB). Hệ thống tự tải giá + BCTC quý, xác minh chỉ số NIM đặc thù ngành ngân hàng (chặn mã khác ngành như FPT, HPG), chạy mô hình định giá và cập nhật ngay vào danh sách trong khoảng 4 giây."),
            ],
            "Nếu bộ lọc quá chặt khiến không có mã nào thỏa mãn, giao diện hiển thị trạng thái rỗng hữu ích kèm nút 'Xóa toàn bộ bộ lọc' chỉ bằng một cú nhấp để quay về danh sách đầy đủ.",
        ),
        (
            "3.8.3. Màn hình 3 — Ngăn xem nhanh (Quick Drawer) & Trang Chi tiết Cổ phiếu",
            "Trả lời trọn vẹn mọi câu hỏi về một ngân hàng cụ thể trước khi bấm nút mua: vì sao mô hình cho rằng mã này rẻ/đắt, sức khỏe nội tại ra sao, nên mua ở vùng giá nào, cắt lỗ ở đâu và mua bao nhiêu cổ phiếu.",
            [
                ("Biểu đồ 4 lớp trực quan (Thị giá, Fair Value bậc thang, Vùng mua, Cắt lỗ)", "Đường màu đen là thị giá thực từng ngày; đường đứt nét xanh đi theo dạng bậc thang (stepAfter) là Giá trị hợp lý cập nhật theo từng quý BCTC; dải xanh nhạt là vùng mua tham chiếu; đường đứt nét đỏ nằm ngang là mức Cắt lỗ (Stop Loss). Hỗ trợ chọn nhanh các khung 6M, 1Y, 3Y, ALL."),
                ("Bảng Sức khỏe Tài chính 4 trụ cột (Thang 100 điểm)", "Chấm điểm minh bạch 4 trụ cột (mỗi trụ cột tối đa 25 điểm): Sinh lời (ROE), Tăng trưởng lợi nhuận, Hiệu quả vận hành (NIM & giá trị tuyệt đối CIR) và Định giá (P/B & Upside), đối chiếu trực tiếp với trung vị toàn ngành ngân hàng."),
                ("Diễn giải Định giá & Minh bạch Dữ liệu", "Thay vì đưa ra một con số khô khan, hệ thống sinh tự động 4 câu nhận định tiếng Việt giải thích vì sao cổ phiếu hấp dẫn hoặc cần thận trọng, đi kèm hộp Minh bạch dữ liệu ghi rõ kỳ BCTC, số phiên lịch sử và biên độ bất định."),
                ("Công cụ Tính Kế hoạch & Rủi ro (Investment Calculator)", "Người dùng nhập giá dự kiến mua, số vốn dự kiến (từ 1 triệu đồng) và chọn chế độ Cắt lỗ (Tự động theo mã ATR 14 hoặc Tự chọn % cố định). Hệ thống lập tức tính điểm Stop Loss, Chốt lời mục tiêu, Tỷ lệ Lời/Lỗ (R:R), khối lượng lô 100 CP HOSE và cho phép lưu thẳng vào Danh mục."),
            ],
            "Với các mã đang giao dịch cao hơn giá trị hợp lý (ví dụ STB), công cụ tự động kẹp tỷ lệ R:R về 0.0:1 và hiển thị cảnh báo 'Không có biên an toàn' thay vì hiển thị con số âm gây hiểu nhầm cho người mới.",
        ),
        (
            "3.8.4. Màn hình 4 — Quản lý Danh mục & Gợi ý Phân bổ Tự động (Portfolio)",
            "Giải quyết hai tình huống thực tế nhất của người dùng: (1) đã có sẵn cổ phiếu đang giữ và muốn kiểm soát rủi ro; hoặc (2) đang có sẵn một khoản tiền mặt (từ 2 triệu đồng) và muốn biết nên chia tiền mua những mã nào.",
            [
                ("Phân hệ Danh mục của tôi (Holdings)", "Cho phép thêm, sửa, xóa các mã đang nắm giữ (Số lượng CP, Giá vốn trung bình) và lưu bền vững trên trình duyệt (LocalStorage). Hiển thị tổng giá trị tài sản, tổng Lãi/Lỗ tạm tính, khoảng cách % tới ngưỡng cắt lỗ ATR(14), biểu đồ tròn phân bổ tỷ trọng và cảnh báo Rủi ro Tập trung khi 1 mã vượt 40% danh mục."),
                ("Nút Dùng thử danh mục mẫu 3 mã", "Xử lý trạng thái rỗng cực kỳ thân thiện: người dùng lần đầu vào app hoặc giảng viên đang chấm demo chỉ cần bấm 1 nút là nạp ngay danh mục mẫu 3 ngân hàng để trải nghiệm toàn bộ biểu đồ và cảnh báo."),
                ("Phân hệ Gợi ý Phân bổ Tự động (Smart Portfolio Builder)", "Người dùng nhập số vốn (chấp nhận từ 2 triệu đồng trở lên) và chọn 1 trong 3 khẩu vị rủi ro (An toàn / Cân bằng / Tăng trưởng — liên kết trực tiếp với kết quả phân cụm K-Means). Hệ thống áp dụng thuật toán phân bổ tham lam đảm bảo mỗi mã được chọn đều mua đủ ít nhất 1 lô 100 CP HOSE, kèm mức cắt lỗ và lãi/lỗ dự kiến."),
            ],
            "Trường hợp người dùng nhập số vốn quá nhỏ so với thị giá của nhóm cổ phiếu có giá cao (ví dụ 2 triệu đồng không đủ mua 100 CP VCB), thuật toán tự động ưu tiên lọc sang các ngân hàng có thị giá phù hợp (10.000đ – 19.000đ) để luôn tạo ra kế hoạch giải ngân khả thi.",
        ),
        (
            "3.8.5. Màn hình 5 — Danh sách Theo dõi & Cảnh báo Hành động (Watchlist)",
            "Giúp nhà đầu tư không bỏ lỡ cơ hội khi các cổ phiếu ngân hàng yêu thích chưa nằm trong vùng mua ở thời điểm hiện tại nhưng có thể điều chỉnh về vùng giá hấp dẫn trong những phiên tới.",
            [
                ("Quản lý danh sách quan tâm 1 chạm", "Gắn/bỏ dấu sao từ bất kỳ màn hình nào (Khám phá, Quick Drawer, Chi tiết mã); cung cấp nút 'Thêm Top 3 mã hấp dẫn' khi danh sách còn trống."),
                ("Cập nhật biến động 5 phiên & Cảnh báo thông minh", "Mỗi dòng cổ phiếu hiển thị biến động giá 5 phiên gần nhất, thay đổi định giá và nhãn cảnh báo hành động cụ thể như 'Vào vùng mua tham chiếu', 'Định giá cao cần thận trọng' hoặc 'Biến động mạnh chú ý cắt lỗ'."),
            ],
            "Bấm vào bất kỳ mã nào trong Watchlist sẽ mở ngay Ngăn xem nhanh để kiểm tra biểu đồ và tính kế hoạch mua mà không cần chuyển trang.",
        ),
        (
            "3.8.6. Màn hình 6 — Quét Tín hiệu Kỹ thuật Tự động (5-EMA + MACD & Quản trị Vốn)",
            "Bổ trợ hoàn hảo cho định giá cơ bản: xác định chính xác thời điểm dòng tiền kỹ thuật quay lại theo bộ quy tắc 3 điều kiện chặt chẽ và tính toán khối lượng vào lệnh chuẩn xác theo tỷ lệ % rủi ro tài khoản.",
            [
                ("Hỗ trợ linh hoạt 2 nguồn dữ liệu ngành Ngân hàng", "Chuyển đổi mượt mà giữa 'API Ngân hàng HOSE (Trực tuyến)' và 'Nạp File Tĩnh (.CSV / .JSON)' kèm nút tải sẵn file mẫu .CSV và .JSON của mã CTG để kiểm thử ngay trong 1 cú nhấp."),
                ("Bảng cấu hình quản trị vốn linh hoạt", "Cho phép tùy chỉnh Tổng vốn (VND), % Rủi ro tối đa trên mỗi lệnh (0.25% – 10%), Tỷ lệ R:R mục tiêu (tối thiểu 1:2), phương pháp đặt SL (EMA 50 / ATR 14 / Đáy-Đỉnh 10 nến) và tùy chọn bật/tắt làm tròn lô 100 CP HOSE."),
                ("Khung Checklist 3 điều kiện nến gần nhất", "Hiển thị rõ từng điều kiện Đạt (tick xanh) hay Chưa đạt (dấu x) cho cả chiều MUA và chiều BÁN tại phiên đóng cửa mới nhất, giúp người dùng hiểu minh bạch lý do có hay chưa có tín hiệu."),
                ("Biểu đồ đồng bộ 2 tầng có Phóng to & Soi lệnh", "Tầng trên vẽ Thị giá + 5 đường EMA (10, 20, 50, 100, 200) + mũi tên BUY/SELL + đường ngang Entry/SL/TP; tầng dưới vẽ MACD (MACD, Signal, Histogram). Người dùng có thể kéo chuột trực tiếp trên biểu đồ để phóng to bất kỳ khoảng ngày nào, dùng thanh trượt toàn lịch sử (Brush) hoặc bấm nút 'Soi lệnh' để zoom sát ±35 phiên quanh tín hiệu đang chọn."),
                ("Bảng Kế hoạch Giao dịch & Xuất CSV", "Liệt kê đầy đủ 7 cột (Thời gian, Loại lệnh, Entry, Stop Loss, Take Profit, Khối lượng, Rủi ro dự kiến), bấm vào dòng nào là chiếu đường Entry/SL/TP của lệnh đó lên biểu đồ, kèm nút 'Xuất bảng CSV' lưu nhật ký."),
            ],
            "Tự động bắt mọi ngoại lệ: báo lỗi rõ nếu file tải lên thiếu cột OHLCV, cảnh báo mềm nếu dữ liệu < 200 nến (không crash và không sinh tín hiệu giả), tự động kích hoạt cơ chế đệm SL chống lỗi chia cho 0.",
        ),
        (
            "3.8.7. Màn hình 7 — Kiểm chứng Ngược (Backtest), Mô hình AI & Minh bạch Dữ liệu",
            "Xây dựng niềm tin vững chắc trước cả nhà đầu tư thực tế lẫn giảng viên phản biện thông qua số liệu kiểm chứng lịch sử minh bạch và cách giải thích thuật toán gần gũi, dễ hiểu.",
            [
                ("Trình mô phỏng Kiểm chứng Ngược (Backtest)", "Cho phép tùy chỉnh số vốn ban đầu (từ 2 triệu đồng), khoảng ngày kiểm chứng, chế độ cắt lỗ (ATR 14 động / Cố định %) và ngưỡng mua rẻ (%). Hiển thị 4 thẻ KPI (Tổng lợi nhuận, So với Mua & Giữ ngành, Mức sụt giảm nặng nhất, Tỷ lệ kèo thắng) và biểu đồ đường cong tăng trưởng so sánh 3 đường (Chiến lược HappiiValue, Ngành Ngân hàng, VN-Index)."),
                ("Tab Mô hình AI (Phương pháp định giá)", "Trình bày quy trình định giá 4 bước bằng ngôn ngữ đời thường, so sánh thanh Độ chính xác (%) của 5 mô hình học máy, giải thích ngắn gọn bản chất từng thuật toán và lý do Ridge Regression (L2) được chọn làm mô hình chính thức."),
                ("Hộp thoại Minh bạch Dữ liệu & Cập nhật Live", "Đặt cố định ở góc dưới Sidebar để người dùng kiểm tra bất cứ lúc nào: công khai 2 nguồn API (DNSE/VNDIRECT & Vietcap IQ), 4 bằng chứng tin cậy, nút 'Cập nhật Live mới nhất từ sàn HOSE' và nút 'Khôi phục mốc báo cáo'."),
            ],
            "Mọi kết quả trên Backtest và Mô hình AI đều đính kèm ghi chú minh bạch rằng hiệu suất quá khứ không đảm bảo lợi nhuận tương lai và ứng dụng không thực hiện đặt lệnh giao dịch.",
        ),
    ]

    blocks = [
        """
  <h2 id="sec-3-8" data-toc="2" data-title="3.8. Thiết kế chi tiết luồng tương tác và trạng thái của 7 màn hình Web App">
    3.8. Thiết kế chi tiết luồng tương tác và trạng thái của 7 màn hình Web App
  </h2>
  <p>
    Để đảm bảo giao diện ứng dụng thực sự dễ sử dụng, có luồng thao tác mạch lạc và không bỏ sót các tình huống ngoại lệ khi người dùng
    trải nghiệm thực tế, nhóm xây dựng đặc tả chi tiết cho từng màn hình trong 7 màn hình chức năng của HappiiValue v2 dưới đây.
  </p>
"""
    ]

    for title, purpose, comps, handling in screens:
        comp_rows = "".join(
            f"<tr><td><strong>{name}</strong></td><td>{desc}</td></tr>" for name, desc in comps
        )
        blocks.append(f"""
  <h3>{title}</h3>
  <p><strong>Mục đích khi người dùng tìm đến:</strong> {purpose}</p>
  <table class="std-table compact">
    <thead>
      <tr>
        <th style="width: 30%;">Thành phần giao diện</th>
        <th style="width: 70%;">Nội dung hiển thị &amp; vai trò hỗ trợ quyết định</th>
      </tr>
    </thead>
    <tbody>{comp_rows}</tbody>
  </table>
  <p><strong>Luồng tương tác &amp; xử lý trạng thái ngoại lệ:</strong> {handling}</p>
""")

    blocks.append("""
  <h2 id="sec-3-9" data-toc="2" data-title="3.9. Tổ chức cấu trúc mã nguồn và quản lý lưu trữ trạng thái hệ thống">
    3.9. Tổ chức cấu trúc mã nguồn và quản lý lưu trữ trạng thái hệ thống
  </h2>
  <p>
    Nhằm đảm bảo khả năng bảo trì, nâng cấp độc lập từng phân hệ và thuận tiện cho Hội đồng kiểm tra mã nguồn, dự án HappiiValue v2
    được tổ chức theo cấu trúc thư mục tách biệt rõ ràng giữa dữ liệu, lõi học máy, module phân tích kỹ thuật, máy chủ API, giao diện người
    dùng và kiểm thử tự động như trình bày tại Bảng 3.6.
  </p>
  <div class="table-caption" id="tbl-3-6" data-lot="Bảng 3.6: Cấu trúc tổ chức thư mục và vai trò của từng phân hệ mã nguồn dự án HappiiValue v2">
    Bảng 3.6: Cấu trúc tổ chức thư mục và vai trò của từng phân hệ mã nguồn dự án HappiiValue v2
  </div>
  <table class="std-table compact">
    <thead>
      <tr>
        <th style="width: 30%;">Thư mục / Tập tin</th>
        <th style="width: 22%;">Phân hệ</th>
        <th style="width: 48%;">Vai trò kỹ thuật và luồng kết nối</th>
      </tr>
    </thead>
    <tbody>
      <tr><td><code>data/raw/*.csv</code></td><td>Dữ liệu gốc</td><td>Lưu trữ bản sao dữ liệu thô tải trực tiếp từ API DNSE/VNDIRECT (OHLCV 18 ngân hàng + VN-Index) và Vietcap IQ (BCTC quý).</td></tr>
      <tr><td><code>data/processed/hose_banks_clean.csv</code></td><td>Dữ liệu sạch</td><td>Tập dữ liệu đã làm sạch (hơn 25.800 dòng × 45 cột), áp dụng độ trễ 45 ngày, chuẩn hóa chia tách và chia tập thời gian.</td></tr>
      <tr><td><code>src/data_loader.py</code></td><td>Thu thập dữ liệu</td><td>Kết nối API công khai miễn phí có cơ chế dự phòng tự động giữa DNSE và VNDIRECT; hỗ trợ nạp thêm mã ngân hàng mới.</td></tr>
      <tr><td><code>src/preprocessing.py</code></td><td>Tiền xử lý &amp; FE</td><td>Thực hiện merge_asof lùi 45 ngày, Winsorization 1%–99%, tính đặc trưng trễ Lag_1/MA5/MA20/ATR(14) chống rò rỉ dữ liệu.</td></tr>
      <tr><td><code>src/models.py</code></td><td>Huấn luyện ML</td><td>Huấn luyện 5 mô hình hồi quy (Pipeline + GridSearchCV TimeSeriesSplit) &amp; K-Means (K=3), xuất 6 file <code>models/*.pkl</code>.</td></tr>
      <tr><td><code>src/valuation.py</code></td><td>Động cơ Định giá</td><td>Nạp trực tiếp <code>valuation_model.pkl</code> và <code>valuation_rf_model.pkl</code> bằng <code>joblib.load()</code> để chấm điểm &amp; sinh giải thích.</td></tr>
      <tr><td><code>src/risk_management.py</code></td><td>Quản trị rủi ro</td><td>Tính điểm Cắt lỗ động ATR(14) và cố định %, tỷ lệ R:R (kẹp &ge; 0) và khối lượng lô chẵn 100 CP sàn HOSE.</td></tr>
      <tr><td><code>src/backtester.py</code></td><td>Kiểm chứng ngược</td><td>Mô phỏng Walk-Forward sát sàn HOSE (phí mua 0.15%, bán 0.25%, T+2.5, co giãn vị thế cho tài khoản nhỏ từ 2 triệu).</td></tr>
      <tr><td><code>src/ta_signals/ingestion.py</code></td><td>Module TA (Tầng 1)</td><td>Đọc &amp; kiểm tra OHLCV từ API HOSE và file tĩnh <code>.csv</code>/<code>.json</code>; lọc NaN, khử trùng lặp, kiểm tra &ge; 200 nến.</td></tr>
      <tr><td><code>src/ta_signals/indicators.py</code></td><td>Module TA (Tầng 2)</td><td>Tính chuẩn xác 5 đường EMA (10, 20, 50, 100, 200), MACD (12, 26, 9) và ATR (14) Wilder.</td></tr>
      <tr><td><code>src/ta_signals/strategy.py</code></td><td>Module TA (Tầng 3)</td><td>Quét đúng 3 điều kiện đồng thời cho BUY &amp; SELL và tạo bảng kiểm tra chẩn đoán nến đóng cửa gần nhất.</td></tr>
      <tr><td><code>src/ta_signals/risk_sizing.py</code></td><td>Module TA (Tầng 4)</td><td>Tính SL kỹ thuật (EMA50/ATR/Swing), TP theo R:R (&ge; 1:2), Position Sizing theo % rủi ro và bảo vệ chia cho 0.</td></tr>
      <tr><td><code>webapp/backend/main.py</code></td><td>Backend FastAPI</td><td>Cung cấp 14 API RESTful JSON xác thực bằng Pydantic và phục vụ trực tiếp gói giao diện React đã biên dịch.</td></tr>
      <tr><td><code>webapp/frontend/src/components/</code></td><td>Frontend React</td><td>13 component giao diện (Dashboard, Screener, StockDetail, QuickDrawer, Portfolio, Watchlist, TechnicalSignals, Backtest, Methodology...).</td></tr>
      <tr><td><code>notebooks/01..04_*.ipynb</code></td><td>Nghiên cứu ITA202</td><td>4 Jupyter Notebook thực thi sạch 0 lỗi, phủ trọn nội dung Lab 1 đến Lab 8 và sinh 12 biểu đồ chuẩn.</td></tr>
      <tr><td><code>tests/test_ta_signals.py</code></td><td>Kiểm thử tự động</td><td>7 bộ Unit Tests xác minh nạp CSV/JSON, &lt; 200 nến, kích hoạt 3 điều kiện BUY/SELL và chống chia cho 0.</td></tr>
    </tbody>
  </table>
  <p>
    Về mặt lưu trữ trạng thái người dùng trên trình duyệt, danh sách Theo dõi (<code>happii_watchlist</code>) và danh mục Holdings
    (<code>happii_holdings</code>) được lưu an toàn bằng <code>localStorage</code> giúp người dùng không cần đăng ký tài khoản phức tạp
    mà vẫn giữ nguyên dữ liệu cá nhân giữa các lần mở lại ứng dụng.
  </p>
""")

    return "\n".join(blocks)
