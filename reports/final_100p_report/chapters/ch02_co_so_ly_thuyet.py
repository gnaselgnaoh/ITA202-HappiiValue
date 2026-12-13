"""Chương 2: Cơ sở Lý thuyết và Hướng giải Bài toán."""

from __future__ import annotations


def render_ch02() -> str:
    return """
<section class="chapter page-break" id="ch2">
  <h1 class="chapter-title" id="sec-2" data-toc="1" data-title="CHƯƠNG 2: CƠ SỞ LÝ THUYẾT VÀ HƯỚNG GIẢI BÀI TOÁN">
    CHƯƠNG 2: CƠ SỞ LÝ THUYẾT VÀ HƯỚNG GIẢI BÀI TOÁN
  </h1>

  <h2 id="sec-2-1" data-toc="2" data-title="2.1. Cách tiếp cận tổng thể: Kết hợp Định giá AI và Kỹ thuật 5-EMA + MACD">
    2.1. Cách tiếp cận tổng thể: Kết hợp Định giá AI và Kỹ thuật 5-EMA + MACD
  </h2>
  <p>
    Một trong những điểm khác biệt cốt lõi của dự án HappiiValue v2 là không phụ thuộc vào một phương pháp đơn lẻ. Trong đầu tư
    thực tế, phân tích cơ bản và phân tích kỹ thuật giải quyết hai câu hỏi hoàn toàn khác nhau nhưng bổ trợ chặt chẽ cho nhau:
  </p>
  <ul>
    <li><strong>Trụ cột 1 — Học máy Định giá Cơ bản (Trả lời câu hỏi "MUA MÃ NÀO?"):</strong> Sử dụng dữ liệu báo cáo tài chính
      của 18 ngân hàng trong gần 6 năm để ước lượng <em>Giá trị hợp lý (Fair Value)</em>. Khi thị giá thấp hơn đáng kể so với giá
      trị hợp lý (biên an toàn từ +15% trở lên), cổ phiếu đó lọt vào danh sách cơ hội định giá hấp dẫn.</li>
    <li><strong>Trụ cột 2 — Phân tích Kỹ thuật Tự động 5-EMA + MACD (Trả lời câu hỏi "KHI NÀO VÀO / THOÁT LỆNH?"):</strong>
      Ngay cả một cổ phiếu rẻ cũng có thể tiếp tục giảm trong ngắn hạn nếu dòng tiền chưa quay lại. Bộ lọc kỹ thuật 5 đường trung bình
      động hàm mũ (EMA 10, 20, 50, 100, 200) kết hợp chỉ báo động lượng MACD (12, 26, 9) giúp xác nhận thời điểm xu hướng và động
      lượng cùng đồng thuận.</li>
    <li><strong>Trụ cột 3 — Quản trị Rủi ro &amp; Kiểm chứng Ngược (Trả lời câu hỏi "ĐI BAO NHIÊU TIỀN &amp; CẮT LỖ Ở ĐÂU?"):</strong>
      Áp dụng ngưỡng cắt lỗ động theo biên độ biến động ATR(14) hoặc ngưỡng kỹ thuật EMA 50 / đáy gần nhất, kết hợp công thức phân
      bổ khối lượng theo tỷ lệ phần trăm rủi ro tối đa trên mỗi lệnh và kiểm chứng toàn bộ chiến lược bằng Backtest Walk-Forward.</li>
  </ul>

  <h2 id="sec-2-2" data-toc="2" data-title="2.2. Hệ thống chỉ số tài chính đặc thù ngành Ngân hàng">
    2.2. Hệ thống chỉ số tài chính đặc thù ngành Ngân hàng
  </h2>
  <p>
    Để mô hình học máy có thể định giá chính xác cổ phiếu ngân hàng, các biến đầu vào phải phản ánh đúng bản chất kinh doanh tiền tệ
    của tổ chức tín dụng. Thay vì dùng các chỉ số doanh nghiệp sản xuất thông thường như tồn kho hay giá vốn hàng bán, nhóm lựa chọn
    bộ chỉ tiêu cốt lõi chuẩn ngành ngân hàng được giải thích dễ hiểu như trong Bảng 2.1.
  </p>

  <div class="table-caption" id="tbl-2-1" data-lot="Bảng 2.1: Ý nghĩa kinh tế các chỉ số tài chính ngân hàng sử dụng trong mô hình">
    Bảng 2.1: Ý nghĩa kinh tế các chỉ số tài chính ngân hàng sử dụng trong mô hình
  </div>
  <table class="std-table">
    <thead>
      <tr>
        <th style="width: 18%;">Chỉ số</th>
        <th style="width: 26%;">Tên đầy đủ</th>
        <th style="width: 56%;">Ý nghĩa kinh tế dễ hiểu đối với nhà đầu tư</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>EPS</strong></td>
        <td>Lợi nhuận trên mỗi cổ phiếu (4 quý gần nhất)</td>
        <td>Cho biết mỗi cổ phiếu ngân hàng tạo ra bao nhiêu đồng lợi nhuận ròng trong 1 năm gần nhất. EPS càng cao và tăng đều cho thấy năng lực kiếm tiền tốt.</td>
      </tr>
      <tr>
        <td><strong>BVPS</strong></td>
        <td>Giá trị sổ sách trên mỗi cổ phiếu</td>
        <td>Tài sản ròng thực tế thuộc về cổ đông trên mỗi cổ phiếu. Với ngành ngân hàng, BVPS là "mỏ neo" định giá quan trọng nhất (thường đo qua tỷ số P/B = Giá / BVPS).</td>
      </tr>
      <tr>
        <td><strong>ROE (%)</strong></td>
        <td>Tỷ suất sinh lời trên vốn chủ sở hữu</td>
        <td>Đo hiệu quả sử dụng đồng vốn của cổ đông. Ngân hàng có ROE ổn định từ 16%–22% thường được thị trường trả mức định giá P/B cao hơn trung bình ngành.</td>
      </tr>
      <tr>
        <td><strong>ROA (%)</strong></td>
        <td>Tỷ suất sinh lời trên tổng tài sản</td>
        <td>Phản ánh khả năng sinh lời trên toàn bộ quy mô tài sản (dư nợ cho vay, trái phiếu...), giúp phân biệt ngân hàng lãi cao nhờ hiệu quả thực hay nhờ đòn bẩy quá mức.</td>
      </tr>
      <tr>
        <td><strong>Vốn hóa (Tỷ VND)</strong></td>
        <td>Quy mô vốn hóa thị trường</td>
        <td>Tổng giá trị thị trường của ngân hàng. Các ngân hàng quy mô lớn thường có chi phí vốn thấp, độ an toàn cao và mức độ ổn định giá tốt hơn.</td>
      </tr>
      <tr>
        <td><strong>Tăng trưởng LN (%)</strong></td>
        <td>Tăng trưởng lợi nhuận 4 quý so với cùng kỳ</td>
        <td>Đo tốc độ mở rộng lợi nhuận (YoY). Cổ phiếu có tốc độ tăng trưởng lợi nhuận dương và bền vững thường được thị trường định giá lại theo chiều hướng tích cực.</td>
      </tr>
      <tr>
        <td><strong>NIM (%)</strong></td>
        <td>Biên lãi thuần (Net Interest Margin)</td>
        <td>Khoảng chênh lệch giữa lãi suất cho vay đầu ra và lãi suất huy động đầu vào. NIM cao chứng tỏ ngân hàng có nguồn tiền gửi không kỳ hạn (CASA) rẻ hoặc năng lực cho vay tốt.</td>
      </tr>
      <tr>
        <td><strong>CIR (%)</strong></td>
        <td>Tỷ lệ chi phí hoạt động trên tổng thu nhập</td>
        <td>Đo mức độ tiết kiệm chi phí vận hành (lương, chi nhánh, công nghệ). CIR càng thấp (ví dụ 25%–35%) cho thấy ngân hàng vận hành càng gọn nhẹ và hiệu quả.</td>
      </tr>
    </tbody>
  </table>

  <h2 id="sec-2-3" data-toc="2" data-title="2.3. Các thuật toán Học máy áp dụng (Bám sát chương trình ITA202)">
    2.3. Các thuật toán Học máy áp dụng (Bám sát chương trình ITA202)
  </h2>
  <p>
    Toàn bộ mô hình học máy trong dự án được triển khai bám sát khung kiến thức từ Bài 1 đến Bài 8 của môn Máy học Cơ bản (ITA202).
    Nhóm cố tình tách nghiên cứu thành <strong>hai nhánh song song</strong> để vừa đảm bảo mục tiêu ứng dụng định giá, vừa thỏa mãn
    đầy đủ yêu cầu kỹ thuật của môn học:
  </p>
  <ul>
    <li><strong>Nhánh A — Định giá Cơ bản (9 biến tài chính, không đưa giá hôm qua <code>Lag_1</code> vào):</strong>
      Giúp mô hình tính ra <em>Giá trị hợp lý</em> hoàn toàn độc lập với thị giá ngày hôm qua. Nếu đưa <code>Lag_1</code> vào mô hình
      định giá, giá dự đoán sẽ bám dính sát thị giá hiện tại, làm mất khả năng phát hiện cổ phiếu đang rẻ hay đắt.</li>
    <li><strong>Nhánh B — Dự báo Tổng hợp (13 biến gồm tài chính + kỹ thuật ngắn hạn như <code>Lag_1</code>, <code>MA5</code>,
      <code>MA20</code>, <code>High-Low</code>, <code>Return</code>):</strong> Phục vụ bài toán dự báo sát diễn biến thị giá ngắn hạn
      theo đúng yêu cầu Lab 2 – Lab 8 và kiểm thử trên 20 phiên giao dịch gần nhất.</li>
  </ul>

  <h3>2.3.1. Hồi quy Tuyến tính (Linear Regression) và Hồi quy Ridge (L2 Regularization)</h3>
  <p>
    <strong>Hồi quy Tuyến tính (Bài 3)</strong> tìm một mối quan hệ tuyến tính giữa các chỉ số tài chính và giá cổ phiếu dưới dạng
    tổng có trọng số:
  </p>
  <div class="formula-box">
    ŷ = w₀ + w₁·EPS + w₂·BVPS + w₃·ROE + ... + wₖ·xₖ
  </div>
  <p>
    Tuy nhiên, trong dữ liệu tài chính ngân hàng, các biến đầu vào thường có hiện tượng <strong>đa cộng tuyến (Multicollinearity — Bài 3)</strong>:
    ví dụ <code>EPS</code>, <code>BVPS</code> và <code>ROE</code> liên hệ mật thiết với nhau theo đẳng thức <code>EPS ≈ BVPS × ROE</code>.
    Khi đa cộng tuyến xảy ra, Hồi quy Tuyến tính thuần dễ bị dao động trọng số mạnh khi gặp dữ liệu mới. Do đó, nhóm áp dụng thêm
    <strong>Ridge Regression — L2 Regularization (Bài 6, Slide 18–19)</strong>, bổ sung một thành phần phạt bình phương trọng số vào hàm mất mát:
  </p>
  <div class="formula-box">
    Loss<sub>Ridge</sub> = (1/N) · &Sigma;(yᵢ &minus; ŷᵢ)² + &alpha; · &Sigma;wⱼ²
  </div>
  <p>
    Hệ số phạt <code>&alpha;</code> giúp giữ các trọng số ổn định, giảm phương sai (<em>Variance</em>) và đặc biệt có một ưu điểm vượt trội
    trong định giá cổ phiếu: <strong>khả năng ngoại suy tuyến tính</strong> khi EPS và BVPS của các ngân hàng năm 2025–2026 vượt lên trên
    mức đỉnh của giai đoạn huấn luyện 2021–2024.
  </p>

  <h3>2.3.2. K-Nearest Neighbors Regressor (KNN — Bài 5)</h3>
  <p>
    Thuật toán KNN dự đoán giá của một cổ phiếu mới bằng cách tìm <code>K</code> quan sát "giống nó nhất" trong tập huấn luyện dựa trên
    khoảng cách Euclid sau khi chuẩn hóa dữ liệu (<code>StandardScaler</code>), sau đó lấy trung bình có trọng số giá của <code>K</code>
    láng giềng này. Ưu điểm của KNN là trực quan, dễ hiểu; nhược điểm là nhạy cảm với số chiều dữ liệu và không thể dự đoán vượt ra ngoài
    biên giá đã từng xuất hiện trong quá khứ.
  </p>

  <h3>2.3.3. Cây Quyết định (Decision Tree) và Rừng Ngẫu nhiên (Random Forest — Bài 7)</h3>
  <p>
    <strong>Decision Tree</strong> phân chia không gian dữ liệu thành các nhánh quyết định dạng "Nếu – Thì" nhằm giảm sai số bình phương
    (MSE) tại mỗi nút lá. Tuy dễ giải thích nhưng một cây đơn lẻ rất dễ bị học thuộc lòng (<em>Overfitting</em>) nếu không giới hạn độ sâu
    <code>max_depth</code>. <strong>Random Forest</strong> khắc phục điều này bằng kỹ thuật <em>Bagging</em>: huấn luyện hàng trăm cây quyết
    định độc lập trên các tập mẫu ngẫu nhiên rồi lấy trung bình kết quả, đồng thời cho phép trích xuất <strong>Độ quan trọng của đặc trưng
    (Feature Importance)</strong> và độ phân tán giữa các cây để ước lượng dải biên độ bất định (<em>Fair Value Range</em>).
  </p>

  <h3>2.3.4. Phân cụm K-Means (Học không giám sát — Bài 5)</h3>
  <p>
    Bên cạnh bài toán hồi quy có giám sát, nhóm áp dụng thuật toán phân cụm <strong>K-Means</strong> (khởi tạo <code>k-means++</code>,
    chọn số cụm tối ưu <code>K = 3</code> bằng phương pháp khuỷu tay <em>Elbow Method</em> dựa trên chỉ số Inertia) trên không gian rủi ro –
    sinh lời của 18 ngân hàng. Kết quả giúp phân loại tự động các ngân hàng thành 3 nhóm khẩu vị: <em>Phòng thủ &amp; Ổn định</em>,
    <em>Tăng trưởng Cân bằng</em> và <em>Biến động cao &amp; Tấn công</em> để phục vụ trực tiếp tính năng gợi ý phân bổ danh mục.
  </p>

  <h3>2.3.5. Thước đo đánh giá và chống rò rỉ dữ liệu (Bài 3 &amp; Bài 6)</h3>
  <p>
    Đối với bài toán hồi quy giá cổ phiếu, nhóm sử dụng bộ bốn thước đo chuẩn: <strong>MAE</strong> (sai số tuyệt đối trung bình, đơn vị VND),
    <strong>RMSE</strong> (căn bậc hai sai số bình phương trung bình, đơn vị VND — phạt nặng các phiên đoán lệch lớn), <strong>MAPE (%)</strong>
    (sai số phần trăm trung bình) và <strong>R²</strong> (hệ số xác định, đo tỷ lệ phương sai thị giá được mô hình giải thích). Mọi bước
    điền khuyết và chuẩn hóa đều được đóng gói trong <code>sklearn.pipeline.Pipeline</code> và tinh chỉnh siêu tham số bằng
    <code>GridSearchCV</code> kết hợp <code>TimeSeriesSplit(n_splits=5)</code> để tuyệt đối không để dữ liệu tương lai lọt vào quá trình huấn luyện.
  </p>

  <h2 id="sec-2-4" data-toc="2" data-title="2.4. Cơ sở Chiến lược Phân tích Kỹ thuật (5-EMA + MACD) và Quản trị Vốn">
    2.4. Cơ sở Chiến lược Phân tích Kỹ thuật (5-EMA + MACD) và Quản trị Vốn
  </h2>
  <p>
    Để giải quyết bài toán chọn thời điểm giao dịch và quản trị vốn chặt chẽ cho từng lệnh, hệ thống tích hợp một module phân tích kỹ
    thuật độc lập (<code>src/ta_signals/</code>) dựa trên hai nhóm chỉ báo kinh điển có độ tin cậy cao trong giao dịch theo xu hướng:
  </p>

  <h3>2.4.1. Hệ thống 5 đường Trung bình động Hàm mũ (EMA 10, 20, 50, 100, 200)</h3>
  <p>
    Khác với đường trung bình động đơn giản (SMA) gán trọng số như nhau cho mọi phiên, đường <strong>EMA</strong> ưu tiên trọng số lớn hơn
    cho các phiên giao dịch gần nhất theo hệ số làm mượt <code>&alpha; = 2 / (N + 1)</code>:
  </p>
  <div class="formula-box">
    EMA<sub>t</sub> = &alpha; · Close<sub>t</sub> + (1 &minus; &alpha;) · EMA<sub>t&minus;1</sub>
  </div>
  <p>
    Việc sử dụng đồng thời 5 chu kỳ (<code>10, 20, 50, 100, 200</code> phiên) cho phép bao quát đủ ba tầm nhìn: xu hướng rất ngắn hạn
    (EMA 10, 20), xu hướng trung hạn (EMA 50) và xu hướng dài hạn của cả năm giao dịch (EMA 100, 200). Hệ thống yêu cầu tối thiểu
    200 nến để tính hợp lệ EMA 200; nếu dữ liệu đầu vào ít hơn 200 nến, chương trình tự động cảnh báo và không phát sinh tín hiệu giả.
  </p>

  <h3>2.4.2. Chỉ báo Động lượng MACD (12, 26, 9)</h3>
  <p>
    Chỉ báo MACD đo sự hội tụ và phân kỳ giữa hai đường trung bình nhanh (EMA 12) và chậm (EMA 26), giúp phát hiện sớm sự chuyển pha
    của động lượng tăng/giảm:
  </p>
  <div class="formula-box">
    MACD = EMA<sub>12</sub> &minus; EMA<sub>26</sub> &nbsp;|&nbsp; Signal = EMA<sub>9</sub>(MACD) &nbsp;|&nbsp; Histogram = MACD &minus; Signal
  </div>

  <h3>2.4.3. Quy tắc 3 điều kiện đồng thời xác nhận tín hiệu MUA và BÁN</h3>
  <p>
    Để hạn chế tối đa tín hiệu nhiễu khi thị trường đi ngang, hệ thống chỉ phát tín hiệu tại cây nến đóng cửa <code>t</code> khi thỏa mãn
    <strong>đồng thời cả 3 điều kiện</strong> như tổng hợp trong Bảng 2.2. Lưu ý đối với thị trường chứng khoán Việt Nam (HOSE không cho
    phép bán khống), tín hiệu <strong>BÁN (SELL)</strong> đóng vai trò là tín hiệu <em>chốt lời, thoát lệnh hoặc cảnh báo đảo chiều giảm</em>
    để bảo vệ thành quả cho nhà đầu tư.
  </p>

  <div class="table-caption" id="tbl-2-2" data-lot="Bảng 2.2: Bộ quy tắc 3 điều kiện đồng thời cho tín hiệu MUA (BUY) và BÁN (SELL)">
    Bảng 2.2: Bộ quy tắc 3 điều kiện đồng thời cho tín hiệu MUA (BUY) và BÁN (SELL)
  </div>
  <table class="std-table">
    <thead>
      <tr>
        <th style="width: 22%;">Nhóm điều kiện</th>
        <th style="width: 39%;">Điều kiện Tín hiệu MUA (BUY)</th>
        <th style="width: 39%;">Điều kiện Tín hiệu BÁN (SELL)</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>1. Vị thế giá so với 5 EMA</strong></td>
        <td>Giá đóng cửa <code>Close<sub>t</sub></code> nằm cao hơn đồng thời cả 5 đường EMA (10, 20, 50, 100, 200).</td>
        <td>Giá đóng cửa <code>Close<sub>t</sub></code> nằm thấp hơn đồng thời cả 5 đường EMA (10, 20, 50, 100, 200).</td>
      </tr>
      <tr>
        <td><strong>2. Cắt đồng thời &amp; Độ dốc 3 đường EMA ngắn</strong></td>
        <td>Nến hiện tại cắt lên đồng thời 3 đường EMA 10, 20, 50 (giá mở cửa hoặc giá đóng cửa phiên trước nằm dưới ít nhất 1 trong 3 đường và <code>Close<sub>t</sub></code> vượt lên trên cả 3) <strong>và</strong> cả 3 đường đều đang dốc lên (<code>EMA<sub>t</sub> &gt; EMA<sub>t&minus;1</sub></code>).</td>
        <td>Nến hiện tại cắt xuống đồng thời 3 đường EMA 10, 20, 50 (giá mở cửa hoặc giá đóng cửa phiên trước nằm trên ít nhất 1 trong 3 đường và <code>Close<sub>t</sub></code> rơi xuống dưới cả 3) <strong>và</strong> cả 3 đường đều đang dốc xuống (<code>EMA<sub>t</sub> &lt; EMA<sub>t&minus;1</sub></code>).</td>
      </tr>
      <tr>
        <td><strong>3. Đảo chiều động lượng MACD</strong></td>
        <td>MACD chuyển từ giảm sang tăng tại nến <code>t</code>: Histogram chuyển từ &le; 0 sang &gt; 0, hoặc đường MACD cắt lên trên đường Signal.</td>
        <td>MACD chuyển từ tăng sang giảm tại nến <code>t</code>: Histogram chuyển từ &ge; 0 sang &lt; 0, hoặc đường MACD cắt xuống dưới đường Signal.</td>
      </tr>
    </tbody>
  </table>

  <h3>2.4.4. Quản trị rủi ro: Cắt lỗ kỹ thuật, Chốt lời R:R và Khối lượng vào lệnh</h3>
  <p>
    Mỗi tín hiệu hợp lệ đều đi kèm một kế hoạch giao dịch cụ thể thay vì chỉ đưa ra khuyến nghị chung chung. Hệ thống hỗ trợ ba phương
    pháp đặt <strong>Stop Loss (SL)</strong> theo kỹ thuật: (1) dưới/trên đường <strong>EMA 50</strong> (kèm đệm 0.5%), (2) theo biên độ
    dao động thực <strong>ATR(14)</strong> (tự động nới rộng với mã biến động mạnh và thu hẹp với mã ổn định), và (3) dưới đáy / trên đỉnh
    của 10 nến gần nhất. Điểm <strong>Take Profit (TP)</strong> được tính tự động theo tỷ lệ <strong>Risk : Reward (R:R) tối thiểu 1:2</strong>
    (cho phép người dùng tùy chỉnh lên 1:2.5, 1:3...). Khối lượng cổ phiếu vào lệnh được tính theo công thức quản trị vốn chuẩn nhằm đảm bảo
    nếu chạm Stop Loss, khoản lỗ tuyệt đối không bao giờ vượt quá ngân sách rủi ro cho phép (thường là 1%–2% tổng tài khoản):
  </p>
  <div class="formula-box">
    Khối lượng vào lệnh = (Tổng vốn tài khoản &times; % Rủi ro chấp nhận) / |Entry &minus; Stop Loss|
  </div>

  <h2 id="sec-2-5" data-toc="2" data-title="2.5. Phương pháp kiểm chứng ngược (Walk-Forward Backtest) sát thực tế HOSE">
    2.5. Phương pháp kiểm chứng ngược (Walk-Forward Backtest) sát thực tế HOSE
  </h2>
  <p>
    Để trả lời câu hỏi quan trọng nhất từ phía khách hàng — <em>"Chiến lược của hệ thống có thực sự kiếm ra tiền ngoài đời không?"</em> —
    nhóm xây dựng bộ mô phỏng <strong>Walk-Forward Backtest</strong> chạy tuần tự theo từng phiên giao dịch trên tập kiểm thử ngoài mẫu
    (<code>01/2025 – 11/2026</code>). Bộ mô phỏng tuân thủ đầy đủ bốn ràng buộc thực tế của sàn HOSE:
  </p>
  <ul>
    <li><strong>Lô giao dịch tối thiểu 100 cổ phiếu:</strong> Mọi lệnh mua đều làm tròn xuống bội số của 100 CP; phần tiền lẻ giữ dưới dạng tiền mặt.</li>
    <li><strong>Phí và thuế giao dịch thực tế:</strong> Trừ <code>0.15%</code> phí môi giới khi mua và <code>0.25%</code> (0.15% phí + 0.10% thuế TNCN bán chứng khoán) khi bán.</li>
    <li><strong>Chu kỳ thanh toán T+2.5:</strong> Cổ phiếu mua tại phiên <code>t</code> chỉ được phép bán (kể cả cắt lỗ hay chốt lời) từ phiên <code>t + 3</code> trở đi.</li>
    <li><strong>So sánh với hai chuẩn đối chiếu công bằng (Benchmarks):</strong> So sánh trực tiếp hiệu suất chiến lược với (1) <em>Mua &amp; Giữ đều 18 ngân hàng HOSE</em> và (2) <em>Chỉ số VN-Index</em> trong cùng khoảng thời gian và cùng số vốn ban đầu.</li>
  </ul>

  <h2 id="sec-2-6" data-toc="2" data-title="2.6. So sánh trực quan 5 thuật toán Học máy và Ví dụ tính toán minh họa">
    2.6. So sánh trực quan 5 thuật toán Học máy và Ví dụ tính toán minh họa
  </h2>
  <p>
    Nhằm giúp người đọc không chuyên về toán học vẫn dễ dàng hiểu bản chất và lý do chọn lựa từng thuật toán trong dự án, Bảng 2.3 tóm tắt
    cách hoạt động, yêu cầu chuẩn hóa dữ liệu và ưu/nhược điểm thực tế của 5 mô hình hồi quy đã thử nghiệm.
  </p>

  <div class="table-caption" id="tbl-2-3" data-lot="Bảng 2.3: So sánh bản chất, yêu cầu tiền xử lý và độ phù hợp của 5 mô hình hồi quy trong dự án">
    Bảng 2.3: So sánh bản chất, yêu cầu tiền xử lý và độ phù hợp của 5 mô hình hồi quy trong dự án
  </div>
  <table class="std-table compact">
    <thead>
      <tr>
        <th style="width: 18%;">Thuật toán</th>
        <th style="width: 13%;">Cần Scaling?</th>
        <th style="width: 24%;">Cách hiểu đơn giản</th>
        <th style="width: 22%;">Ưu điểm nổi bật</th>
        <th style="width: 23%;">Hạn chế trên dữ liệu ngân hàng</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Linear Regression</strong></td>
        <td class="center">Khuyến nghị</td>
        <td>Tìm một công thức cộng có trọng số giữa các chỉ số tài chính để ra giá.</td>
        <td>Rất nhanh, dễ giải thích, ngoại suy được khi EPS/BVPS vượt đỉnh cũ.</td>
        <td>Trọng số dễ dao động mạnh khi EPS, BVPS, ROE bị đa cộng tuyến.</td>
      </tr>
      <tr>
        <td><strong>Ridge Regression (L2)</strong></td>
        <td class="center"><strong>Bắt buộc</strong></td>
        <td>Là Linear Regression có thêm "phanh hãm L2" chống trọng số phình to.</td>
        <td><strong>Ổn định nhất trên tập Test 2025–2026</strong>, khử đa cộng tuyến tốt và vẫn ngoại suy mượt.</td>
        <td>Giả định quan hệ chính là tuyến tính; không bắt được tương tác phi tuyến phức tạp.</td>
      </tr>
      <tr>
        <td><strong>KNN Regressor</strong></td>
        <td class="center"><strong>Bắt buộc</strong></td>
        <td>Tìm K ngân hàng trong quá khứ có chỉ số gần giống nhất rồi lấy giá trung bình.</td>
        <td>Không giả định dạng hàm, dễ hình dung trực giác.</td>
        <td>Dễ bị Overfitting mạnh và không thể dự đoán giá vượt ngoài biên lịch sử.</td>
      </tr>
      <tr>
        <td><strong>Decision Tree</strong></td>
        <td class="center">Không cần</td>
        <td>Chia ngân hàng theo chuỗi câu hỏi "Nếu BVPS &gt; X thì..." thành nhiều nhóm giá.</td>
        <td>Bắt tốt quan hệ phi tuyến, dễ vẽ sơ đồ cây minh họa.</td>
        <td>Một cây đơn lẻ dễ học thuộc lòng dữ liệu cũ và dự đoán dạng bậc thô.</td>
      </tr>
      <tr>
        <td><strong>Random Forest</strong></td>
        <td class="center">Không cần</td>
        <td>Tổng hợp ý kiến của hàng trăm cây quyết định độc lập rồi lấy trung bình.</td>
        <td>Giảm phương sai mạnh, cung cấp <em>Feature Importance</em> và dải biên độ bất định.</td>
        <td>Không ngoại suy vượt đỉnh giá lịch sử như Ridge L2 ở bài toán định giá dài hạn.</td>
      </tr>
    </tbody>
  </table>

  <h3>2.6.1. Ví dụ tính toán từng bước: Cắt lỗ động ATR(14) và Quản trị vốn theo % Rủi ro</h3>
  <p>
    Để minh họa cách hệ thống chuyển đổi lý thuyết thành con số cụ thể dễ áp dụng cho nhà đầu tư, xét tình huống một nhà đầu tư có tổng vốn
    <strong>100.000.000đ</strong>, chấp nhận rủi ro tối đa <strong>1.5% tài khoản/lệnh</strong> (tương đương <strong>1.500.000đ</strong>),
    tỷ lệ mục tiêu <strong>R:R = 1:2</strong> khi cổ phiếu <strong>CTG</strong> xuất hiện tín hiệu MUA hợp lệ tại giá đóng cửa
    <code>Entry = 26.960đ</code> và đường <code>EMA 50 = 26.164đ</code>:
  </p>
  <ol>
    <li><strong>Bước 1 — Xác định điểm Cắt lỗ kỹ thuật (Stop Loss):</strong> Đặt dưới đường EMA 50 kèm vùng đệm 0.5%:
      <code>SL = 26.164 &times; (1 &minus; 0.005) ≈ 26.033đ</code>. Khoảng rủi ro trên mỗi cổ phiếu là:
      <code>|Entry &minus; SL| = 26.960 &minus; 26.033 = 927đ/CP</code> (tương đương mức cắt lỗ <code>-3.44%</code>).</li>
    <li><strong>Bước 2 — Tính điểm Chốt lời tự động theo tỷ lệ R:R = 1:2:</strong>
      <code>TP = 26.960 + 2.0 &times; 927 = 28.814đ</code> (mức lãi mục tiêu <code>+6.88%</code>).</li>
    <li><strong>Bước 3 — Tính khối lượng vào lệnh theo công thức chuẩn:</strong>
      <code>Khối lượng lý thuyết = 1.500.000 / 927 ≈ 1.618 cổ phiếu</code>.</li>
    <li><strong>Bước 4 — Làm tròn đúng quy tắc lô 100 cổ phiếu sàn HOSE:</strong>
      Hệ thống làm tròn xuống thành <strong>1.600 cổ phiếu</strong> (tổng giá trị giải ngân <code>43.136.000đ</code>). Khi đó, nếu thị trường
      đi ngược dự đoán và chạm mức cắt lỗ <code>26.033đ</code>, số tiền lỗ thực tế là <code>1.600 &times; 927 ≈ 1.483.200đ</code> — luôn nhỏ hơn
      ngân sách rủi ro tối đa <code>1.500.000đ</code> đã cam kết.</li>
  </ol>
  <p>
    Nhờ quy trình tính toán tự động này, nhà đầu tư không cần phải tính nhẩm phức tạp mà vẫn giữ được kỷ luật quản trị vốn chặt chẽ ngay từ
    trước khi đặt lệnh.
  </p>

  <h2 id="sec-2-7" data-toc="2" data-title="2.7. Làm rõ các quyết định kỹ thuật trọng tâm gắn với kiến thức học phần ITA202">
    2.7. Làm rõ các quyết định kỹ thuật trọng tâm gắn với kiến thức học phần ITA202
  </h2>
  <p>
    Mọi quyết định lựa chọn thuật toán và kỹ thuật xử lý trong dự án đều có căn cứ rõ ràng từ nội dung 8 bài giảng môn Học máy cơ bản (ITA202)
    cũng như thực nghiệm trên dữ liệu thực tế:
  </p>
  <ul>
    <li><strong>Vì sao sử dụng Ridge Regression (L2) bên cạnh 4 mô hình cơ bản?</strong> Ridge Regression chính là phiên bản nâng cấp của Hồi quy Tuyến tính
      được giảng dạy trực tiếp trong <em>Bài 6 (Regularization L2)</em> nhằm khắc phục hiện tượng <em>Đa cộng tuyến (Bài 3)</em> giữa các chỉ số EPS, BVPS và ROE.
      Nhóm vẫn huấn luyện và báo cáo đầy đủ cả 4 mô hình gốc (Linear, KNN, Decision Tree, Random Forest) và chứng minh bằng thực nghiệm rằng Ridge L2 đạt Test R² cao nhất (<code>0.7013</code>).</li>
    <li><strong>Con số độ chính xác 70.1% và 98.5% xuất phát từ đâu?</strong> Cả hai con số đều được tính tự động từ tập kiểm thử ngoài mẫu (tuyệt đối không tự đặt):
      <code>70.1%</code> là hệ số xác định <code>Test R² = 0.7013</code> của mô hình Định giá Cơ bản trên 7.974 mẫu giai đoạn 2025–2026; còn <code>98.5%</code>
      tương ứng với độ bám sát <code>100% &minus; MAPE (1.55%)</code> của mô hình Dự báo Tổng hợp trên 20 phiên giao dịch gần nhất (Lab 8).</li>
    <li><strong>Vì sao cần <code>StandardScaler</code> cho Ridge và KNN nhưng không bắt buộc cho Decision Tree / Random Forest?</strong>
      KNN tính khoảng cách Euclid và Ridge phạt tổng bình phương trọng số nên rất nhạy cảm với sự chênh lệch đơn vị giữa Vốn hóa (hàng trăm nghìn tỷ) và ROE (15%–20%).
      Ngược lại, cây quyết định chỉ so sánh ngưỡng đơn biến tại từng nút chia nên bất biến trước phép co giãn tuyến tính.</li>
    <li><strong>Vì sao chọn <code>TimeSeriesSplit</code> thay vì <code>K-Fold</code> ngẫu nhiên và chọn <code>K = 3</code> cho K-Means?</strong>
      Với chuỗi thời gian tài chính, <code>K-Fold</code> ngẫu nhiên sẽ trộn lẫn ngày tương lai vào tập huấn luyện gây rò rỉ dữ liệu; <code>TimeSeriesSplit</code>
      đảm bảo tập huấn luyện luôn đứng trước tập kiểm chứng. Đối với K-Means, nhóm vẽ biểu đồ khuỷu tay (<em>Elbow Method — Bài 5</em>) từ K = 2 đến K = 7 và chọn điểm gãy rõ nhất tại <code>K = 3</code>.</li>
    <li><strong>Vì sao bắt buộc lưu mô hình ra file <code>.pkl</code> bằng <code>joblib</code>?</strong>
      Quá trình huấn luyện và tinh chỉnh <code>GridSearchCV</code> tiêu tốn hơn 1 phút; việc đóng gói mô hình ra <code>models/*.pkl</code> (<em>Bài 7 &amp; Bài 8</em>)
      giúp máy chủ FastAPI nạp sẵn 1 lần lúc khởi động và trả kết quả cho người dùng web trong chưa đầy 0.1 giây.</li>
  </ul>

  <h2 id="sec-2-8" data-toc="2" data-title="2.8. Diễn giải thước đo sai số hồi quy và vai trò tâm lý học hành vi trong thiết kế công cụ">
    2.8. Diễn giải thước đo sai số hồi quy và vai trò tâm lý học hành vi trong thiết kế công cụ
  </h2>
  <p>
    Để tránh hiểu nhầm phổ biến khi đánh giá mô hình dự báo giá cổ phiếu, nhóm làm rõ ý nghĩa thực tiễn của ba thước đo sai số hồi quy
    thông qua ví dụ quy đổi trực tiếp sang đơn vị VND trên cổ phiếu ngân hàng:
  </p>
  <div class="table-caption" id="tbl-2-4" data-lot="Bảng 2.4: Ý nghĩa thực tiễn của các thước đo đánh giá mô hình hồi quy trên dữ liệu cổ phiếu HOSE">
    Bảng 2.4: Ý nghĩa thực tiễn của các thước đo đánh giá mô hình hồi quy trên dữ liệu cổ phiếu HOSE
  </div>
  <table class="std-table compact">
    <thead>
      <tr>
        <th style="width: 16%;">Thước đo</th>
        <th style="width: 14%;">Đơn vị</th>
        <th style="width: 36%;">Cách hiểu bình dân</th>
        <th style="width: 34%;">Vì sao cần dùng song song?</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>MAE</strong></td>
        <td class="center">VND / CP</td>
        <td>Sai số tuyệt đối trung bình giữa giá dự đoán và thị giá thực. Ví dụ MAE = 320đ nghĩa là trung bình lệch 320đ/CP.</td>
        <td>Dễ hình dung nhất cho nhà đầu tư, ít bị chi phối bởi vài phiên biến động đột biến.</td>
      </tr>
      <tr>
        <td><strong>RMSE</strong></td>
        <td class="center">VND / CP</td>
        <td>Căn bậc hai của trung bình bình phương sai số (đưa đơn vị VND² của MSE về lại VND).</td>
        <td>Trừng phạt rất nặng các dự đoán lệch lớn, giúp phát hiện mô hình kém ổn định.</td>
      </tr>
      <tr>
        <td><strong>MAPE</strong></td>
        <td class="center">Phần trăm (%)</td>
        <td>Tỷ lệ sai số tương đối so với thị giá. Giúp so sánh công bằng giữa mã giá 10.000đ (SHB) và mã giá 60.000đ (VCB).</td>
        <td>Không bị méo bởi khác biệt mệnh giá giữa các ngân hàng khác nhau.</td>
      </tr>
      <tr>
        <td><strong>R²</strong></td>
        <td class="center">0 đến 1 (hoặc %)</td>
        <td>Tỷ lệ phần trăm sự biến thiên của giá cổ phiếu được giải thích bởi các biến đầu vào của mô hình.</td>
        <td>Cho thấy sức mạnh giải thích tổng thể và mức độ chênh lệch Train–Test (Overfitting).</td>
      </tr>
    </tbody>
  </table>
  <p>
    Dưới góc nhìn tâm lý học tài chính hành vi (<em>Behavioral Finance</em>), hai thiên kiến gây thiệt hại lớn nhất cho nhà đầu tư cá nhân
    là <strong>hiệu ứng sợ bỏ lỡ (FOMO)</strong> khiến người mua đuổi giá ở vùng định giá cao, và <strong>tâm lý né tránh ghi nhận thua lỗ
    (Loss Aversion)</strong> khiến người nắm giữ gồng lỗ kéo dài. Bằng cách đặt sẵn bộ lọc định giá cơ bản (cảnh báo khi Upside âm), điểm cắt
    lỗ định lượng trước khi vào lệnh và công thức giới hạn rủi ro cứng 1%–2% vốn/lệnh, hệ thống HappiiValue v2 giúp chuyển hóa quá trình giao dịch
    từ cảm tính sang quy trình có kỷ luật và kiểm chứng được.
  </p>
</section>
"""
