"""Chương 6: Đánh giá Đóng góp Thành viên, Hạn chế và Hướng phát triển."""

from __future__ import annotations

from typing import Any, Dict


def render_ch06(cfg: Dict[str, Any]) -> str:
    member_rows = []
    for i, m in enumerate(cfg.get("members", []), 1):
        member_rows.append(
            f"<tr>"
            f"<td class='center'>{i}</td>"
            f"<td><strong>{m['name']}</strong><br/><span style='font-size:10pt;'>MSSV: {m['student_id']}</span></td>"
            f"<td>{m['role']}</td>"
            f"<td>{m['tasks']}</td>"
            f"<td class='center'><strong>{m['contribution_pct']}</strong></td>"
            f"</tr>"
        )

    return f"""
<section class="chapter page-break" id="ch6">
  <h1 class="chapter-title" id="sec-6" data-toc="1" data-title="CHƯƠNG 6: ĐÁNH GIÁ ĐÓNG GÓP THÀNH VIÊN, HẠN CHẾ VÀ HƯỚNG PHÁT TRIỂN">
    CHƯƠNG 6: ĐÁNH GIÁ ĐÓNG GÓP THÀNH VIÊN, HẠN CHẾ VÀ HƯỚNG PHÁT TRIỂN
  </h1>

  <h2 id="sec-6-1" data-toc="2" data-title="6.1. Bảng phân công nhiệm vụ và đánh giá đóng góp thành viên">
    6.1. Bảng phân công nhiệm vụ và đánh giá đóng góp thành viên
  </h2>
  <p>
    Dự án HappiiValue v2 được triển khai theo mô hình phân chia vai trò rõ ràng giữa các thành viên, kết hợp họp rà soát tiến độ
    định kỳ hàng tuần và kiểm thử chéo giữa các phân hệ (Dữ liệu, Học máy, Kỹ thuật &amp; Backend, Giao diện &amp; Kiểm thử).
    Bảng 6.1 tổng hợp chi tiết trách nhiệm và tỷ lệ đóng góp của từng thành viên trong nhóm.
  </p>

  <div class="table-caption" id="tbl-6-1" data-lot="Bảng 6.1: Bảng phân công công việc và đánh giá tỷ lệ đóng góp của thành viên nhóm">
    Bảng 6.1: Bảng phân công công việc và đánh giá tỷ lệ đóng góp của thành viên nhóm
  </div>
  <table class="std-table">
    <thead>
      <tr>
        <th style="width: 6%;">STT</th>
        <th style="width: 22%;">Họ tên &amp; MSSV</th>
        <th style="width: 22%;">Vai trò chính</th>
        <th style="width: 39%;">Các hạng mục đảm nhận</th>
        <th style="width: 11%;">Đóng góp</th>
      </tr>
    </thead>
    <tbody>
      {"".join(member_rows)}
    </tbody>
  </table>

  <p class="no-indent" style="margin-top: 8pt;">
    <strong>Xác nhận thống nhất của nhóm:</strong> Toàn bộ thành viên đã rà soát chéo sản phẩm cuối cùng, thống nhất tỷ lệ đóng góp
    trên và chịu trách nhiệm chung về tính trung thực của dữ liệu cũng như mã nguồn bàn giao.
  </p>

  <h3>6.1.1. Ma trận trách nhiệm RACI giữa các thành viên nhóm Happii</h3>
  <p>
    Để minh bạch hóa mức độ phối hợp giữa 4 thành viên trong từng giai đoạn dự án (R: <em>Responsible</em> — Thực thi chính;
    A: <em>Accountable</em> — Chịu trách nhiệm nghiệm thu; C: <em>Consulted</em> — Tham vấn chuyên môn; I: <em>Informed</em> — Cập nhật tiến độ),
    Bảng 6.2 trình bày ma trận trách nhiệm RACI của nhóm.
  </p>
  <div class="table-caption" id="tbl-6-2" data-lot="Bảng 6.2: Ma trận trách nhiệm RACI của 4 thành viên nhóm Happii (Lớp AI21301)">
    Bảng 6.2: Ma trận trách nhiệm RACI của 4 thành viên nhóm Happii (Lớp AI21301)
  </div>
  <table class="std-table compact">
    <thead>
      <tr>
        <th style="width: 36%;">Hạng mục công việc chính</th>
        <th style="width: 16%;">Nguyễn Văn Phúc</th>
        <th style="width: 16%;">Thái Hoàng Bảo</th>
        <th style="width: 16%;">Hoàng Lê Minh Sang</th>
        <th style="width: 16%;">Lục Văn Phương</th>
      </tr>
    </thead>
    <tbody>
      <tr><td>1. Thu thập dữ liệu DNSE / Vietcap IQ &amp; Tiền xử lý</td><td class="center"><strong>R / A</strong></td><td class="center">C</td><td class="center">C</td><td class="center">I</td></tr>
      <tr><td>2. Huấn luyện 5 mô hình ML, Tuning &amp; K-Means</td><td class="center">C</td><td class="center"><strong>R / A</strong></td><td class="center">C</td><td class="center">I</td></tr>
      <tr><td>3. Module Kỹ thuật 5-EMA + MACD &amp; Backend FastAPI</td><td class="center">C</td><td class="center">C</td><td class="center"><strong>R / A</strong></td><td class="center">I</td></tr>
      <tr><td>4. Thiết kế UX/UI &amp; Ứng dụng Web React 7 màn hình</td><td class="center">I</td><td class="center">C</td><td class="center"><strong>R</strong></td><td class="center"><strong>R / A</strong></td></tr>
      <tr><td>5. Kiểm chứng Backtest Walk-Forward &amp; 20 phiên cuối</td><td class="center"><strong>R</strong></td><td class="center"><strong>A</strong></td><td class="center">C</td><td class="center">I</td></tr>
      <tr><td>6. Thực thi 40 Test Cases, 6 kịch bản UAT &amp; Nhật ký lỗi</td><td class="center">C</td><td class="center">C</td><td class="center">C</td><td class="center"><strong>R / A</strong></td></tr>
      <tr><td>7. Viết Báo cáo tổng kết, Slide &amp; Video Demo</td><td class="center">R</td><td class="center">R</td><td class="center">R</td><td class="center"><strong>R / A</strong></td></tr>
    </tbody>
  </table>

  <h2 id="sec-6-2" data-toc="2" data-title="6.2. Phân tích tình huống hoạt động, hạn chế và rủi ro thực tế">
    6.2. Phân tích tình huống hoạt động, hạn chế và rủi ro thực tế
  </h2>
  <p>
    Dưới góc nhìn định lượng trung thực, không có bất kỳ mô hình học máy hay bộ chỉ báo kỹ thuật nào đạt độ chính xác 100% trong mọi
    điều kiện thị trường. Việc nhận diện rõ giai đoạn mô hình hoạt động tốt nhất và các hạn chế cố hữu là yếu tố sống còn để người
    dùng áp dụng công cụ một cách an toàn.
  </p>

  <h3>6.2.1. Giai đoạn thị trường mô hình hoạt động hiệu quả nhất</h3>
  <ul>
    <li><strong>Thị trường tăng trưởng ổn định hoặc phục hồi theo nền tảng lợi nhuận (Uptrend / Recovery):</strong> Cả mô hình định giá
      Ridge L2 lẫn bộ lọc kỹ thuật 5-EMA + MACD đều phát huy hiệu quả cao nhất. Thị giá có xu hướng dịch chuyển dần về giá trị hợp lý,
      đồng thời các nhịp bứt phá cắt lên 3 đường EMA ngắn kết hợp MACD đảo chiều dương tạo ra các lệnh có tỷ lệ R:R rất tốt.</li>
    <li><strong>Thị trường đi ngang có phân hóa (Sideways):</strong> Mô hình định giá cơ bản vẫn hiệu quả trong việc lọc ra ngân hàng
      tăng trưởng lợi nhuận tốt bị định giá rẻ; tuy nhiên bộ lọc kỹ thuật 5-EMA + MACD sẽ chủ động lọc bớt rất nhiều tín hiệu giả (nhờ
      điều kiện ràng buộc chặt đồng thời cả 3 yếu tố), giúp người dùng tránh bị cuốn vào các nhịp rung lắc nhiễu.</li>
    <li><strong>Thị trường giảm sâu diện rộng (Bear Market / Cú sốc vĩ mô):</strong> Định giá rẻ có thể trở nên "rẻ hơn nữa" trong ngắn hạn.
      Khi đó, cơ chế <strong>cắt lỗ động ATR(14)</strong> và quy tắc <strong>rủi ro cứng 1%–2% vốn/lệnh</strong> đóng vai trò lá chắn
      quan trọng nhất giúp bảo vệ tài khoản thay vì gồng lỗ.</li>
  </ul>

  <h3>6.2.2. Bốn hạn chế và rủi ro thực tế cần lưu ý</h3>
  <ol>
    <li><strong>Biến số vĩ mô và sự kiện bất ngờ ngoài báo cáo tài chính:</strong> Quyết định điều hành lãi suất của Ngân hàng Nhà nước,
      tỷ giá USD/VND, thay đổi hạn mức tăng trưởng tín dụng hoặc tin tức nhân sự đột xuất không xuất hiện ngay trong BCTC quý nên mô hình
      không thể dự báo trước các phiên giảm sàn bất thường do tin tức.</li>
    <li><strong>Độ trễ tự nhiên của báo cáo tài chính quý:</strong> Vì BCTC công bố 3 tháng một lần (và áp dụng độ trễ 45 ngày chống rò rỉ),
      đường Giá trị hợp lý chỉ nhảy bậc theo từng quý; giữa hai kỳ BCTC, nhà đầu tư cần kết hợp thêm biến động giá và tín hiệu kỹ thuật.</li>
    <li><strong>Đặc thù giao dịch sàn HOSE:</strong> Quy định không bán khống và chu kỳ thanh toán T+2.5 khiến nhà đầu tư không thể thoát lệnh
      ngay trong phiên T+0, T+1 nếu thị trường gặp cú sốc ngay sau khi mua; đồng thời có thể chịu rủi ro trượt giá (<em>Slippage</em>) khi thanh
      khoản sụt giảm mạnh.</li>
    <li><strong>Trôi dữ liệu theo thời gian (Data Drift):</strong> Nếu mặt bằng định giá P/B của toàn ngành ngân hàng thay đổi cấu trúc trong
      dài hạn (ví dụ giai đoạn lãi suất siêu thấp so với lãi suất cao), mô hình cần được huấn luyện lại định kỳ mỗi 6–12 tháng trên dữ liệu mới.</li>
  </ol>

  <h2 id="sec-6-3" data-toc="2" data-title="6.3. Định hướng phát triển sản phẩm và mô hình thương mại hóa">
    6.3. Định hướng phát triển sản phẩm và mô hình thương mại hóa
  </h2>
  <p>
    Với nền tảng kiến trúc tách tầng sẵn có, dự án HappiiValue hoàn toàn có thể mở rộng thành sản phẩm thương mại thực tế theo 3 giai đoạn:
  </p>
  <ul>
    <li><strong>Mở rộng sang các nhóm ngành trụ cột khác:</strong> Nhân bản quy trình định giá theo đặc thù ngành cho <em>Ngành Chứng khoán</em>
      (dựa trên P/B, ROE, thị phần môi giới, dư nợ margin) và <em>Ngành Bất động sản</em> (dựa trên quỹ đất, người mua trả tiền trước, nợ vay/VCSH).</li>
    <li><strong>Tích hợp Phân tích Cảm xúc Tin tức (NLP Sentiment):</strong> Bổ sung lớp xử lý ngôn ngữ tự nhiên tiếng Việt đọc tiêu đề tin tức
      tài chính hàng ngày để cảnh báo sớm rủi ro sự kiện bất thường.</li>
    <li><strong>Mô hình kinh doanh Freemium khả thi cho nhà đầu tư cá nhân:</strong>
      Gói <em>Miễn phí</em> cho phép xem Tổng quan, Khám phá 18 ngân hàng và Watchlist cơ bản (tối đa 3 mã); Gói <em>Pro</em> (199.000đ –
      299.000đ/tháng) mở khóa đầy đủ Gợi ý Phân bổ Danh mục tự động, Quét tín hiệu Kỹ thuật 5-EMA + MACD không giới hạn, Backtest tùy chỉnh,
      Cập nhật Live theo phiên và cảnh báo chạm ngưỡng cắt lỗ qua Telegram/Email.</li>
  </ul>

  <div class="table-caption" id="tbl-6-3" data-lot="Bảng 6.3: Lộ trình phát triển sản phẩm HappiiValue qua 3 giai đoạn và phân tầng dịch vụ">
    Bảng 6.3: Lộ trình phát triển sản phẩm HappiiValue qua 3 giai đoạn và phân tầng dịch vụ
  </div>
  <table class="std-table compact">
    <thead>
      <tr>
        <th style="width: 18%;">Giai đoạn</th>
        <th style="width: 24%;">Mục tiêu trọng tâm</th>
        <th style="width: 34%;">Tính năng mở rộng chính</th>
        <th style="width: 24%;">Giá trị thương mại</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Giai đoạn 1 (Hiện tại — v2.0)</strong></td>
        <td>Hoàn thiện lõi Ngành Ngân hàng HOSE</td>
        <td>Định giá Ridge L2 + RF Band, 5-EMA + MACD, Backtest HOSE, Portfolio từ 2 triệu, thêm mã ngân hàng mới.</td>
        <td>Gói Miễn phí thu hút nhà đầu tư cá nhân trải nghiệm sản phẩm.</td>
      </tr>
      <tr>
        <td><strong>Giai đoạn 2 (6 tháng tới — v3.0)</strong></td>
        <td>Mở rộng đa ngành &amp; Cảnh báo thời gian thực</td>
        <td>Nhân bản sang Ngành Chứng khoán &amp; Bất động sản; tích hợp Bot Telegram/Email cảnh báo khi giá chạm vùng mua hoặc SL.</td>
        <td>Triển khai gói Pro (199k–299k/tháng) tạo doanh thu định kỳ.</td>
      </tr>
      <tr>
        <td><strong>Giai đoạn 3 (12 tháng — v4.0)</strong></td>
        <td>Cảm xúc tin tức AI &amp; Hợp tác B2B</td>
        <td>NLP tiếng Việt đọc tin tức vĩ mô/doanh nghiệp; cung cấp API định giá &amp; quản trị rủi ro cho đội ngũ tư vấn CTCK.</td>
        <td>Mở rộng sang mô hình B2B SaaS cho các phòng môi giới.</td>
      </tr>
    </tbody>
  </table>

  <h2 id="sec-6-4" data-toc="2" data-title="6.4. Kết luận chung">
    6.4. Kết luận chung
  </h2>
  <p>
    Dự án <strong>HappiiValue v2</strong> đã hoàn thành trọn vẹn cả hai mục tiêu học thuật và ứng dụng thực tiễn: xây dựng thành công bộ dữ liệu
    sạch gần 6 năm của 18 ngân hàng HOSE từ nguồn miễn phí, triển khai đầy đủ chuỗi quy trình học máy chuẩn mực (5 mô hình hồi quy, phân cụm
    K-Means, kiểm thử 20 phiên cuối, đóng gói <code>.pkl</code>), phát triển module gợi ý giao dịch kỹ thuật độc lập 5-EMA + MACD kết hợp quản
    trị vốn theo phần trăm rủi ro, và tích hợp trọn vẹn vào ứng dụng web FastAPI + React trực quan, minh bạch. Kết quả kiểm thử đạt 40/40 ca
    kiểm thử vượt qua (100% PASS) cùng hiệu suất Backtest vượt trội ngành ngân hàng khẳng định tính đúng đắn, khoa học và khả năng ứng dụng
    thực tế cao của hệ thống.
  </p>

  <h2 id="sec-6-5" data-toc="2" data-title="6.5. Bài học kinh nghiệm rút ra của nhóm Happii trong quá trình thực hiện">
    6.5. Bài học kinh nghiệm rút ra của nhóm Happii trong quá trình thực hiện
  </h2>
  <p>
    Quá trình xây dựng dự án từ con số 0 cho tới khi đóng gói thành ứng dụng web hoàn chỉnh đã mang lại cho nhóm 4 bài học thực tế sâu sắc:
  </p>
  <ol>
    <li><strong>Chất lượng dữ liệu quyết định 80% độ tin cậy của mô hình:</strong> Một chi tiết nhỏ như độ trễ công bố BCTC 45 ngày, quy đổi chia tách
      cổ phiếu hay dấu âm của chỉ số CIR có thể làm thay đổi hoàn toàn kết luận định giá. Việc kiểm tra dữ liệu thô bằng mắt kết hợp kiểm thử tự động
      quan trọng không kém việc chọn thuật toán.</li>
    <li><strong>Mô hình phức tạp nhất chưa chắc là mô hình tốt nhất:</strong> Trong bài toán định giá cơ bản ngành ngân hàng, mô hình tuyến tính có điều
      chuẩn L2 (Ridge Regression) đã vượt xa Random Forest và KNN trên dữ liệu tương lai nhờ khả năng ngoại suy khi lợi nhuận ngân hàng vượt đỉnh cũ.</li>
    <li><strong>Thiết kế sản phẩm phải đặt mình vào vị thế người mua:</strong> Một ứng dụng chỉ trưng bày các biểu đồ học thuật sẽ rất khó thuyết phục
      khách hàng. Việc ẩn các thông số ML rườm rà, tập trung vào Giá trị hợp lý, Điểm cắt lỗ, Kế hoạch vốn từ 2 triệu đồng và minh bạch nguồn dữ liệu đã
      biến bài tập môn học thành một công cụ thực sự hữu ích.</li>
    <li><strong>Phối hợp nhóm rõ vai trò và kiểm thử chéo sớm giúp giảm thiểu rủi ro phút chót:</strong> Nhờ tách sạch cấu trúc thư mục
      (<code>src/</code>, <code>models/</code>, <code>notebooks/</code>, <code>webapp/</code>, <code>tests/</code>), cả 4 thành viên có thể phát triển
      song song mà vẫn khớp nối trơn tru khi tích hợp.</li>
  </ol>
</section>
"""
