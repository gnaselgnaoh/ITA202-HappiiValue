# Module Gợi Ý Giao Dịch Tự Động (5-EMA + MACD & Quản Trị Rủi Ro)

Module độc lập nằm tại `src/ta_signals/`, tách biệt rõ 4 tầng theo kiến trúc sạch:

| File | Trách nhiệm |
| :--- | :--- |
| `ingestion.py` | Tiếp nhận & kiểm tra dữ liệu OHLCV ngành Ngân hàng từ **File `.csv` / `.json`** hoặc **API công khai** (DNSE/VNDIRECT HOSE). Tự kiểm tra thiếu cột, lọc NaN, khử trùng lặp và sắp xếp thời gian tăng dần. |
| `indicators.py` | Tính chuẩn xác **5 đường EMA** (`10, 20, 50, 100, 200`), **MACD (12, 26, 9)** (`MACD`, `Signal`, `Histogram`) và **ATR (14)**. |
| `strategy.py` | Quét tín hiệu **BUY** và **SELL** khi thỏa mãn đồng thời **cả 3 điều kiện**: vị thế giá so với 5 EMA, nến cắt đồng thời + độ dốc 3 đường EMA `10/20/50`, và đảo chiều động lượng MACD. |
| `risk_sizing.py` | Tính **Entry**, **Stop Loss** (`EMA 50` / `ATR 14` / `Đáy-Đỉnh gần nhất`), **Take Profit** theo `R:R` (tối thiểu `1:2`), và **Khối lượng vào lệnh** theo công thức: `Khối lượng = (Tổng vốn × % Rủi ro) / |Entry - Stop Loss|`. |
| `cli.py` | Chạy độc lập ngay trên Console/Terminal mà không cần mở Web App. |

## Hướng dẫn chạy thử độc lập (CLI)

Từ thư mục gốc dự án (`HappiiValue_v2`):

```bash
# 1. Quét tín hiệu cổ phiếu HOSE trực tiếp từ API công khai (DNSE / VNDIRECT)
.venv/bin/python -m src.ta_signals.cli --source hose --symbol CTG --capital 100000000 --risk 1.5 --rr 2.0 --sl-method ema50 --hose-lot

# 2. Quét tín hiệu từ file CSV tĩnh
.venv/bin/python -m src.ta_signals.cli --source csv --path data/raw/hose_banks_ohlcv_raw.csv --symbol VCB --capital 50000000 --risk 2.0 --rr 2.5
```

## Chạy kiểm thử đơn vị (Unit Tests)

```bash
.venv/bin/python -m pytest tests/test_ta_signals.py -v
```

## Sử dụng trên Giao diện Web

Khởi động Web App (`./run_app.sh`), mở **`http://127.0.0.1:8000`** và chọn mục **`Tín hiệu Kỹ thuật`** trên thanh điều hướng bên trái.
