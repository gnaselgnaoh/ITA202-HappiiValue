import React, { useEffect, useMemo, useState } from 'react'
import {
  Activity,
  Upload,
  Download,
  Play,
  AlertTriangle,
  CheckCircle2,
  XCircle,
  TrendingUp,
  TrendingDown,
  ShieldAlert,
  Info,
  FileSpreadsheet,
  ZoomIn,
  ZoomOut,
  RotateCcw,
  Crosshair,
} from 'lucide-react'
import {
  ResponsiveContainer,
  ComposedChart,
  Line,
  Bar,
  Cell,
  Scatter,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ReferenceLine,
  ReferenceArea,
  Brush,
} from 'recharts'

const EMA_CONFIG = [
  { key: 'ema_10', label: 'EMA 10', color: '#0ea5e9' },
  { key: 'ema_20', label: 'EMA 20', color: '#f59e0b' },
  { key: 'ema_50', label: 'EMA 50', color: '#8b5cf6' },
  { key: 'ema_100', label: 'EMA 100', color: '#ec4899' },
  { key: 'ema_200', label: 'EMA 200', color: '#ef4444' },
]

function BuyArrowShape({ cx, cy }) {
  if (cx == null || cy == null) return null
  return (
    <g transform={`translate(${cx}, ${cy})`}>
      <polygon points="0,-10 -6,2 6,2" fill="#059669" stroke="#ffffff" strokeWidth="1.5" />
    </g>
  )
}

function SellArrowShape({ cx, cy }) {
  if (cx == null || cy == null) return null
  return (
    <g transform={`translate(${cx}, ${cy})`}>
      <polygon points="0,10 -6,-2 6,-2" fill="#e11d48" stroke="#ffffff" strokeWidth="1.5" />
    </g>
  )
}

function formatVnd(val) {
  if (val == null || Number.isNaN(Number(val))) return '—'
  return `${Math.round(Number(val)).toLocaleString('vi-VN')}đ`
}

