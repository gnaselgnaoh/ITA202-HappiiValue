# HappiiValue v2 — Ứng dụng Học máy trong Định giá Hợp lý, Gợi ý Giao dịch & Quản trị Rủi ro Cổ phiếu Ngành Ngân hàng

> **Đơn vị:** Trường Cao đẳng FPT Polytechnic Cơ sở Tây Nguyên — Ngành CNTT · Chuyên ngành Lập trình Ứng dụng Trí tuệ Nhân tạo  
> **Môn học:** Học máy cơ bản (ITA202) · **GVHD:** Lê Hồng Sơn · **Nhóm thực hiện:** Happii — Lớp `AI21301`  
> **Thành viên:** Nguyễn Văn Phúc (`PK04704`) · Thái Hoàng Bảo (`PK04482`) · Hoàng Lê Minh Sang (`PK04346`) · Lục Văn Phương (`PK04457`)

---

## Tổng quan Dự án

**HappiiValue v2** là hệ thống hỗ trợ quyết định đầu tư định lượng chuyên sâu cho **Ngành Ngân hàng Việt Nam** (lõi 18 ngân hàng niêm yết sàn HOSE, hỗ trợ mở rộng thêm các ngân hàng khác trên HNX/UPCoM), kết hợp 3 trụ cột:

1. **AI Định giá Cơ bản (`models/valuation_model.pkl` — Ridge Regression L2 + Random Forest Confidence Band):**
   - Sử dụng dữ liệu thực tế miễn phí từ **DNSE EntradeX / VNDIRECT** (giá OHLCV ngày) và **Vietcap IQ** (BCTC quý chuẩn VAS) giai đoạn `01/2021 – 11/2026` (hơn 25.800 dòng sạch, áp dụng độ trễ công bố BCTC **45 ngày** và chuẩn hóa chia tách để chống rò rỉ dữ liệu).
   - Ước lượng **Giá trị hợp lý (Fair Value)**, biên độ bất định và phân loại tín hiệu **MUA / GIỮ / THẬN TRỌNG**, kèm phân cụm **K-Means (`K = 3`)** theo khẩu vị rủi ro.
2. **Module Phân tích Kỹ thuật & Quản trị Vốn Độc lập (`src/ta_signals/`):**
   - Kiến trúc tách sạch 4 tầng (`ingestion`, `indicators`, `strategy`, `risk_sizing`), hỗ trợ cả **API HOSE trực tuyến** và **nạp file tĩnh `.csv` / `.json`**.
   - Tính chuẩn xác **5 đường EMA (`10, 20, 50, 100, 200`)** và **MACD (`12, 26, 9`)**, quét tín hiệu **MUA / BÁN** theo đồng thời 3 điều kiện ràng buộc, tính **Stop Loss** (`EMA 50` / `ATR 14` / `Đáy-Đỉnh 10 nến`), **Take Profit** (`R:R >= 1:2`) và khối lượng theo công thức:
     $$\text{Khối lượng vào lệnh} = \frac{\text{Tổng vốn} \times \% \text{ Rủi ro}}{|\text{Entry} - \text{Stop Loss}|}$$
3. **Ứng dụng Web Hướng Quyết định (`FastAPI + React`) & Backtest Sát sàn HOSE:**
   - 7 màn hình thực tế (*Tổng quan & Bản đồ Cơ hội*, *Khám phá & So sánh*, *Chi tiết cổ phiếu & Công cụ tính SL/TP*, *Danh mục & Phân bổ tự động từ 2 triệu*, *Theo dõi Watchlist*, *Tín hiệu Kỹ thuật có kéo chuột phóng to & Soi lệnh*, *Kiểm chứng Backtest & Mô hình AI*).
   - Tích hợp **Ngăn xem nhanh (Quick Drawer)**, phím tắt tìm nhanh **`Ctrl+K`**, **Thêm mã Ngân hàng mới** (tự chặn mã ngoài ngành) và **Cập nhật Live từ sàn HOSE**.
   - Bộ mô phỏng **Backtest Walk-Forward** áp dụng đủ phí mua `0.15%`, phí + thuế bán `0.25%`, lô chẵn `100 CP` và chu kỳ `T+2.5`.

---

## Cấu trúc Thư mục

