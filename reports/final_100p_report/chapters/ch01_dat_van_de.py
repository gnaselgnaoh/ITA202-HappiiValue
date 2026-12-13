"""Chương 1: Đặt vấn đề và Bối cảnh Bài toán."""

from __future__ import annotations


def render_ch01() -> str:
    return """
<section class="chapter" id="ch1">
  <h1 class="chapter-title" id="sec-1" data-toc="1" data-title="CHƯƠNG 1: ĐẶT VẤN ĐỀ VÀ BỐI CẢNH BÀI TOÁN">
    CHƯƠNG 1: ĐẶT VẤN ĐỀ VÀ BỐI CẢNH BÀI TOÁN
  </h1>

  <h2 id="sec-1-1" data-toc="2" data-title="1.1. Bối cảnh thị trường chứng khoán Việt Nam và ngành Ngân hàng HOSE">
    1.1. Bối cảnh thị trường chứng khoán Việt Nam và ngành Ngân hàng HOSE
  </h2>
  <p>
    Giai đoạn 2021–2026 đánh dấu bước chuyển mình mạnh mẽ của thị trường chứng khoán Việt Nam cả về quy mô vốn hóa lẫn
    mức độ tham gia của nhà đầu tư cá nhân trong nước. Từ một kênh đầu tư còn tương đối mới mẻ, chứng khoán đã trở thành
    kênh tích lũy tài sản phổ biến bên cạnh gửi tiết kiệm ngân hàng và bất động sản. Tuy nhiên, sự gia tăng nhanh chóng về
    số lượng tài khoản cá nhân cũng kéo theo một thực tế rõ nét: phần lớn nhà đầu tư mới (F0) lẫn nhà đầu tư bán chuyên
    đều thiếu công cụ định lượng đáng tin cậy để đánh giá giá trị nội tại của doanh nghiệp trước khi ra quyết định mua bán.
  </p>
  <p>
    Trên Sở Giao dịch Chứng khoán Thành phố Hồ Chí Minh (HOSE), nhóm cổ phiếu ngành Ngân hàng luôn giữ vai trò "xương sống"
    của chỉ số VN-Index. Nhóm ngành này sở hữu bốn đặc điểm đặc biệt thuận lợi cho bài toán phân tích dữ liệu định lượng và
    ứng dụng học máy (Machine Learning):
  </p>
  <ul>
    <li><strong>Tỷ trọng vốn hóa và thanh khoản dẫn đầu thị trường:</strong> 18 ngân hàng thương mại niêm yết trên sàn HOSE
      (bao gồm các ngân hàng quốc doanh lớn như VCB, BID, CTG và các ngân hàng thương mại cổ phần năng động như TCB, MBB, ACB,
      VPB, HDB, STB, TPB, VIB, SHB, LPB, MSB, OCB, EIB, SSB, NAB) thường xuyên chiếm trên 30% tổng vốn hóa sàn HOSE, giúp
      giá khớp lệnh phản ánh sát cung cầu thực và hạn chế tối đa tình trạng thao túng giá như ở các mã vốn hóa siêu nhỏ.</li>
    <li><strong>Chuẩn mực báo cáo tài chính đồng nhất:</strong> Khác với doanh nghiệp sản xuất hay bất động sản có nhiều đặc thù
      ghi nhận doanh thu khác nhau, toàn bộ các ngân hàng Việt Nam đều lập báo cáo tài chính theo chuẩn mực Tổ chức tín dụng
      do Ngân hàng Nhà nước và Bộ Tài chính quy định. Các chỉ tiêu như EPS (thu nhập trên mỗi cổ phiếu), BVPS (giá trị sổ sách),
      ROE (tỷ suất sinh lời trên vốn chủ sở hữu), NIM (biên lãi thuần) và CIR (tỷ lệ chi phí trên thu nhập) có thể so sánh trực
      tiếp giữa các ngân hàng trong cùng một mô hình học máy.</li>
    <li><strong>Tính chu kỳ gắn chặt với nền kinh tế:</strong> Giá cổ phiếu ngân hàng phản ánh đồng thời sức khỏe lợi nhuận quý
      và chu kỳ lãi suất – tín dụng, tạo ra các khoảng lệch đáng kể giữa thị giá giao dịch và giá trị hợp lý. Đây chính là cơ hội
      để mô hình định giá phát hiện cổ phiếu bị thị trường định giá thấp (<em>Undervalued</em>).</li>
    <li><strong>Nhu cầu nắm giữ phổ biến của người dùng:</strong> Phần lớn nhà đầu tư cá nhân tại Việt Nam đều nắm giữ ít nhất
      một mã cổ phiếu ngân hàng trong danh mục vì tính an toàn tương đối và mức độ quen thuộc thương hiệu cao.</li>
  </ul>
  <p>
    Chính vì những lý do trên, việc tập trung giải quyết bài toán một cách sâu sắc, chuẩn xác cho <strong>riêng ngành Ngân hàng</strong>
    mang lại giá trị thực tiễn cao hơn nhiều so với việc xây dựng một công cụ dàn trải cho hơn 1.600 mã thuộc đủ mọi ngành nghề
    nhưng lại thiếu độ tin cậy trong từng phép định giá.
  </p>

  <h2 id="sec-1-2" data-toc="2" data-title="1.2. Thực trạng và ba nỗi đau cốt lõi của nhà đầu tư cá nhân">
    1.2. Thực trạng và ba nỗi đau cốt lõi của nhà đầu tư cá nhân
  </h2>
  <p>
    Qua khảo sát thực tế hành vi giao dịch của nhà đầu tư cá nhân và phỏng vấn sơ bộ nhóm sinh viên – người đi làm có tham gia
    thị trường chứng khoán, nhóm nhận thấy rủi ro thua lỗ của số đông không chỉ đến từ biến động thị trường chung mà xuất phát
    trực tiếp từ ba "nỗi đau" mang tính hệ thống trong quy trình ra quyết định:
  </p>

  <h3>1.2.1. Nỗi đau thứ nhất: Mua theo cảm tính, không biết mức giá nào là "rẻ" hay "đắt"</h3>
  <p>
    Phần lớn nhà đầu tư cá nhân ra quyết định mua dựa trên tin đồn trên mạng xã hội, khuyến nghị rời rạc trong các nhóm chat
    hoặc chỉ nhìn vào việc cổ phiếu vừa tăng mạnh trong vài phiên gần nhất. Khi không có một mức <em>Giá trị hợp lý (Fair Value)</em>
    làm điểm neo, người mua rất dễ rơi vào trạng thái mua đuổi ở vùng giá đã phản ánh quá xa nền tảng lợi nhuận thực tế của
    ngân hàng, hoặc ngược lại, bán tháo trong hoảng loạn đúng lúc cổ phiếu đang giao dịch dưới giá trị sổ sách.
  </p>

  <h3>1.2.2. Nỗi đau thứ hai: Mua đúng mã tốt nhưng sai thời điểm và không có kỷ luật cắt lỗ</h3>
  <p>
    Ngay cả khi nhà đầu tư đã chọn được một ngân hàng có nền tảng tài chính lành mạnh và định giá rẻ, việc giải ngân khi xu hướng
    giá ngắn hạn vẫn đang lao dốc mạnh thường dẫn đến tình trạng kẹp vốn kéo dài nhiều tháng. Nghiêm trọng hơn, đa số nhà đầu tư
    không xác định trước điểm cắt lỗ (<em>Stop Loss</em>) và điểm chốt lời (<em>Take Profit</em>) trước khi bấm nút mua. Khi cổ
    phiếu giảm 5%–7%, tâm lý "hy vọng sẽ hồi lại" khiến họ tiếp tục giữ lệnh cho tới khi khoản lỗ phình to thành 25%–40%.
  </p>

  <h3>1.2.3. Nỗi đau thứ ba: Quản trị vốn tùy tiện và thiếu kiểm chứng trên dữ liệu quá khứ</h3>
  <p>
    Nhiều nhà đầu tư có vốn nhỏ (từ 2 triệu đến 50 triệu đồng) hoặc vốn trung bình thường dồn toàn bộ tiền vào một mã duy nhất
    hoặc chia tiền đều một cách cảm tính mà không tính đến độ biến động giá khác nhau giữa từng ngân hàng. Một cổ phiếu có biên độ
    dao động mạnh như SHB hay LPB không thể áp chung một ngưỡng cắt lỗ hay khối lượng lệnh giống hệt cổ phiếu phòng thủ như VCB
    hay ACB. Đồng thời, hầu hết các công cụ khuyến nghị hiện nay chỉ đưa ra lời khuyên "mua/bán" mà không cho người dùng kiểm chứng
    xem nếu áp dụng đúng quy tắc đó trong 1–2 năm quá khứ (đã trừ phí giao dịch, thuế bán và chu kỳ thanh toán T+2.5 của sàn HOSE)
    thì kết quả lời lỗ thực tế ra sao.
  </p>

  <div class="table-caption" id="tbl-1-1" data-lot="Bảng 1.1: So sánh khoảng trống giữa nhu cầu thực tế và các công cụ hiện có">
    Bảng 1.1: So sánh khoảng trống giữa nhu cầu thực tế của nhà đầu tư và các công cụ hiện có
  </div>
  <table class="std-table">
    <thead>
      <tr>
        <th style="width: 24%;">Nhu cầu thực tế của NĐT</th>
        <th style="width: 26%;">Bảng giá / App Công ty CK</th>
        <th style="width: 24%;">Báo cáo phân tích truyền thống</th>
        <th style="width: 26%;">Giải pháp HappiiValue v2</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Biết mức giá hợp lý (Fair Value) theo ngành</td>
        <td>Chỉ hiện P/E, P/B rời rạc, không quy ra mức giá mục tiêu</td>
        <td>Có, nhưng cập nhật chậm (1–2 lần/năm) và rời rạc theo từng mã</td>
        <td><strong>Tự động ước lượng bằng Ridge L2</strong> cho cả 18 ngân hàng + tự thêm mã NH mới</td>
      </tr>
      <tr>
        <td>Canh điểm vào/thoát lệnh theo xu hướng kỹ thuật</td>
        <td>Có biểu đồ TradingView nhưng người dùng phải tự vẽ &amp; tự đọc</td>
        <td>Không hỗ trợ điểm vào lệnh kỹ thuật theo từng phiên</td>
        <td><strong>Tự động quét 5-EMA + MACD</strong> theo 3 điều kiện chặt, có phóng to soi lệnh</td>
      </tr>
      <tr>
        <td>Gợi ý điểm cắt lỗ (SL), chốt lời (TP) &amp; khối lượng CP</td>
        <td>Không có công cụ tính khối lượng theo % rủi ro tài khoản</td>
        <td>Không cá nhân hóa theo số vốn của từng nhà đầu tư</td>
        <td><strong>Tính sẵn SL (ATR/EMA50/Đáy), TP (R:R &ge; 1:2)</strong> và lô 100 CP HOSE từ 2 triệu đồng</td>
      </tr>
      <tr>
        <td>Kiểm chứng hiệu quả trên dữ liệu thật (Backtest)</td>
        <td>Không có</td>
        <td>Không có</td>
        <td><strong>Backtest Walk-Forward</strong> đầy đủ phí 0.15%, thuế/phí bán 0.25% &amp; T+2.5</td>
      </tr>
      <tr>
        <td>Minh bạch nguồn dữ liệu &amp; dễ hiểu cho người mới</td>
        <td>Nhiều bảng số kỹ thuật khó tiếp cận với người mới</td>
        <td>Dài 30–50 trang, nhiều thuật ngữ tài chính chuyên sâu</td>
        <td><strong>Giao diện hướng quyết định</strong>, ẩn thuật ngữ ML phức tạp, công khai nguồn HOSE</td>
      </tr>
    </tbody>
  </table>

  <h2 id="sec-1-3" data-toc="2" data-title="1.3. Chân dung người dùng mục tiêu (User Personas)">
    1.3. Chân dung người dùng mục tiêu (User Personas)
  </h2>
  <p>
    Để tránh rơi vào tình trạng xây dựng một trang web "chỉ trưng bày kết quả mô hình học máy cho giảng viên xem mà người dùng
    thật không biết dùng để làm gì", nhóm xác định rõ hai chân dung người dùng mục tiêu (<em>User Personas</em>) ngay từ giai đoạn
    khởi tạo dự án. Mọi màn hình và chỉ số hiển thị trên ứng dụng đều được kiểm tra ngược lại xem có phục vụ trực tiếp cho hai
    nhóm người dùng này hay không.
  </p>

  <div class="table-caption" id="tbl-1-2" data-lot="Bảng 1.2: Chân dung hai nhóm người dùng mục tiêu của hệ thống HappiiValue v2">
    Bảng 1.2: Chân dung hai nhóm người dùng mục tiêu của hệ thống HappiiValue v2
  </div>
  <table class="std-table">
    <thead>
      <tr>
        <th style="width: 20%;">Tiêu chí</th>
        <th style="width: 40%;">Nhóm 1: Nhà đầu tư mới (F0) / Sinh viên – Nhân viên văn phòng</th>
        <th style="width: 40%;">Nhóm 2: Nhà đầu tư bán chuyên / Giao dịch chủ động</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Quy mô vốn</strong></td>
        <td>Từ 2 triệu đến 50 triệu đồng (tích lũy hàng tháng).</td>
        <td>Từ 100 triệu đến 500+ triệu đồng (quản lý danh mục 3–6 mã).</td>
      </tr>
      <tr>
        <td><strong>Thời gian theo dõi</strong></td>
        <td>Ít thời gian (chỉ xem 10–15 phút vào cuối ngày hoặc cuối tuần).</td>
        <td>Xem đều đặn cuối mỗi phiên giao dịch (30–45 phút/ngày).</td>
      </tr>
      <tr>
        <td><strong>Mục tiêu tìm đến App</strong></td>
        <td>Muốn biết nhanh ngân hàng nào đang rẻ, nền tảng khỏe, với số vốn nhỏ thì nên mua mấy trăm cổ phiếu và cắt lỗ ở giá nào.</td>
        <td>Muốn lọc cổ phiếu định giá hấp dẫn, so sánh 2–4 mã cạnh nhau, quét điểm vào lệnh kỹ thuật 5-EMA + MACD và kiểm chứng chiến lược.</td>
      </tr>
      <tr>
        <td><strong>Rào cản lớn nhất</strong></td>
        <td>Sợ thuật ngữ khó hiểu (R², RMSE, Confusion Matrix, Heatmap); sợ mua xong bị lỗ sâu mà không biết điểm dừng.</td>
        <td>Tốn nhiều thời gian tổng hợp BCTC quý và vẽ thủ công 5 đường EMA, MACD, tính tay khối lượng lệnh theo % rủi ro.</td>
      </tr>
      <tr>
        <td><strong>Tính năng đáp ứng chính</strong></td>
        <td>Tổng quan, Ngăn xem nhanh (Quick Drawer), Phân bổ danh mục tự động (từ 2tr), Cắt lỗ tự động ATR(14).</td>
        <td>Khám phá &amp; So sánh mã, Tab Tín hiệu Kỹ thuật (5-EMA + MACD + Zoom), Danh mục &amp; Cảnh báo cắt lỗ, Kiểm chứng Backtest.</td>
      </tr>
    </tbody>
  </table>

  <h2 id="sec-1-4" data-toc="2" data-title="1.4. Mục tiêu, phạm vi nghiên cứu và đóng góp của dự án">
    1.4. Mục tiêu, phạm vi nghiên cứu và đóng góp của dự án
  </h2>
  <p>
    Đứng trên vai trò của một nhóm chuyên viên phân tích dữ liệu định lượng (<em>Quantitative Data Analyst</em>) tại một công ty
    chứng khoán, nhóm xây dựng dự án <strong>HappiiValue v2</strong> nhằm giải quyết đồng bộ cả hai mục tiêu: (1) đáp ứng toàn diện
    chuẩn học thuật của môn Máy học Cơ bản (ITA202 từ Lab 1 đến Lab 8) và (2) đóng gói thành sản phẩm ứng dụng web thực tế sẵn sàng
    trình bày trước cả Hội đồng Kỹ thuật lẫn Hội đồng Khách hàng.
  </p>

  <h3>1.4.1. Mục tiêu cụ thể</h3>
  <ol>
    <li><strong>Xây dựng bộ dữ liệu sạch, minh bạch từ nguồn miễn phí:</strong> Tự động thu thập dữ liệu giá giao dịch hàng ngày
      (OHLCV) và báo cáo tài chính quý của toàn bộ 18 ngân hàng niêm yết trên sàn HOSE giai đoạn từ tháng 01/2021 đến tháng 11/2026
      (hơn 25.800 dòng dữ liệu sạch), đồng thời hỗ trợ cập nhật trực tuyến (Live Sync) tới phiên mới nhất.</li>
    <li><strong>Huấn luyện, so sánh và tối ưu hóa đa mô hình học máy:</strong> Triển khai đầy đủ 5 mô hình hồi quy (Linear Regression,
      Ridge Regression L2, KNN Regressor, Decision Tree, Random Forest) kèm thuật toán phân cụm K-Means (Lab 5), chống rò rỉ dữ liệu
      nghiêm ngặt và lưu mô hình thành file <code>.pkl</code> để nạp trực tiếp vào ứng dụng web.</li>
    <li><strong>Xây dựng Module gợi ý giao dịch kỹ thuật và quản trị vốn độc lập:</strong> Thiết kế module phân tích kỹ thuật
      tách biệt 4 tầng (<code>src/ta_signals/</code>) tính chuẩn xác 5 đường EMA (10, 20, 50, 100, 200) và MACD (12, 26, 9), quét
      tín hiệu MUA/BÁN theo đúng 3 điều kiện ràng buộc đồng thời và tính khối lượng vào lệnh theo tỷ lệ phần trăm rủi ro tối đa.</li>
    <li><strong>Kiểm chứng thực tế và đóng gói ứng dụng Web hướng quyết định:</strong> Hoàn thiện ứng dụng FastAPI + React với
      7 màn hình trực quan, tích hợp bộ kiểm chứng ngược (Walk-Forward Backtest), công cụ tính kế hoạch rủi ro, quản lý danh mục,
      theo dõi Watchlist và cho phép người dùng tự thêm mã ngân hàng mới ngay trên giao diện.</li>
  </ol>

  <h3>1.4.2. Phạm vi và giới hạn trách nhiệm</h3>
  <p>
    Hệ thống tập trung chuyên sâu vào <strong>Ngành Ngân hàng Việt Nam</strong> (lõi 18 ngân hàng niêm yết trên sàn HOSE và hỗ trợ
    người dùng tự mở rộng thêm các ngân hàng trên HNX/UPCoM như BAB, ABB, KLB, VAB, BVB; hệ thống chủ động từ chối các mã ngoài
    ngành như FPT, HPG để bảo vệ tính chính xác của mô hình định giá theo chuẩn tổ chức tín dụng). Phiên bản hiện tại là công cụ
    hỗ trợ phân tích và quản trị rủi ro mang tính tham khảo, <strong>không kết nối đặt lệnh trực tiếp</strong> với tài khoản giao dịch
    chứng khoán và luôn hiển thị rõ ngày cập nhật dữ liệu, nguồn gốc cũng như biên độ bất định của ước lượng.
  </p>

  <h2 id="sec-1-5" data-toc="2" data-title="1.5. Phân tích chu kỳ ngành Ngân hàng 2021–2026 và các sai lầm đầu tư điển hình">
    1.5. Phân tích chu kỳ ngành Ngân hàng 2021–2026 và các sai lầm đầu tư điển hình
  </h2>
  <p>
    Để hiểu rõ vì sao một mô hình định giá kết hợp kỷ luật cắt lỗ lại quan trọng đối với cổ phiếu ngân hàng Việt Nam, nhóm tiến hành
    phân tích lại bốn pha vận động chính của nhóm cổ phiếu ngân hàng trên sàn HOSE trong giai đoạn gần 6 năm (2021–2026):
  </p>
  <ol>
    <li><strong>Pha tăng trưởng nóng và định giá cao (Năm 2021):</strong> Mặt bằng lãi suất thấp kỷ lục sau đại dịch kích thích dòng tiền
      cá nhân chảy mạnh vào thị trường chứng khoán. Nhiều cổ phiếu ngân hàng giao dịch ở mức P/B từ 2.0x đến 3.0x, vượt xa giá trị sổ sách
      và trung bình nhiều năm. Nhà đầu tư mua đuổi ở vùng đỉnh mà không đối chiếu với giá trị hợp lý đã phải đối mặt với rủi ro điều chỉnh sâu.</li>
    <li><strong>Pha thắt chặt tiền tệ và sụt giảm mạnh (Năm 2022):</strong> Khi lạm phát toàn cầu tăng cao và lãi suất điều hành tăng mạnh,
      áp lực chi phí vốn và trái phiếu doanh nghiệp khiến nhiều mã ngân hàng giảm 30%–50% từ đỉnh. Trong giai đoạn này, những nhà đầu tư không
      đặt mức cắt lỗ động (Stop Loss) đã chịu khoản lỗ nặng kéo dài suốt hơn một năm.</li>
    <li><strong>Pha tích lũy và tái định giá theo chất lượng tài sản (Năm 2023 – 2024):</strong> Mặt bằng lãi suất hạ nhiệt giúp biên lãi thuần
      (NIM) từng bước ổn định trở lại. Thị trường bắt đầu phân hóa rõ rệt giữa các ngân hàng kiểm soát tốt chi phí (CIR thấp, ROE &gt; 18%) và
      các ngân hàng có tốc độ tăng trưởng lợi nhuận chậm hơn. Đây là thời điểm vàng để mô hình định giá cơ bản tìm ra các mã bị định giá rẻ.</li>
    <li><strong>Pha tăng trưởng chọn lọc và bứt phá đỉnh mới (Năm 2025 – 2026):</strong> Lợi nhuận sau thuế và giá trị sổ sách (BVPS) của nhiều
      ngân hàng lớn như CTG, BID, MBB, ACB, VCB liên tục mở rộng vượt đỉnh lịch sử cũ, đòi hỏi mô hình học máy phải có khả năng ngoại suy tuyến
      tính hợp lý (như Ridge Regression L2) thay vì bị đóng khung trong biên giá cũ.</li>
  </ol>

  <h3>1.5.1. Bốn sai lầm định lượng phổ biến cần hệ thống ngăn chặn</h3>
  <div class="table-caption" id="tbl-1-3" data-lot="Bảng 1.3: Bốn sai lầm phổ biến của nhà đầu tư cá nhân và cơ chế phòng ngừa trên HappiiValue v2">
    Bảng 1.3: Bốn sai lầm phổ biến của nhà đầu tư cá nhân và cơ chế phòng ngừa trên HappiiValue v2
  </div>
  <table class="std-table">
    <thead>
      <tr>
        <th style="width: 22%;">Sai lầm thực tế</th>
        <th style="width: 39%;">Hệ quả tài chính minh họa</th>
        <th style="width: 39%;">Cơ chế ngăn chặn trên HappiiValue v2</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>1. Mua đuổi mã đang đắt</strong></td>
        <td>Mua cổ phiếu đang giao dịch cao hơn giá trị hợp lý 30%–50%; khi lợi nhuận quý không đột biến, giá điều chỉnh mạnh gây lỗ ngay từ tuần đầu.</td>
        <td>Hiển thị rõ tín hiệu <em>Thận trọng</em>, biên an toàn âm và kẹp tỷ lệ R:R về <code>0.0:1</code> kèm cảnh báo <em>"Không có biên an toàn"</em>.</td>
      </tr>
      <tr>
        <td><strong>2. Áp chung 1 mức cắt lỗ cố định cho mọi mã</strong></td>
        <td>Đặt cắt lỗ cứng -5% cho mã biến động mạnh như SHB dễ bị quét cắt lỗ ngay trong nhịp rung lắc bình thường rồi giá bật tăng lại.</td>
        <td>Tính mức cắt lỗ động <strong>ATR(14)</strong> riêng theo độ rung lắc của từng ngân hàng (kẹp an toàn từ -4% đến -12%).</td>
      </tr>
      <tr>
        <td><strong>3. Dồn toàn bộ vốn vào 1 cổ phiếu (All-in)</strong></td>
        <td>Khi mã duy nhất gặp tin tức bất lợi bất ngờ, toàn bộ tài khoản sụt giảm mạnh khiến nhà đầu tư mất bình tĩnh và bán đáy.</td>
        <td>Cảnh báo <strong>Rủi ro Tập trung</strong> khi 1 mã vượt 40% danh mục và cung cấp công cụ Phân bổ Danh mục tự động từ 2 triệu đồng.</td>
      </tr>
      <tr>
        <td><strong>4. Vào lệnh theo 1 chỉ báo đơn lẻ bị nhiễu</strong></td>
        <td>Chỉ thấy giá cắt lên MA5 liền mua vào giữa xu hướng giảm dài hạn, dẫn đến liên tiếp dính bẫy tăng giả (<em>Bull Trap</em>).</td>
        <td>Module kỹ thuật <strong>5-EMA + MACD</strong> yêu cầu đồng thời cả 3 điều kiện chặt (vị thế 5 EMA + cắt &amp; dốc 3 EMA + đảo chiều MACD).</td>
      </tr>
    </tbody>
  </table>

  <h2 id="sec-1-6" data-toc="2" data-title="1.6. Đặc tả yêu cầu chức năng và phi chức năng của hệ thống">
    1.6. Đặc tả yêu cầu chức năng và phi chức năng của hệ thống
  </h2>
  <p>
    Từ bài toán nghiệp vụ và chân dung người dùng mục tiêu, nhóm tổng hợp bộ yêu cầu chức năng (<em>Functional Requirements</em> — Bảng 1.4)
    và yêu cầu phi chức năng (<em>Non-Functional Requirements</em> — Bảng 1.5) làm chuẩn nghiệm thu xuyên suốt quá trình phát triển và kiểm thử.
  </p>

  <div class="table-caption" id="tbl-1-4" data-lot="Bảng 1.4: Danh sách 12 yêu cầu chức năng cốt lõi (FR01 – FR12) của hệ thống HappiiValue v2">
    Bảng 1.4: Danh sách 12 yêu cầu chức năng cốt lõi (FR01 – FR12) của hệ thống HappiiValue v2
  </div>
  <table class="std-table compact">
    <thead>
      <tr>
        <th style="width: 10%;">Mã YC</th>
        <th style="width: 24%;">Nhóm chức năng</th>
        <th style="width: 66%;">Mô tả yêu cầu chi tiết</th>
      </tr>
    </thead>
    <tbody>
      <tr><td class="center"><strong>FR01</strong></td><td>Thu thập dữ liệu</td><td>Tự động tải giá OHLCV lịch sử và BCTC quý từ các API công khai miễn phí (DNSE, VNDIRECT, Vietcap IQ) cho 18 ngân hàng HOSE.</td></tr>
      <tr><td class="center"><strong>FR02</strong></td><td>Cập nhật trực tuyến</td><td>Cho phép người dùng bấm 1 nút cập nhật dữ liệu mới nhất từ sàn HOSE và khôi phục lại mốc báo cáo chuẩn khi cần đối chiếu.</td></tr>
      <tr><td class="center"><strong>FR03</strong></td><td>Định giá bằng AI (.pkl)</td><td>Nạp trực tiếp mô hình đã huấn luyện (Ridge L2 &amp; RF Band) để ước lượng Giá trị hợp lý, dải bất định và phân loại MUA / GIỮ / THẬN TRỌNG.</td></tr>
      <tr><td class="center"><strong>FR04</strong></td><td>Sàng lọc &amp; So sánh</td><td>Cho phép tìm kiếm nhanh (<code>Ctrl+K</code>), lọc theo nhiều tiêu chí (Định giá, Xu hướng, Rủi ro) và so sánh 2–4 ngân hàng song song.</td></tr>
      <tr><td class="center"><strong>FR05</strong></td><td>Mở rộng mã Ngân hàng</td><td>Cho phép người dùng tự thêm mã ngân hàng Việt Nam ngoài 18 mã gốc; tự động kiểm tra chuẩn ngành Ngân hàng và từ chối mã ngoài ngành.</td></tr>
      <tr><td class="center"><strong>FR06</strong></td><td>Chấm điểm &amp; Giải thích</td><td>Chấm điểm Sức khỏe Tài chính 4 trụ cột (/100) và diễn giải định giá bằng tiếng Việt dễ hiểu kèm chỉ báo chất lượng dữ liệu.</td></tr>
      <tr><td class="center"><strong>FR07</strong></td><td>Tính kế hoạch rủi ro</td><td>Nhận giá mua &amp; số vốn đầu vào, trả về điểm Cắt lỗ (ATR 14 / cố định %), điểm Chốt lời, tỷ lệ R:R và khối lượng lô 100 CP HOSE.</td></tr>
      <tr><td class="center"><strong>FR08</strong></td><td>Quản lý Danh mục</td><td>Theo dõi danh mục Holdings, tính lãi/lỗ, khoảng cách tới cắt lỗ, biểu đồ tỷ trọng và phát cảnh báo rủi ro tập trung.</td></tr>
      <tr><td class="center"><strong>FR09</strong></td><td>Phân bổ tự động</td><td>Tự động đề xuất danh mục phân bổ theo số vốn (tối thiểu 2 triệu đồng) và 3 mức khẩu vị rủi ro dựa trên phân cụm K-Means.</td></tr>
      <tr><td class="center"><strong>FR10</strong></td><td>Theo dõi Watchlist</td><td>Lưu trữ danh sách cổ phiếu quan tâm, cập nhật biến động 5 phiên và hiển thị cảnh báo hành động cụ thể.</td></tr>
      <tr><td class="center"><strong>FR11</strong></td><td>Tín hiệu 5-EMA + MACD</td><td>Hỗ trợ API HOSE và upload file <code>.csv</code>/<code>.json</code>; tính 5 EMA &amp; MACD; quét 3 điều kiện MUA/BÁN; tính Position Sizing theo % rủi ro; biểu đồ phóng to &amp; xuất CSV.</td></tr>
      <tr><td class="center"><strong>FR12</strong></td><td>Kiểm chứng Backtest</td><td>Mô phỏng đầu tư Walk-Forward sát sàn HOSE (phí mua 0.15%, bán 0.25%, lô 100 CP, T+2.5) so sánh với Ngành Ngân hàng và VN-Index.</td></tr>
    </tbody>
  </table>

  <div class="table-caption" id="tbl-1-5" data-lot="Bảng 1.5: Yêu cầu phi chức năng (NFR01 – NFR06) bảo đảm chất lượng vận hành sản phẩm">
    Bảng 1.5: Yêu cầu phi chức năng (NFR01 – NFR06) bảo đảm chất lượng vận hành sản phẩm
  </div>
  <table class="std-table compact">
    <thead>
      <tr>
        <th style="width: 12%;">Mã YC</th>
        <th style="width: 22%;">Tiêu chí chất lượng</th>
        <th style="width: 66%;">Chỉ tiêu cam kết của hệ thống</th>
      </tr>
    </thead>
    <tbody>
      <tr><td class="center"><strong>NFR01</strong></td><td>Tốc độ phản hồi</td><td>Các API đọc định giá, lọc mã và tính rủi ro phản hồi dưới 150ms nhờ nạp sẵn mô hình <code>.pkl</code> trong bộ nhớ.</td></tr>
      <tr><td class="center"><strong>NFR02</strong></td><td>Tính dễ hiểu (Usability)</td><td>Tuyệt đối không hiển thị bảng ma trận nhầm lẫn, Boxplot, Heatmap hay siêu tham số ML thô trên màn hình người dùng cuối.</td></tr>
      <tr><td class="center"><strong>NFR03</strong></td><td>Tính minh bạch</td><td>Mọi màn hình định giá đều ghi rõ ngày chốt dữ liệu, nguồn API, kỳ BCTC, biên độ bất định và tuyên bố không đặt lệnh giao dịch.</td></tr>
      <tr><td class="center"><strong>NFR04</strong></td><td>Độ bền trước ngoại lệ</td><td>Không crash khi gặp file thiếu cột, dữ liệu NaN, chuỗi &lt; 200 nến, giá phẳng (Entry == SL) hoặc tài khoản vốn nhỏ 2 triệu đồng.</td></tr>
      <tr><td class="center"><strong>NFR05</strong></td><td>Khả năng tái lập</td><td>Toàn bộ 4 Jupyter Notebook và bộ kiểm thử đơn vị chạy lại từ đầu đến cuối cho kết quả ổn định với <code>random_state=42</code>.</td></tr>
      <tr><td class="center"><strong>NFR06</strong></td><td>Khởi chạy đơn giản</td><td>Đóng gói hoàn chỉnh để chạy toàn bộ Backend + Frontend chỉ bằng một câu lệnh duy nhất (<code>./run_app.sh</code>).</td></tr>
    </tbody>
  </table>

  <h2 id="sec-1-7" data-toc="2" data-title="1.7. Giải đáp các câu hỏi thực tế phổ biến của người dùng khi tiếp cận hệ thống">
    1.7. Giải đáp các câu hỏi thực tế phổ biến của người dùng khi tiếp cận hệ thống
  </h2>
  <p>
    Trong quá trình lấy ý kiến phản hồi sớm từ người dùng thử nghiệm (những người chưa có nhiều kinh nghiệm về phân tích định lượng),
    nhóm tổng hợp 6 câu hỏi phổ biến nhất và thiết kế sản phẩm để trả lời trực diện ngay trên giao diện:
  </p>
  <ol>
    <li><strong>Hệ thống dự báo theo ngày, theo tháng hay theo năm?</strong> Dữ liệu giá đầu vào được thu thập theo từng <em>ngày (phiên giao dịch)</em>.
      Trong đó, nhánh Học máy tổng hợp (Lab 2–8) và bộ lọc 5-EMA + MACD đánh giá biến động theo từng phiên giao dịch; còn nhánh Định giá cơ bản trên Web
      cập nhật Giá trị hợp lý theo từng quý BCTC và so sánh hàng ngày với thị giá để hỗ trợ đầu tư trung hạn (vài tuần đến vài tháng).</li>
    <li><strong>Tại sao đường Giá trị hợp lý (màu xanh đứt nét) lại đi ngang theo hình bậc thang thay vì uốn lượn như giá cổ phiếu?</strong>
      Vì doanh nghiệp ngân hàng 3 tháng mới công bố báo cáo tài chính một lần. Trong suốt một quý, nền tảng tài chính chưa đổi nên giá trị ước tính đi ngang;
      khi có BCTC quý mới (sau độ trễ công bố 45 ngày), đường xanh lập tức "nhảy bậc" lên hoặc xuống phản ánh sức khỏe mới của ngân hàng.</li>
    <li><strong>Vì sao có những mã mà đường Giá trị hợp lý nằm xa thị giá thực tế?</strong> Trong đầu tư giá trị, khoảng cách giữa thị giá và giá trị hợp lý
      không phải là "lỗi dự đoán" mà chính là <em>Biên an toàn (Upside)</em> — cho thấy thị trường đang bán cổ phiếu đó rẻ hơn (hoặc đắt hơn) so với năng lực sinh lời thực tế.</li>
    <li><strong>Số vốn nhỏ từ 2 triệu đồng có sử dụng được công cụ không?</strong> Có. Cả Công cụ Tính Kế hoạch Rủi ro, Gợi ý Phân bổ Danh mục tự động lẫn
      trình Kiểm chứng Backtest đều hỗ trợ vốn tối thiểu từ 2 triệu đồng và tự động làm tròn theo lô chẵn 100 cổ phiếu của sàn HOSE.</li>
    <li><strong>Cắt lỗ động ATR(14) khác gì cắt lỗ cố định -7%?</strong> Cắt lỗ cố định áp chung một mức -7% cho mọi mã dễ bị quét lệnh oan ở mã rung lắc mạnh.
      Ngược lại, ATR(14) đo độ dao động trung bình 14 phiên gần nhất của từng ngân hàng rồi tự đặt ngưỡng cắt lỗ rộng hơn cho mã biến động lớn và hẹp hơn cho mã ổn định.</li>
    <li><strong>Nếu người dùng muốn theo dõi một ngân hàng chưa có trong 18 mã HOSE thì sao?</strong> Người dùng chỉ cần bấm nút <em>Thêm mã Ngân hàng mới</em>
      ngay trên thanh bên trái, nhập mã ngân hàng Việt Nam bất kỳ (ví dụ BAB, ABB, KLB) — hệ thống sẽ tự tải giá và BCTC quý, kiểm tra đúng ngành Ngân hàng và định giá trong khoảng 4 giây.</li>
  </ol>

  <h2 id="sec-1-8" data-toc="2" data-title="1.8. Phân tích định vị sản phẩm HappiiValue v2 so với các giải pháp trên thị trường">
    1.8. Phân tích định vị sản phẩm HappiiValue v2 so với các giải pháp trên thị trường
  </h2>
  <p>
    Trên thị trường tài chính Việt Nam hiện nay tồn tại nhiều nền tảng dữ liệu phổ biến như bảng giá công ty chứng khoán, cổng thông tin
    tài chính tổng hợp (FireAnt, CafeF, Vietstock) và các nền tảng biểu đồ kỹ thuật (TradingView). Tuy nhiên, mỗi nền tảng đều phục vụ một
    mảnh ghép rời rạc khiến nhà đầu tư cá nhân phải tự mở 3–4 công cụ cùng lúc và tự tính tay khối lượng lệnh. Bảng 1.6 xác định rõ vị thế
    khác biệt của HappiiValue v2.
  </p>
  <div class="table-caption" id="tbl-1-6" data-lot="Bảng 1.6: Định vị sản phẩm HappiiValue v2 so với các nhóm công cụ phổ biến tại Việt Nam">
    Bảng 1.6: Định vị sản phẩm HappiiValue v2 so với các nhóm công cụ phổ biến tại Việt Nam
  </div>
  <table class="std-table compact">
    <thead>
      <tr>
        <th style="width: 24%;">Tiêu chí trải nghiệm</th>
        <th style="width: 24%;">Cổng tin &amp; Bảng giá CK</th>
        <th style="width: 24%;">Nền tảng Biểu đồ (TradingView)</th>
        <th style="width: 28%;">HappiiValue v2 (Nhóm Happii)</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Ước lượng Giá trị hợp lý (Fair Value) tự động</td>
        <td>Không có sẵn mô hình AI định giá theo nhóm ngành</td>
        <td>Không hỗ trợ định giá từ BCTC chuẩn VAS Việt Nam</td>
        <td><strong>Có sẵn</strong> bằng mô hình Ridge L2 &amp; biên độ tin cậy RF</td>
      </tr>
      <tr>
        <td>Quét tín hiệu 5-EMA + MACD tự động</td>
        <td>Không có bộ lọc đa điều kiện đồng thời</td>
        <td>Người dùng phải tự viết mã Pine Script trả phí</td>
        <td><strong>Tích hợp miễn phí</strong>, hỗ trợ API HOSE &amp; Upload CSV/JSON</td>
      </tr>
      <tr>
        <td>Tính điểm Cắt lỗ, Chốt lời &amp; Lô 100 CP HOSE</td>
        <td>Không tính tự động khối lượng theo % rủi ro vốn</td>
        <td>Chỉ đo khoảng cách giá thủ công trên biểu đồ</td>
        <td><strong>Tự động 100%</strong> theo ATR(14) / EMA50 &amp; vốn từ 2 triệu</td>
      </tr>
      <tr>
        <td>Mức độ thân thiện với nhà đầu tư mới (F0)</td>
        <td>Quá nhiều thông tin dàn trải, dễ gây nhiễu</td>
        <td>Giao diện chuyên sâu kỹ thuật, khó tiếp cận ban đầu</td>
        <td><strong>Tối giản, hướng quyết định</strong>, giải thích tiếng Việt dễ hiểu</td>
      </tr>
    </tbody>
  </table>
</section>
"""