export default function TechnicalSignalsView({ availableSymbols = [] }) {
  const bankSymbols = useMemo(() => {
    const list = availableSymbols.map((s) => s.symbol)
    return list.length > 0 ? list : ['CTG', 'VCB', 'BID', 'MBB', 'ACB', 'TCB', 'SHB', 'VPB']
  }, [availableSymbols])

  const [source, setSource] = useState('hose_api') // hose_api | upload
  const [symbol, setSymbol] = useState('CTG')
  const [fileFormat, setFileFormat] = useState('csv')
  const [fileName, setFileName] = useState('')
  const [fileContent, setFileContent] = useState('')

  // Risk management parameters (Banking HOSE in VND)
  const [capital, setCapital] = useState(100000000)
  const [riskPct, setRiskPct] = useState(1.5)
  const [rrRatio, setRrRatio] = useState(2.0)
  const [slMethod, setSlMethod] = useState('ema50')
  const [hoseLotRound, setHoseLotRound] = useState(true)

  // Chart range & interactive zoom state
  const [range, setRange] = useState('1Y')
  const [zoomWindow, setZoomWindow] = useState(null) // { startIdx, endIdx } inside chart_series
  const [dragStartDate, setDragStartDate] = useState(null)
  const [dragEndDate, setDragEndDate] = useState(null)

  const [selectedSignal, setSelectedSignal] = useState(null)
  const [data, setData] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const runAnalysis = async (overrides = {}) => {
    setLoading(true)
    setError('')
    const activeSource = overrides.source ?? source
    const activeSymbol = overrides.symbol ?? symbol

    try {
      const resp = await fetch('/api/ta-signals/analyze', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          source: activeSource,
          symbol: activeSymbol,
          file_format: overrides.fileFormat ?? fileFormat,
          file_content: overrides.fileContent ?? fileContent,
          capital: Number(overrides.capital ?? capital),
          risk_pct: Number(riskPct),
          rr_ratio: Number(rrRatio),
          sl_method: slMethod,
          hose_lot_round: Boolean(hoseLotRound),
        }),
      })
      const json = await resp.json()
      if (!resp.ok) {
        throw new Error(json.detail || 'Không thể phân tích dữ liệu.')
      }
      setData(json)
      setZoomWindow(null)
      setSelectedSignal(json.signals && json.signals.length > 0 ? json.signals[0] : null)
    } catch (e) {
      setError(e.message || 'Đã xảy ra lỗi khi quét tín hiệu.')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    runAnalysis({ source: 'hose_api', symbol: 'CTG' })
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [])

  const handleFileUpload = (e) => {
    const file = e.target.files?.[0]
    if (!file) return
    const ext = file.name.toLowerCase().endsWith('.json') ? 'json' : 'csv'
    setFileFormat(ext)
    setFileName(file.name)
    const reader = new FileReader()
    reader.onload = (evt) => {
      setFileContent(String(evt.target?.result || ''))
    }
    reader.readAsText(file)
  }

  const allSeries = useMemo(() => data?.chart_series || [], [data])

  // Preset range bounds
  const presetBounds = useMemo(() => {
    const n = allSeries.length
    if (n === 0) return { startIdx: 0, endIdx: 0 }
    let count = n
    if (range === '3M') count = 65
    else if (range === '6M') count = 130
    else if (range === '1Y') count = 260
    else if (range === '3Y') count = 760
    return { startIdx: Math.max(0, n - count), endIdx: n - 1 }
  }, [allSeries.length, range])

  const activeBounds = zoomWindow || presetBounds

  const visibleSeries = useMemo(() => {
    if (!allSeries.length) return []
    const s = Math.max(0, Math.min(activeBounds.startIdx, allSeries.length - 1))
    const e = Math.max(s, Math.min(activeBounds.endIdx, allSeries.length - 1))
    return allSeries.slice(s, e + 1)
  }, [allSeries, activeBounds])

  const isZoomed = zoomWindow !== null

  const applyPresetRange = (nextRange) => {
    setRange(nextRange)
    setZoomWindow(null)
  }

  // Zoom helpers
  const zoomByFactor = (factor) => {
    const n = allSeries.length
    if (n < 20) return
    const { startIdx, endIdx } = activeBounds
    const currentLen = endIdx - startIdx + 1
    const center = Math.round((startIdx + endIdx) / 2)
    const nextLen = Math.max(20, Math.min(n, Math.round(currentLen * factor)))
    let nextStart = Math.max(0, center - Math.floor(nextLen / 2))
    let nextEnd = nextStart + nextLen - 1
    if (nextEnd >= n) {
      nextEnd = n - 1
      nextStart = Math.max(0, nextEnd - nextLen + 1)
    }
    setZoomWindow({ startIdx: nextStart, endIdx: nextEnd })
  }

  const focusOnSignal = (sig) => {
    if (!sig || !allSeries.length) return
    const pos = allSeries.findIndex((pt) => pt.index === sig.index)
    if (pos < 0) return
    const pad = 35
    const startIdx = Math.max(0, pos - pad)
    const endIdx = Math.min(allSeries.length - 1, pos + pad)
    setZoomWindow({ startIdx, endIdx })
  }

  const handleSelectSignalRow = (sig) => {
    setSelectedSignal(sig)
    // Auto-focus if selected signal is outside current visible window
    const pos = allSeries.findIndex((pt) => pt.index === sig.index)
    if (pos >= 0 && (pos < activeBounds.startIdx || pos > activeBounds.endIdx)) {
      focusOnSignal(sig)
    }
  }

  // Drag-to-zoom handlers on Main Price Chart
  const handleChartMouseDown = (e) => {
    if (e && e.activeLabel) {
      setDragStartDate(e.activeLabel)
      setDragEndDate(e.activeLabel)
    }
  }

  const handleChartMouseMove = (e) => {
    if (dragStartDate && e && e.activeLabel) {
      setDragEndDate(e.activeLabel)
    }
  }

  const handleChartMouseUp = () => {
    if (!dragStartDate || !dragEndDate) {
      setDragStartDate(null)
      setDragEndDate(null)
      return
    }
    if (dragStartDate !== dragEndDate && allSeries.length > 0) {
      const i1 = allSeries.findIndex((d) => d.date === dragStartDate)
      const i2 = allSeries.findIndex((d) => d.date === dragEndDate)
      if (i1 >= 0 && i2 >= 0) {
        const left = Math.min(i1, i2)
        const right = Math.max(i1, i2)
        if (right - left >= 5) {
          setZoomWindow({ startIdx: left, endIdx: right })
        }
      }
    }
    setDragStartDate(null)
    setDragEndDate(null)
  }

  const exportSignalsCsv = () => {
    if (!data?.signals?.length) return
    const headers = [
      'Thoi_gian',
      'Loai_lenh',
      'Entry',
      'Stop_Loss',
      'Take_Profit',
      'RR',
      'Khoi_luong',
      'Rui_ro_du_kien',
      'Phuong_phap_SL',
    ]
    const rows = data.signals.map((s) =>
      [
        s.timestamp,
        s.signal,
        s.entry_price,
        s.stop_loss,
        s.take_profit,
        `1:${s.rr_ratio}`,
        s.position_size,
        s.risk_amount,
        `"${s.sl_method_label}"`,
      ].join(',')
    )
    const blob = new Blob([[headers.join(','), ...rows].join('\n')], {
      type: 'text/csv;charset=utf-8;',
    })
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = `ta_signals_${data.quality_report?.symbol || 'hose'}.csv`
    a.click()
    URL.revokeObjectURL(url)
  }

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3">
        <div>
          <div className="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full bg-indigo-50 text-indigo-700 text-xs font-semibold mb-1.5">
            <Activity className="w-3.5 h-3.5" />
            Module Phân tích Kỹ thuật &amp; Quản trị Vốn — Ngành Ngân hàng HOSE
          </div>
          <h1 className="text-2xl font-bold text-slate-900">Quét Tín hiệu Giao dịch Tự động (5-EMA + MACD)</h1>
          <p className="text-sm text-slate-500 mt-0.5">
            Tự động tính 5 đường EMA (10, 20, 50, 100, 200) &amp; MACD (12, 26, 9) cho cổ phiếu Ngân hàng, lọc điểm vào lệnh theo 3 điều kiện đồng thời và tính khối lượng theo % rủi ro tài khoản.
          </p>
        </div>
      </div>

      {/* Control Panel */}
      <div className="bg-white rounded-2xl border border-slate-200/80 shadow-xs p-5 space-y-5">
        {/* Source Tabs (2 sources strictly for Banking Sector: Public HOSE API + Static CSV/JSON) */}
        <div className="flex flex-wrap items-center justify-between gap-3 pb-4 border-b border-slate-100">
          <div className="flex flex-wrap gap-2">
            {[
              { id: 'hose_api', label: 'API Ngân hàng HOSE (Trực tuyến)' },
              { id: 'upload', label: 'Nạp File Tĩnh (.CSV / .JSON)' },
            ].map((item) => (
              <button
                key={item.id}
                onClick={() => {
                  setSource(item.id)
                  setError('')
                }}
                className={`px-3.5 py-2 rounded-xl text-xs font-semibold transition cursor-pointer ${
                  source === item.id
                    ? 'bg-slate-900 text-white shadow-xs'
                    : 'bg-slate-100 text-slate-600 hover:bg-slate-200/70'
                }`}
              >
                {item.label}
              </button>
            ))}
          </div>

          {source === 'upload' && (
            <div className="flex items-center gap-2 text-xs">
              <span className="text-slate-400">Chưa có file?</span>
              <a
                href="/api/ta-signals/sample/csv?symbol=CTG"
                className="inline-flex items-center gap-1 px-2.5 py-1.5 rounded-lg bg-emerald-50 text-emerald-700 font-semibold hover:bg-emerald-100 transition"
              >
                <Download className="w-3.5 h-3.5" /> Mẫu .CSV (CTG)
              </a>
              <a
                href="/api/ta-signals/sample/json?symbol=CTG"
                className="inline-flex items-center gap-1 px-2.5 py-1.5 rounded-lg bg-sky-50 text-sky-700 font-semibold hover:bg-sky-100 transition"
              >
                <Download className="w-3.5 h-3.5" /> Mẫu .JSON (CTG)
              </a>
            </div>
          )}
        </div>

        {/* Inputs Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-6 gap-3.5 items-end">
          {source === 'hose_api' ? (
            <div className="lg:col-span-1">
              <label className="block text-xs font-semibold text-slate-600 mb-1.5">Mã Ngân hàng HOSE</label>
              <select
                value={symbol}
                onChange={(e) => setSymbol(e.target.value)}
                className="w-full px-3 py-2.5 rounded-xl border border-slate-200 text-sm font-semibold text-slate-900 bg-slate-50 focus:bg-white focus:outline-none focus:ring-2 focus:ring-emerald-500/30"
              >
                {bankSymbols.map((s) => (
                  <option key={s} value={s}>
                    {s}
                  </option>
                ))}
              </select>
            </div>
          ) : (
            <div className="md:col-span-2 lg:col-span-1">
              <label className="block text-xs font-semibold text-slate-600 mb-1.5">
                File OHLCV (.csv / .json)
              </label>
              <label className="flex items-center justify-between gap-2 px-3 py-2.5 rounded-xl border border-dashed border-slate-300 hover:border-emerald-500 bg-slate-50 cursor-pointer transition">
                <span className="flex items-center gap-2 text-xs text-slate-600 truncate">
                  <Upload className="w-4 h-4 text-emerald-600 shrink-0" />
                  {fileName || 'Chọn file...'}
                </span>
                <span className="px-1.5 py-0.5 rounded bg-white border border-slate-200 text-[10px] font-semibold text-slate-700 uppercase">
                  {fileFormat}
                </span>
                <input
                  type="file"
                  accept=".csv,.json,text/csv,application/json"
                  onChange={handleFileUpload}
                  className="hidden"
                />
              </label>
            </div>
          )}

          {/* Capital */}
          <div>
            <label className="block text-xs font-semibold text-slate-600 mb-1.5">Tổng vốn (VND)</label>
            <input
              type="number"
              min={2000000}
              step={5000000}
              value={capital}
              onChange={(e) => setCapital(Number(e.target.value))}
              className="w-full px-3 py-2.5 rounded-xl border border-slate-200 text-sm font-semibold text-slate-900 bg-slate-50 focus:bg-white"
            />
          </div>

          {/* Risk % */}
          <div>
            <label className="block text-xs font-semibold text-slate-600 mb-1.5">Rủi ro tối đa / lệnh (%)</label>
            <input
              type="number"
              min={0.25}
              max={10}
              step={0.25}
              value={riskPct}
              onChange={(e) => setRiskPct(Number(e.target.value))}
              className="w-full px-3 py-2.5 rounded-xl border border-slate-200 text-sm font-semibold text-slate-900 bg-slate-50 focus:bg-white"
            />
          </div>

          {/* R:R Ratio */}
          <div>
            <label className="block text-xs font-semibold text-slate-600 mb-1.5">Tỷ lệ R:R (tối thiểu 2.0)</label>
            <input
              type="number"
              min={2.0}
              max={10.0}
              step={0.5}
              value={rrRatio}
              onChange={(e) => setRrRatio(Math.max(2.0, Number(e.target.value)))}
              className="w-full px-3 py-2.5 rounded-xl border border-slate-200 text-sm font-semibold text-slate-900 bg-slate-50 focus:bg-white"
            />
          </div>

          {/* SL Method */}
          <div>
            <label className="block text-xs font-semibold text-slate-600 mb-1.5">Phương pháp Cắt lỗ (SL)</label>
            <select
              value={slMethod}
              onChange={(e) => setSlMethod(e.target.value)}
              className="w-full px-3 py-2.5 rounded-xl border border-slate-200 text-sm font-semibold text-slate-900 bg-slate-50"
            >
              <option value="ema50">Theo đường EMA 50</option>
              <option value="atr">Theo biên độ ATR (14)</option>
              <option value="swing">Đáy / Đỉnh 10 nến gần nhất</option>
            </select>
          </div>

          {/* Submit */}
          <div>
            <button
              onClick={() => runAnalysis()}
              disabled={loading}
              className="w-full inline-flex items-center justify-center gap-2 px-4 py-2.5 rounded-xl bg-emerald-600 hover:bg-emerald-700 disabled:opacity-50 text-white text-sm font-bold shadow-xs transition cursor-pointer"
            >
              <Play className="w-4 h-4 fill-current" />
              {loading ? 'Đang quét...' : 'Quét tín hiệu'}
            </button>
          </div>
        </div>

        {/* HOSE Lot toggle */}
        <div className="flex flex-wrap items-center justify-between gap-2 pt-1 text-xs text-slate-500">
          <label className="inline-flex items-center gap-2 cursor-pointer select-none">
            <input
              type="checkbox"
              checked={hoseLotRound}
              onChange={(e) => setHoseLotRound(e.target.checked)}
              className="rounded border-slate-300 text-emerald-600 focus:ring-emerald-500"
            />
            <span>Làm tròn khối lượng theo lô 100 CP sàn HOSE (tắt nếu muốn xem số lẻ chuẩn công thức)</span>
          </label>
          <span className="text-[11px] text-slate-400">
            Công thức: Khối lượng = (Tổng vốn × % Rủi ro) / |Entry − Stop Loss|
          </span>
        </div>
      </div>

      {/* Error State */}
      {error && (
        <div className="p-4 rounded-2xl bg-rose-50 border border-rose-200 text-rose-800 flex items-start gap-3 text-sm">
          <AlertTriangle className="w-5 h-5 text-rose-600 shrink-0 mt-0.5" />
          <div>
            <div className="font-bold">Không thể chạy quét tín hiệu</div>
            <div className="text-rose-700 mt-0.5">{error}</div>
          </div>
        </div>
      )}

      {/* Results */}
      {data && (
        <>
          {/* Data Quality Warnings */}
          {data.quality_report?.warnings?.length > 0 && (
            <div className="p-4 rounded-2xl bg-amber-50 border border-amber-200 text-amber-900 space-y-1 text-xs">
              <div className="font-bold flex items-center gap-1.5 text-sm">
                <AlertTriangle className="w-4 h-4 text-amber-600" />
                Lưu ý chất lượng dữ liệu đầu vào
              </div>
              {data.quality_report.warnings.map((w, i) => (
                <p key={i} className="leading-relaxed">
                  • {w}
                </p>
              ))}
            </div>
          )}

          {/* KPI Summary Row */}
          <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="bg-white rounded-2xl border border-slate-200/80 p-4">
              <div className="text-xs text-slate-500 font-medium">Nguồn &amp; Phạm vi nến</div>
              <div className="text-lg font-bold text-slate-900 mt-1">
                {data.quality_report.symbol} · {data.quality_report.valid_rows.toLocaleString('vi-VN')} nến
              </div>
              <div className="text-[11px] text-slate-400 mt-0.5">
                {data.quality_report.start_date} → {data.quality_report.end_date}
              </div>
            </div>

            <div className="bg-white rounded-2xl border border-slate-200/80 p-4">
              <div className="text-xs text-slate-500 font-medium">Tổng tín hiệu hợp lệ</div>
              <div className="text-2xl font-bold text-slate-900 mt-1">{data.summary.total_signals}</div>
              <div className="text-[11px] text-slate-500 mt-0.5 flex items-center gap-2">
                <span className="text-emerald-600 font-semibold">{data.summary.buy_signals} MUA</span>
                <span>·</span>
                <span className="text-rose-600 font-semibold">{data.summary.sell_signals} BÁN</span>
              </div>
            </div>

            <div className="bg-white rounded-2xl border border-slate-200/80 p-4">
              <div className="text-xs text-slate-500 font-medium">Ngân sách rủi ro / lệnh</div>
              <div className="text-xl font-bold text-slate-900 mt-1">
                {formatVnd((capital * riskPct) / 100)}
              </div>
              <div className="text-[11px] text-slate-400 mt-0.5">
                Tối đa {riskPct}% tổng vốn · R:R mục tiêu 1:{rrRatio}
              </div>
            </div>

            <div className="bg-white rounded-2xl border border-slate-200/80 p-4">
              <div className="text-xs text-slate-500 font-medium">Nến đóng cửa gần nhất</div>
              <div className="flex items-center gap-2 mt-1">
                <span className="text-lg font-bold text-slate-900">
                  {formatVnd(data.latest_status.close)}
                </span>
                <span
                  className={`px-2 py-0.5 rounded-full text-[11px] font-bold ${
                    data.latest_status.signal === 'BUY'
                      ? 'bg-emerald-100 text-emerald-700'
                      : data.latest_status.signal === 'SELL'
                      ? 'bg-rose-100 text-rose-700'
                      : 'bg-slate-100 text-slate-600'
                  }`}
                >
                  {data.latest_status.signal === 'NONE' ? 'Chưa có tín hiệu' : data.latest_status.signal}
                </span>
              </div>
              <div className="text-[11px] text-slate-400 mt-0.5">Ngày {data.latest_status.timestamp}</div>
            </div>
          </div>

          {/* 3-Condition Diagnostic Checklist for Latest Candle */}
          {data.latest_status?.ready && (
            <div className="bg-white rounded-2xl border border-slate-200/80 p-4 grid grid-cols-1 md:grid-cols-2 gap-4">
              <div className="p-3 rounded-xl bg-emerald-50/50 border border-emerald-100 space-y-1.5">
                <div className="text-xs font-bold text-emerald-800 flex items-center gap-1.5">
                  <TrendingUp className="w-4 h-4" /> Kiểm tra 3 điều kiện MUA (nến {data.latest_status.timestamp})
                </div>
                {[
                  ['above_5ema', '1. Giá đóng cửa nằm trên cả 5 đường EMA (10, 20, 50, 100, 200)'],
                  ['cross_and_slope_3ema', '2. Nến cắt lên đồng thời EMA 10/20/50 & cả 3 đường đang dốc lên'],
                  ['macd_bullish_turn', '3. MACD chuyển sang tăng (Histogram âm→dương hoặc MACD cắt lên Signal)'],
                ].map(([k, text]) => {
                  const ok = Boolean(data.latest_status.buy_checks?.[k])
                  return (
                    <div key={k} className="flex items-center gap-2 text-xs text-slate-700">
                      {ok ? (
                        <CheckCircle2 className="w-4 h-4 text-emerald-600 shrink-0" />
                      ) : (
                        <XCircle className="w-4 h-4 text-slate-300 shrink-0" />
                      )}
                      <span className={ok ? 'font-semibold text-emerald-900' : 'text-slate-500'}>{text}</span>
                    </div>
                  )
                })}
              </div>

              <div className="p-3 rounded-xl bg-rose-50/50 border border-rose-100 space-y-1.5">
                <div className="text-xs font-bold text-rose-800 flex items-center gap-1.5">
                  <TrendingDown className="w-4 h-4" /> Kiểm tra 3 điều kiện BÁN (nến {data.latest_status.timestamp})
                </div>
                {[
                  ['below_5ema', '1. Giá đóng cửa nằm dưới cả 5 đường EMA (10, 20, 50, 100, 200)'],
                  ['cross_and_slope_3ema', '2. Nến cắt xuống đồng thời EMA 10/20/50 & cả 3 đường đang dốc xuống'],
                  ['macd_bearish_turn', '3. MACD chuyển sang giảm (Histogram dương→âm hoặc MACD cắt xuống Signal)'],
                ].map(([k, text]) => {
                  const ok = Boolean(data.latest_status.sell_checks?.[k])
                  return (
                    <div key={k} className="flex items-center gap-2 text-xs text-slate-700">
                      {ok ? (
                        <CheckCircle2 className="w-4 h-4 text-rose-600 shrink-0" />
                      ) : (
                        <XCircle className="w-4 h-4 text-slate-300 shrink-0" />
                      )}
                      <span className={ok ? 'font-semibold text-rose-900' : 'text-slate-500'}>{text}</span>
                    </div>
                  )
                })}
              </div>
            </div>
          )}

          {/* Synchronized Interactive Zoomable Price + 5 EMA + MACD Chart */}
          <div className="bg-white rounded-2xl border border-slate-200/80 shadow-xs p-5 space-y-4 select-none">
            <div className="flex flex-wrap items-center justify-between gap-3">
              <div>
                <h2 className="font-bold text-slate-900 text-base">
                  Biểu đồ Giá, 5 đường EMA, MACD &amp; Điểm Tín hiệu ({data.quality_report.symbol})
                </h2>
                <p className="text-xs text-slate-500">
                  <strong>Kéo chuột trực tiếp trên biểu đồ</strong> hoặc kéo thanh trượt bên dưới để phóng to bất kỳ khoảng nào · Tam giác xanh = BUY · Tam giác đỏ = SELL.
                </p>
              </div>

              {/* Zoom & Timeframe Toolbar */}
              <div className="flex flex-wrap items-center gap-2">
                <div className="flex items-center gap-1 bg-slate-100 p-1 rounded-xl">
                  <button
                    onClick={() => zoomByFactor(0.6)}
                    title="Phóng to"
                    className="p-1.5 rounded-lg text-slate-600 hover:bg-white hover:text-slate-900 transition cursor-pointer"
                  >
                    <ZoomIn className="w-3.5 h-3.5" />
                  </button>
                  <button
                    onClick={() => zoomByFactor(1.6)}
                    title="Thu nhỏ"
                    className="p-1.5 rounded-lg text-slate-600 hover:bg-white hover:text-slate-900 transition cursor-pointer"
                  >
                    <ZoomOut className="w-3.5 h-3.5" />
                  </button>
                  {selectedSignal && (
                    <button
                      onClick={() => focusOnSignal(selectedSignal)}
                      title="Phóng to chi tiết quanh lệnh đang chọn"
                      className="inline-flex items-center gap-1 px-2 py-1 rounded-lg text-xs font-semibold text-emerald-700 hover:bg-white transition cursor-pointer"
                    >
                      <Crosshair className="w-3.5 h-3.5" />
                      Soi lệnh
                    </button>
                  )}
                  {isZoomed && (
                    <button
                      onClick={() => setZoomWindow(null)}
                      title="Đặt lại khung nhìn"
                      className="inline-flex items-center gap-1 px-2 py-1 rounded-lg text-xs font-semibold text-rose-600 hover:bg-white transition cursor-pointer"
                    >
                      <RotateCcw className="w-3.5 h-3.5" />
                      Đặt lại
                    </button>
                  )}
                </div>

                <div className="flex items-center gap-1 bg-slate-100 p-1 rounded-xl">
                  {['3M', '6M', '1Y', '3Y', 'ALL'].map((r) => (
                    <button
                      key={r}
                      onClick={() => applyPresetRange(r)}
                      className={`px-2.5 py-1 rounded-lg text-xs font-semibold cursor-pointer transition ${
                        !isZoomed && range === r
                          ? 'bg-white text-slate-900 shadow-xs'
                          : 'text-slate-500 hover:text-slate-800'
                      }`}
                    >
                      {r}
                    </button>
                  ))}
                </div>
              </div>
            </div>

            {/* Legend */}
            <div className="flex flex-wrap items-center gap-3 text-[11px] font-medium text-slate-600">
              <span className="inline-flex items-center gap-1.5">
                <span className="w-3 h-0.5 bg-slate-900 inline-block" /> Giá đóng cửa
              </span>
              {EMA_CONFIG.map((e) => (
                <span key={e.key} className="inline-flex items-center gap-1.5">
                  <span className="w-3 h-0.5 inline-block" style={{ backgroundColor: e.color }} />
                  {e.label}
                </span>
              ))}
              {visibleSeries.length > 0 && (
                <span className="text-[11px] text-slate-400">
                  ({visibleSeries[0].date} → {visibleSeries[visibleSeries.length - 1].date} · {visibleSeries.length} nến)
                </span>
              )}
              {selectedSignal && (
                <span className="ml-auto inline-flex items-center gap-2 px-2.5 py-1 rounded-lg bg-slate-100 text-slate-700 font-semibold">
                  Lệnh {selectedSignal.signal} ({selectedSignal.timestamp}):
                  <span className="text-sky-700">Entry {formatVnd(selectedSignal.entry_price)}</span>
                  <span className="text-rose-600">SL {formatVnd(selectedSignal.stop_loss)}</span>
                  <span className="text-emerald-700">TP {formatVnd(selectedSignal.take_profit)}</span>
                </span>
              )}
            </div>

            {/* Main Price + 5 EMA Chart (Drag to Zoom) */}
            <div className="h-80 w-full cursor-crosshair">
              <ResponsiveContainer width="100%" height="100%">
                <ComposedChart
                  data={visibleSeries}
                  syncId="ta-sync"
                  margin={{ top: 10, right: 16, left: 4, bottom: 0 }}
                  onMouseDown={handleChartMouseDown}
                  onMouseMove={handleChartMouseMove}
                  onMouseUp={handleChartMouseUp}
                  onMouseLeave={handleChartMouseUp}
                >
                  <CartesianGrid strokeDasharray="3 3" stroke="#f1f5f9" />
                  <XAxis dataKey="date" tick={{ fontSize: 11, fill: '#94a3b8' }} minTickGap={36} />
                  <YAxis
                    domain={['auto', 'auto']}
                    tick={{ fontSize: 11, fill: '#94a3b8' }}
                    width={64}
                    tickFormatter={(v) => `${(v / 1000).toFixed(1)}k`}
                  />
                  <Tooltip
                    contentStyle={{
                      borderRadius: 12,
                      border: '1px solid #e2e8f0',
                      fontSize: 12,
                    }}
                    formatter={(val, name) => [formatVnd(val), name]}
                  />
                  <Line type="monotone" dataKey="close" name="Giá đóng cửa" stroke="#0f172a" strokeWidth={1.8} dot={false} isAnimationActive={false} />
                  {EMA_CONFIG.map((e) => (
                    <Line
                      key={e.key}
                      type="monotone"
                      dataKey={e.key}
                      name={e.label}
                      stroke={e.color}
                      strokeWidth={1.2}
                      dot={false}
                      connectNulls={false}
                      isAnimationActive={false}
                    />
                  ))}
                  {selectedSignal && (
                    <>
                      <ReferenceLine
                        y={selectedSignal.entry_price}
                        stroke="#0284c7"
                        strokeDasharray="4 4"
                        label={{ value: 'Entry', position: 'insideTopRight', fill: '#0284c7', fontSize: 11 }}
                      />
                      <ReferenceLine
                        y={selectedSignal.stop_loss}
                        stroke="#e11d48"
                        strokeDasharray="4 4"
                        label={{ value: 'SL', position: 'insideBottomRight', fill: '#e11d48', fontSize: 11 }}
                      />
                      <ReferenceLine
                        y={selectedSignal.take_profit}
                        stroke="#059669"
                        strokeDasharray="4 4"
                        label={{ value: 'TP', position: 'insideTopRight', fill: '#059669', fontSize: 11 }}
                      />
                    </>
                  )}
                  {dragStartDate && dragEndDate && (
                    <ReferenceArea x1={dragStartDate} x2={dragEndDate} strokeOpacity={0.3} fill="#0ea5e9" fillOpacity={0.18} />
                  )}
                  <Scatter dataKey="buy_marker" name="Tín hiệu MUA" shape={<BuyArrowShape />} isAnimationActive={false} />
                  <Scatter dataKey="sell_marker" name="Tín hiệu BÁN" shape={<SellArrowShape />} isAnimationActive={false} />
                </ComposedChart>
              </ResponsiveContainer>
            </div>

            {/* MACD (12, 26, 9) Sub-chart */}
            <div>
              <div className="text-xs font-bold text-slate-600 mb-1.5">
                Động lượng MACD (12, 26, 9) — Đường MACD (Xanh) · Signal (Cam) · Histogram (Cột)
              </div>
              <div className="h-40 w-full">
                <ResponsiveContainer width="100%" height="100%">
                  <ComposedChart data={visibleSeries} syncId="ta-sync" margin={{ top: 4, right: 16, left: 4, bottom: 0 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#f1f5f9" />
                    <XAxis dataKey="date" tick={{ fontSize: 10, fill: '#94a3b8' }} minTickGap={36} />
                    <YAxis tick={{ fontSize: 10, fill: '#94a3b8' }} width={64} />
                    <Tooltip
                      contentStyle={{
                        borderRadius: 12,
                        border: '1px solid #e2e8f0',
                        fontSize: 12,
                      }}
                    />
                    <ReferenceLine y={0} stroke="#94a3b8" strokeDasharray="2 2" />
                    <Bar dataKey="macd_hist" name="Histogram" isAnimationActive={false}>
                      {visibleSeries.map((entry, idx) => (
                        <Cell
                          key={`hist-${idx}`}
                          fill={(entry.macd_hist ?? 0) >= 0 ? '#10b981' : '#f43f5e'}
                          fillOpacity={0.65}
                        />
                      ))}
                    </Bar>
                    <Line type="monotone" dataKey="macd" name="MACD" stroke="#2563eb" strokeWidth={1.5} dot={false} isAnimationActive={false} />
                    <Line
                      type="monotone"
                      dataKey="macd_signal"
                      name="Signal"
                      stroke="#f97316"
                      strokeWidth={1.3}
                      dot={false}
                      isAnimationActive={false}
                    />
                  </ComposedChart>
                </ResponsiveContainer>
              </div>
            </div>

            {/* Interactive Timeline Overview Brush Slider (Pan & Resize Window across Full History) */}
            {allSeries.length > 25 && (
              <div className="pt-1">
                <div className="text-[11px] text-slate-400 mb-1">
                  Thanh trượt toàn lịch sử (kéo 2 đầu để thu phóng hoặc kéo giữa để trượt sang trái/phải):
                </div>
                <div className="h-11 w-full">
                  <ResponsiveContainer width="100%" height="100%">
                    <ComposedChart data={allSeries} margin={{ top: 0, right: 16, left: 68, bottom: 0 }}>
                      <Brush
                        dataKey="date"
                        height={30}
                        stroke="#059669"
                        fill="#f8fafc"
                        travellerWidth={10}
                        startIndex={activeBounds.startIdx}
                        endIndex={activeBounds.endIdx}
                        onChange={(rangeObj) => {
                          if (
                            rangeObj &&
                            typeof rangeObj.startIndex === 'number' &&
                            typeof rangeObj.endIndex === 'number' &&
                            rangeObj.endIndex - rangeObj.startIndex >= 5
                          ) {
                            setZoomWindow({
                              startIdx: rangeObj.startIndex,
                              endIdx: rangeObj.endIndex,
                            })
                          }
                        }}
                      />
                    </ComposedChart>
                  </ResponsiveContainer>
                </div>
              </div>
            )}
          </div>

          {/* Signals & Risk-Managed Trade Plans Table */}
          <div className="bg-white rounded-2xl border border-slate-200/80 shadow-xs overflow-hidden">
            <div className="p-5 border-b border-slate-100 flex flex-wrap items-center justify-between gap-3">
              <div>
                <h2 className="font-bold text-slate-900 text-base">
                  Bảng Kế hoạch Giao dịch &amp; Quản trị Vốn ({data.signals.length} tín hiệu)
                </h2>
                <p className="text-xs text-slate-500 mt-0.5">
                  Lưu ý sàn HOSE: Tín hiệu BÁN (SELL) dùng để thoát lệnh / chốt lời / cảnh báo đảo chiều giảm (HOSE không hỗ trợ bán khống). Bấm vào dòng bất kỳ để chiếu &amp; soi lệnh trên biểu đồ.
                </p>
              </div>
              {data.signals.length > 0 && (
                <button
                  onClick={exportSignalsCsv}
                  className="inline-flex items-center gap-1.5 px-3 py-2 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs font-semibold transition cursor-pointer"
                >
                  <FileSpreadsheet className="w-3.5 h-3.5" />
                  Xuất bảng CSV
                </button>
              )}
            </div>

            {data.signals.length === 0 ? (
              <div className="p-10 text-center space-y-2">
                <ShieldAlert className="w-8 h-8 text-slate-300 mx-auto" />
                <div className="font-semibold text-slate-700 text-sm">
                  Không phát hiện tín hiệu nào thỏa mãn đồng thời cả 3 điều kiện trong chuỗi dữ liệu này.
                </div>
                <p className="text-xs text-slate-400 max-w-md mx-auto">
                  Bộ quy tắc 5-EMA + Cắt/Dốc 3 đường EMA 10/20/50 + MACD đảo chiều lọc rất chặt để hạn chế nhiễu. Hãy thử chọn mã khác (như CTG, MBB, ACB, VCB) hoặc chuỗi dữ liệu dài hơn 200 nến.
                </p>
              </div>
            ) : (
              <div className="overflow-x-auto">
                <table className="w-full text-sm">
                  <thead className="bg-slate-50 text-slate-500 text-xs uppercase">
                    <tr>
                      <th className="py-3 px-4 text-left">Thời gian</th>
                      <th className="py-3 px-3 text-left">Loại lệnh</th>
                      <th className="py-3 px-3 text-right">Entry</th>
                      <th className="py-3 px-3 text-right">Stop Loss</th>
                      <th className="py-3 px-3 text-right">Take Profit (1:{rrRatio})</th>
                      <th className="py-3 px-3 text-right">Khối lượng vào lệnh</th>
                      <th className="py-3 px-4 text-right">Rủi ro dự kiến</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-100">
                    {data.signals.map((sig) => {
                      const isSelected = selectedSignal?.index === sig.index
                      return (
                        <tr
                          key={`${sig.index}-${sig.signal}`}
                          onClick={() => handleSelectSignalRow(sig)}
                          className={`cursor-pointer transition ${
                            isSelected ? 'bg-emerald-50/70' : 'hover:bg-slate-50'
                          }`}
                        >
                          <td className="py-3 px-4 font-semibold text-slate-800 whitespace-nowrap">
                            {sig.timestamp}
                          </td>
                          <td className="py-3 px-3">
                            <span
                              className={`inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-xs font-bold ${
                                sig.signal === 'BUY'
                                  ? 'bg-emerald-100 text-emerald-700'
                                  : 'bg-rose-100 text-rose-700'
                              }`}
                            >
                              {sig.signal === 'BUY' ? 'MUA (BUY)' : 'BÁN (SELL)'}
                            </span>
                          </td>
                          <td className="py-3 px-3 text-right font-semibold text-slate-900">
                            {formatVnd(sig.entry_price)}
                          </td>
                          <td className="py-3 px-3 text-right">
                            <div className="font-semibold text-rose-600">{formatVnd(sig.stop_loss)}</div>
                            <div className="text-[11px] text-slate-400">
                              -{sig.sl_distance_pct}% · {sig.sl_method_label}
                            </div>
                          </td>
                          <td className="py-3 px-3 text-right">
                            <div className="font-semibold text-emerald-700">{formatVnd(sig.take_profit)}</div>
                            <div className="text-[11px] text-slate-400">+{sig.tp_distance_pct}%</div>
                          </td>
                          <td className="py-3 px-3 text-right">
                            <div className="font-bold text-slate-900">
                              {Number(sig.position_size).toLocaleString('vi-VN')} CP
                            </div>
                            <div className="text-[11px] text-slate-400">
                              Giá trị: {formatVnd(sig.position_value)}
                            </div>
                          </td>
                          <td className="py-3 px-4 text-right">
                            <div className="font-semibold text-slate-900">{formatVnd(sig.risk_amount)}</div>
                            {sig.note && (
                              <div className="text-[10px] text-amber-600 flex items-center justify-end gap-1 mt-0.5">
                                <Info className="w-3 h-3 shrink-0" /> {sig.note}
                              </div>
                            )}
                          </td>
                        </tr>
                      )
                    })}
                  </tbody>
                </table>
              </div>
            )}
          </div>
        </>
      )}
    </div>
  )
}