```text
HappiiValue_v2/
├── data/
│   ├── raw/                              # Dữ liệu thô 18 ngân hàng HOSE & VN-Index (.csv)
│   └── processed/                        # Dữ liệu sạch + Feature Engineering (.csv)
├── notebooks/
│   ├── 01_data_collection_and_eda.ipynb        # Lab 1–2: Thu thập, EDA, tiền xử lý
│   ├── 02_baseline_linear_regression.ipynb     # Lab 3–4: Mô hình cơ sở Linear Regression
│   ├── 03_multi_model_and_tuning.ipynb         # Lab 5–7: 5 mô hình, Tuning, K-Means
│   └── 04_backtest_and_20sessions_eval.ipynb   # Lab 8: 20 phiên cuối, Định giá, Backtest
├── src/
│   ├── data_loader.py                    # Tải dữ liệu API mở DNSE / VNDIRECT / Vietcap IQ
│   ├── preprocessing.py                  # Độ trễ BCTC 45 ngày, Split-Adj, Winsorization
│   ├── models.py                         # Huấn luyện, GridSearchCV TimeSeriesSplit & lưu .pkl
│   ├── valuation.py                      # Nạp .pkl qua joblib, tính Fair Value & diễn giải
│   ├── risk_management.py                # Cắt lỗ ATR(14) / cố định %, R:R & lô 100 CP HOSE
│   ├── backtester.py                     # Walk-Forward Backtest sát sàn HOSE
│   └── ta_signals/                       # Module độc lập 5-EMA + MACD & Quản trị vốn (Web + CLI)
├── models/                               # 6 mô hình đã huấn luyện (.pkl) & bảng kết quả (.csv)
├── webapp/
│   ├── backend/                          # FastAPI REST API (14 endpoints) + SPA serving
│   └── frontend/                         # React 18 + Vite 6 + Tailwind CSS + Recharts
├── tests/
│   └── test_ta_signals.py                # 7 Unit Tests tự động cho module 5-EMA + MACD
├── reports/
│   ├── figures/                          # 14 biểu đồ nghiên cứu & kiểm chứng
│   ├── phase1_progress_report/           # Báo cáo tiến độ Giai đoạn 1 (.pdf)
│   ├── phase2_final_report/              # Báo cáo tổng kết rút gọn (.pdf)
│   ├── final_100p_report/                # Báo cáo tổng kết đầy đủ 100 trang (.pdf & builder)
│   └── presentation_slides/              # Slide thuyết trình 16:9 (.pdf & builder)
├── requirements.txt
└── run_app.sh
```

---

## Hướng dẫn Cài đặt & Khởi chạy

### 1. Cài đặt môi trường Python & Frontend
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# (Tùy chọn nếu muốn tự build lại giao diện React)
cd webapp/frontend && npm install && npm run build && cd ../..
```

### 2. Chạy toàn bộ Ứng dụng Web (1 câu lệnh duy nhất)
```bash
chmod +x run_app.sh
./run_app.sh
```
Mở trình duyệt tại: **http://127.0.0.1:8000**

### 3. Chạy độc lập Module Phân tích Kỹ thuật 5-EMA + MACD (CLI)
```bash
# Quét trực tiếp từ API công khai HOSE
.venv/bin/python -m src.ta_signals.cli --source hose --symbol CTG --capital 100000000 --risk 1.5 --rr 2.0 --sl-method ema50 --hose-lot

# Quét từ file CSV tĩnh
.venv/bin/python -m src.ta_signals.cli --source csv --path data/raw/hose_banks_ohlcv_raw.csv --symbol VCB --capital 50000000 --risk 2.0 --rr 2.5
```

### 4. Chạy Kiểm thử Tự động (Unit Tests)
```bash
.venv/bin/python -m unittest tests/test_ta_signals.py -v
```

### 5. Chạy lại Pipeline Dữ liệu, Huấn luyện Mô hình hoặc Xuất lại Báo cáo PDF
```bash
# Tái chạy pipeline ML
PYTHONPATH=. .venv/bin/python src/data_loader.py
PYTHONPATH=. .venv/bin/python src/preprocessing.py
PYTHONPATH=. .venv/bin/python src/models.py

# Xuất lại Báo cáo tổng kết 100 trang (sau khi sửa reports/final_100p_report/report_config.json)
.venv/bin/python reports/final_100p_report/build_report.py
```

---

> **Lưu ý miễn trừ trách nhiệm:** HappiiValue v2 là công cụ hỗ trợ phân tích định lượng và quản trị rủi ro phục vụ mục đích học tập – nghiên cứu, không thực hiện đặt lệnh giao dịch chứng khoán và không cấu thành lời khuyên đầu tư tài chính.
