import React, { useEffect, useMemo, useState } from 'react'
import {
  Play,
  TrendingUp,
  ShieldCheck,
  Award,
  Activity,
  FileSpreadsheet,
  ZoomIn,
  ZoomOut,
  RotateCcw,
  Receipt,
} from 'lucide-react'
import {
  ResponsiveContainer,
  ComposedChart,
  AreaChart,
  Area,
  Line,
  Scatter,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid,
  Legend,
  ReferenceArea,
  Brush,
} from 'recharts'
import { formatVnd, formatMillionVnd, formatPct, formatDateVn } from '../utils/format'

function BuyDot({ cx, cy }) {
  if (cx == null || cy == null) return null
  return (
    <g transform={`translate(${cx}, ${cy})`}>
      <polygon points="0,-8 -5,3 5,3" fill="#059669" stroke="#ffffff" strokeWidth="1.2" />
    </g>
  )
}

function SellDot({ cx, cy }) {
  if (cx == null || cy == null) return null
  return (
    <g transform={`translate(${cx}, ${cy})`}>
      <polygon points="0,8 -5,-3 5,-3" fill="#e11d48" stroke="#ffffff" strokeWidth="1.2" />
    </g>
  )
}

export default function BacktestView({ latestDate }) {
  const [capitalMillion, setCapitalMillion] = useState(100)
  const [startDate, setStartDate] = useState('2025-01-02')
  const [endDate, setEndDate] = useState(latestDate || '2026-11-13')
  const [stopMode, setStopMode] = useState('atr')
  const [fixedStopPct, setFixedStopPct] = useState(7)
  const [entryUpside, setEntryUpside] = useState(15)

  const [tradeFilter, setTradeFilter] = useState('ALL') // ALL | TP | SL
  const [zoomWindow, setZoomWindow] = useState(null)
  const [dragStart, setDragStart] = useState(null)
  const [dragEnd, setDragEnd] = useState(null)

  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const runSimulation = () => {
    setLoading(true)
    setError(null)
    fetch('/api/backtest', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        start_date: startDate,
        end_date: endDate,
        initial_capital: (Number(capitalMillion) || 100) * 1_000_000,
        entry_upside_pct: Number(entryUpside),
        stop_loss_mode: stopMode,
        fixed_stop_pct: Number(fixedStopPct),
        max_positions: 5,
      }),
    })
      .then(async (r) => {
        const body = await r.json()
        if (!r.ok) throw new Error(body.detail || 'Lỗi mô phỏng')
        setResult(body)
        setZoomWindow(null)
      })
      .catch((e) => setError(e.message))
      .finally(() => setLoading(false))
  }

  useEffect(() => {
    runSimulation()
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [])

  const allCurve = useMemo(() => result?.equity_curve || [], [result])
  const activeBounds = useMemo(() => {
    if (!allCurve.length) return { startIdx: 0, endIdx: 0 }
    if (zoomWindow) return zoomWindow
    return { startIdx: 0, endIdx: allCurve.length - 1 }
  }, [allCurve.length, zoomWindow])

  const visibleCurve = useMemo(() => {
    if (!allCurve.length) return []
    const s = Math.max(0, Math.min(activeBounds.startIdx, allCurve.length - 1))
    const e = Math.max(s, Math.min(activeBounds.endIdx, allCurve.length - 1))
    return allCurve.slice(s, e + 1)
  }, [allCurve, activeBounds])

  const filteredTrades = useMemo(() => {
    const list = [...(result?.trades || [])].reverse()
    if (tradeFilter === 'TP') return list.filter((t) => (t.reason || '').includes('Chốt lời'))
    if (tradeFilter === 'SL') return list.filter((t) => (t.reason || '').includes('Cắt lỗ'))
    return list
  }, [result, tradeFilter])

  const zoomByFactor = (factor) => {
    const n = allCurve.length
    if (n < 15) return
    const { startIdx, endIdx } = activeBounds
    const len = endIdx - startIdx + 1
    const center = Math.round((startIdx + endIdx) / 2)
    const nextLen = Math.max(15, Math.min(n, Math.round(len * factor)))
    let s = Math.max(0, center - Math.floor(nextLen / 2))
    let e = s + nextLen - 1
    if (e >= n) {
      e = n - 1
      s = Math.max(0, e - nextLen + 1)
    }
    setZoomWindow({ startIdx: s, endIdx: e })
  }

  const handleMouseDown = (e) => {
    if (e && e.activeLabel) {
      setDragStart(e.activeLabel)
      setDragEnd(e.activeLabel)
    }
  }
  const handleMouseMove = (e) => {
    if (dragStart && e && e.activeLabel) setDragEnd(e.activeLabel)
  }
  const handleMouseUp = () => {
    if (dragStart && dragEnd && dragStart !== dragEnd && allCurve.length > 0) {
      const i1 = allCurve.findIndex((d) => d.date === dragStart)
      const i2 = allCurve.findIndex((d) => d.date === dragEnd)
      if (i1 >= 0 && i2 >= 0) {
        const left = Math.min(i1, i2)
        const right = Math.max(i1, i2)
        if (right - left >= 5) setZoomWindow({ startIdx: left, endIdx: right })
      }
    }
    setDragStart(null)
    setDragEnd(null)
  }

  const exportTradesCsv = () => {
    if (!result?.trades?.length) return
    const headers = [
      'Ma_CP',
      'Ngay_mua',
      'Gia_mua',
      'Muc_cat_lo_SL',
      'Gia_muc_tieu_TP',
      'Ngay_ban',
      'Gia_ban',
      'So_CP',
      'So_phien_giu',
      'Lai_Lo_VND',
      'Lai_Lo_Pct',
      'Ly_do',
    ]
    const rows = result.trades.map((t) =>
      [
        t.symbol,
        t.entry_date,
        t.entry_price,
        t.stop_loss_price ?? '',
        t.target_price ?? '',
        t.exit_date,
        t.exit_price,
        t.shares,
        t.days_held,
        t.pnl_vnd,
        t.pnl_pct,
        `"${t.reason}"`,
      ].join(',')
    )
    const blob = new Blob([[headers.join(','), ...rows].join('\n')], { type: 'text/csv;charset=utf-8;' })
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = `backtest_trades_${startDate}_${endDate}.csv`
    a.click()
    URL.revokeObjectURL(url)
  }

  return (
    <div className="space-y-6">
      {/* Control Bar */}
      <div className="bg-white rounded-2xl border border-slate-200/80 p-5 shadow-xs space-y-4">
        <div>
          <h1 className="text-lg font-bold text-slate-900">Kiểm chứng hiệu quả trên dữ liệu lịch sử (Backtest)</h1>
          <p className="text-xs text-slate-500 mt-0.5">
            Giả lập đầu tư theo đúng tín hiệu mua cổ phiếu rẻ và cắt lỗ thực tế trên sàn HOSE (đã trừ phí mua 0.15%, phí+thuế bán 0.25%, lô 100 CP và chu kỳ T+2.5).
          </p>
        </div>

        <div className="grid grid-cols-2 md:grid-cols-6 gap-3 items-end">
          <div>
            <label className="block text-xs font-medium text-slate-600 mb-1">Vốn ban đầu (Triệu)</label>
            <input
              type="number"
              min={2}
              step={5}
              value={capitalMillion}
              onChange={(e) => setCapitalMillion(Number(e.target.value))}
              className="w-full px-3 py-2 text-sm font-semibold bg-slate-50 border border-slate-200 rounded-xl"
            />
          </div>

          <div>
            <label className="block text-xs font-medium text-slate-600 mb-1">Từ ngày</label>
            <input
              type="date"
              value={startDate}
              min="2021-02-01"
              max={endDate}
              onChange={(e) => setStartDate(e.target.value)}
              className="w-full px-3 py-2 text-sm bg-slate-50 border border-slate-200 rounded-xl"
            />
          </div>

          <div>
            <label className="block text-xs font-medium text-slate-600 mb-1">Đến ngày</label>
            <input
              type="date"
              value={endDate}
              min={startDate}
              max={latestDate || '2026-12-31'}
              onChange={(e) => setEndDate(e.target.value)}
              className="w-full px-3 py-2 text-sm bg-slate-50 border border-slate-200 rounded-xl"
            />
          </div>

          <div>
            <label className="block text-xs font-medium text-slate-600 mb-1">Kiểu cắt lỗ</label>
            <select
              value={stopMode}
              onChange={(e) => setStopMode(e.target.value)}
              className="w-full px-3 py-2 text-sm bg-slate-50 border border-slate-200 rounded-xl"
            >
              <option value="atr">Tự động theo mã (ATR 14)</option>
              <option value="fixed">Cố định theo %</option>
            </select>
          </div>

          <div>
            <label className="block text-xs font-medium text-slate-600 mb-1">
              {stopMode === 'fixed' ? 'Mức cắt lỗ (%)' : 'Ngưỡng mua rẻ (%)'}
            </label>
            {stopMode === 'fixed' ? (
              <input
                type="number"
                min={3}
                max={20}
                value={fixedStopPct}
                onChange={(e) => setFixedStopPct(Number(e.target.value))}
                className="w-full px-3 py-2 text-sm font-semibold bg-slate-50 border border-slate-200 rounded-xl"
              />
            ) : (
              <input
                type="number"
                min={5}
                max={35}
                value={entryUpside}
                onChange={(e) => setEntryUpside(Number(e.target.value))}
                className="w-full px-3 py-2 text-sm font-semibold bg-slate-50 border border-slate-200 rounded-xl"
              />
            )}
          </div>

          <button
            onClick={runSimulation}
            disabled={loading}
            className="flex items-center justify-center gap-2 py-2.5 px-4 bg-emerald-600 hover:bg-emerald-700 disabled:opacity-50 text-white text-sm font-semibold rounded-xl transition cursor-pointer"
          >
            <Play className="w-4 h-4" />
            {loading ? 'Đang chạy...' : 'Chạy kiểm chứng'}
          </button>
        </div>

        {error && <div className="text-xs text-rose-600 font-medium">{error}</div>}
      </div>

      {result && (
        <>
          {/* 4 Main Investor KPI Cards */}
          <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="bg-white rounded-2xl border border-slate-200/80 p-5 shadow-xs">
              <div className="flex items-center gap-1.5 text-xs font-medium text-slate-500">
                <TrendingUp className="w-4 h-4 text-emerald-600" />
                Tổng lợi nhuận
              </div>
              <div
                className={`mt-1.5 text-2xl font-bold ${
                  result.metrics.total_return_pct >= 0 ? 'text-emerald-600' : 'text-rose-600'
                }`}
              >
                {formatPct(result.metrics.total_return_pct)}
              </div>
              <div className="mt-1 text-xs text-slate-500">
                Tài sản cuối kỳ: <strong>{formatMillionVnd(result.metrics.final_value_vnd)}</strong>
              </div>
            </div>

            <div className="bg-white rounded-2xl border border-slate-200/80 p-5 shadow-xs">
              <div className="flex items-center gap-1.5 text-xs font-medium text-slate-500">
                <Award className="w-4 h-4 text-blue-600" />
                So với Mua &amp; Giữ Ngành
              </div>
              <div
                className={`mt-1.5 text-2xl font-bold ${
                  result.metrics.alpha_vs_bank_pct >= 0 ? 'text-emerald-600' : 'text-rose-600'
                }`}
              >
                {formatPct(result.metrics.alpha_vs_bank_pct)}
              </div>
              <div className="mt-1 text-xs text-slate-500">
                Ngành Ngân hàng: {formatPct(result.metrics.benchmark_bank_return_pct)}
              </div>
            </div>

            <div className="bg-white rounded-2xl border border-slate-200/80 p-5 shadow-xs">
              <div className="flex items-center gap-1.5 text-xs font-medium text-slate-500">
                <ShieldCheck className="w-4 h-4 text-rose-600" />
                Mức sụt giảm nặng nhất
              </div>
              <div className="mt-1.5 text-2xl font-bold text-rose-600">
                {formatPct(result.metrics.max_drawdown_pct, false)}
              </div>
              <div className="mt-1 text-xs text-slate-500">
                Chốt lời: <strong>{result.metrics.take_profit_count ?? 0}</strong> · Cắt lỗ:{' '}
                <strong>{result.metrics.stop_loss_count ?? 0}</strong>
              </div>
            </div>

            <div className="bg-white rounded-2xl border border-slate-200/80 p-5 shadow-xs">
              <div className="flex items-center gap-1.5 text-xs font-medium text-slate-500">
                <Activity className="w-4 h-4 text-amber-600" />
                Tỷ lệ kèo thắng
              </div>
              <div className="mt-1.5 text-2xl font-bold text-slate-900">
                {result.metrics.win_rate_pct.toFixed(1)}%
              </div>
              <div className="mt-1 text-xs text-slate-500">
                Lãi TB: <span className="text-emerald-600 font-semibold">+{result.metrics.avg_win_pct ?? 0}%</span> · Lỗ TB:{' '}
                <span className="text-rose-600 font-semibold">{result.metrics.avg_loss_pct ?? 0}%</span>
              </div>
            </div>
          </div>

          {/* Transparency Strip: Fees & Hold Stats */}
          <div className="bg-slate-900 text-slate-100 rounded-2xl px-5 py-3 flex flex-wrap items-center justify-between gap-3 text-xs">
            <div className="flex items-center gap-2">
              <Receipt className="w-4 h-4 text-emerald-400 shrink-0" />
              <span>
                Đã trừ đủ chi phí sàn HOSE: <strong>Phí mua 0.15%</strong> · <strong>Phí + Thuế bán 0.25%</strong> · Tổng phí &amp; thuế đã trừ:{' '}
                <strong className="text-emerald-300">{formatVnd(result.metrics.total_fees_vnd || 0)}</strong>
              </span>
            </div>
            <div className="text-slate-300">
              Thời gian giữ TB: <strong>{result.metrics.avg_hold_days || 0} phiên</strong> · {result.metrics.total_closed_trades} lệnh đã đóng ·{' '}
              {result.metrics.open_positions_count} đang giữ
            </div>
          </div>

          {/* Synchronized Equity Curve (with Buy/Sell Markers & Zoom) + Drawdown Chart */}
          <div className="bg-white rounded-2xl border border-slate-200/80 p-5 shadow-xs space-y-4 select-none">
            <div className="flex flex-wrap items-center justify-between gap-3">
              <div>
                <h2 className="font-semibold text-slate-900">Biểu đồ Tăng trưởng Tài sản &amp; Điểm Mua/Bán (Triệu VND)</h2>
                <p className="text-xs text-slate-500">
                  Tam giác xanh (▲) = Ngày MUA mới · Tam giác đỏ (▼) = Ngày BÁN (Chốt lời / Cắt lỗ) · <strong>Kéo chuột trực tiếp</strong> để phóng to.
                </p>
              </div>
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
                {zoomWindow && (
                  <button
                    onClick={() => setZoomWindow(null)}
                    className="inline-flex items-center gap-1 px-2 py-1 rounded-lg text-xs font-semibold text-rose-600 hover:bg-white transition cursor-pointer"
                  >
                    <RotateCcw className="w-3.5 h-3.5" />
                    Đặt lại
                  </button>
                )}
              </div>
            </div>

            <div className="h-80 w-full cursor-crosshair">
              <ResponsiveContainer width="100%" height="100%">
                <ComposedChart
                  data={visibleCurve}
                  syncId="bt-sync"
                  margin={{ top: 10, right: 16, left: 0, bottom: 0 }}
                  onMouseDown={handleMouseDown}
                  onMouseMove={handleMouseMove}
                  onMouseUp={handleMouseUp}
                  onMouseLeave={handleMouseUp}
                >
                  <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
                  <XAxis
                    dataKey="date"
                    tick={{ fontSize: 11, fill: '#64748b' }}
                    tickFormatter={(d) => d.slice(2, 7)}
                    minTickGap={35}
                  />
                  <YAxis
                    domain={['auto', 'auto']}
                    tick={{ fontSize: 11, fill: '#64748b' }}
                    tickFormatter={(v) => `${(v / 1_000_000).toFixed(0)}tr`}
                    width={54}
                  />
                  <Tooltip
                    content={({ active, payload, label }) => {
                      if (!active || !payload?.length) return null
                      const pt = payload[0]?.payload
                      return (
                        <div className="bg-white border border-slate-200 rounded-xl p-3 shadow-md text-xs space-y-1">
                          <div className="font-bold text-slate-900">Ngày {formatDateVn(label)}</div>
                          <div className="text-emerald-700 font-semibold">
                            HappiiValue: {formatVnd(pt.strategy_vnd)}
                          </div>
                          <div className="text-slate-600">
                            Mua &amp; Giữ Ngành: {formatVnd(pt.benchmark_bank_vnd)}
                          </div>
                          {pt.vnindex_vnd != null && (
                            <div className="text-amber-600">VN-Index: {formatVnd(pt.vnindex_vnd)}</div>
                          )}
                          {pt.events && (
                            <div className="pt-1 mt-1 border-t border-slate-100 font-bold text-indigo-700">
                              Lệnh trong phiên: {pt.events}
                            </div>
                          )}
                        </div>
                      )
                    }}
                  />
                  <Legend
                    formatter={(val) =>
                      val === 'strategy_vnd'
                        ? 'Chiến lược HappiiValue'
                        : val === 'benchmark_bank_vnd'
                        ? 'Mua & Giữ Ngành Ngân hàng'
                        : val === 'vnindex_vnd'
                        ? 'VN-Index'
                        : val === 'buy_marker'
                        ? 'Điểm MUA (▲)'
                        : 'Điểm BÁN (▼)'
                    }
                  />
                  <Line type="monotone" dataKey="strategy_vnd" stroke="#059669" strokeWidth={2.4} dot={false} isAnimationActive={false} />
                  <Line type="monotone" dataKey="benchmark_bank_vnd" stroke="#64748b" strokeWidth={1.8} strokeDasharray="4 4" dot={false} isAnimationActive={false} />
                  <Line type="monotone" dataKey="vnindex_vnd" stroke="#f59e0b" strokeWidth={1.5} dot={false} isAnimationActive={false} />
                  {dragStart && dragEnd && (
                    <ReferenceArea x1={dragStart} x2={dragEnd} fill="#0ea5e9" fillOpacity={0.18} />
                  )}
                  <Scatter dataKey="buy_marker" shape={<BuyDot />} isAnimationActive={false} />
                  <Scatter dataKey="sell_marker" shape={<SellDot />} isAnimationActive={false} />
                </ComposedChart>
              </ResponsiveContainer>
            </div>

            {/* Drawdown Sub-chart */}
            <div>
              <div className="text-xs font-semibold text-slate-600 mb-1">
                Biểu đồ Sụt giảm từ đỉnh tài sản (Drawdown %) — Theo dõi hiệu quả bảo vệ vốn của Cắt lỗ
              </div>
              <div className="h-28 w-full">
                <ResponsiveContainer width="100%" height="100%">
                  <AreaChart data={visibleCurve} syncId="bt-sync" margin={{ top: 4, right: 16, left: 0, bottom: 0 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#f1f5f9" />
                    <XAxis dataKey="date" tick={{ fontSize: 10, fill: '#94a3b8' }} tickFormatter={(d) => d.slice(2, 7)} minTickGap={35} />
                    <YAxis tick={{ fontSize: 10, fill: '#94a3b8' }} tickFormatter={(v) => `${v.toFixed(0)}%`} width={54} />
                    <Tooltip
                      formatter={(v) => [`${Number(v).toFixed(2)}%`, 'Mức sụt giảm từ đỉnh']}
                      labelFormatter={(l) => `Ngày ${formatDateVn(l)}`}
                      contentStyle={{ borderRadius: 10, fontSize: 11 }}
                    />
                    <Area type="monotone" dataKey="drawdown_pct" stroke="#e11d48" fill="#ffe4e6" strokeWidth={1.4} isAnimationActive={false} />
                  </AreaChart>
                </ResponsiveContainer>
              </div>
            </div>

            {/* Timeline Brush */}
            {allCurve.length > 20 && (
              <div className="h-10 w-full">
                <ResponsiveContainer width="100%" height="100%">
                  <ComposedChart data={allCurve} margin={{ top: 0, right: 16, left: 54, bottom: 0 }}>
                    <Brush
                      dataKey="date"
                      height={28}
                      stroke="#059669"
                      fill="#f8fafc"
                      startIndex={activeBounds.startIdx}
                      endIndex={activeBounds.endIdx}
                      onChange={(r) => {
                        if (r && typeof r.startIndex === 'number' && typeof r.endIndex === 'number' && r.endIndex - r.startIndex >= 5) {
                          setZoomWindow({ startIdx: r.startIndex, endIdx: r.endIndex })
                        }
                      }}
                    />
                  </ComposedChart>
                </ResponsiveContainer>
              </div>
            )}
          </div>

          {/* Open Positions with SL & TP */}
          {result.open_positions?.length > 0 && (
            <div className="bg-white rounded-2xl border border-slate-200/80 p-5 shadow-xs">
              <h3 className="font-semibold text-slate-900 mb-3 text-sm">
                Danh mục đang nắm giữ cuối kỳ ({result.open_positions.length} mã)
              </h3>
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-5 gap-3">
                {result.open_positions.map((pos) => (
                  <div key={pos.symbol} className="bg-slate-50 rounded-xl p-3.5 border border-slate-200/70 space-y-1">
                    <div className="flex items-center justify-between">
                      <span className="font-bold text-slate-900">{pos.symbol}</span>
                      <span className={`text-xs font-bold ${pos.unrealized_pct >= 0 ? 'text-emerald-600' : 'text-rose-600'}`}>
                        {formatPct(pos.unrealized_pct)}
                      </span>
                    </div>
                    <div className="text-xs text-slate-700 font-medium">
                      Mua {formatVnd(pos.entry_price)} → {formatVnd(pos.current_price)}
                    </div>
                    <div className="text-[11px] text-slate-500">
                      KL: <strong>{Number(pos.shares).toLocaleString('vi-VN')} CP</strong> · Vào {formatDateVn(pos.entry_date)}
                    </div>
                    <div className="flex items-center justify-between text-[11px] pt-1 border-t border-slate-200/70">
                      <span className="text-rose-600 font-medium">SL: {formatVnd(pos.stop_loss_price)}</span>
                      <span className="text-emerald-700 font-medium">TP: {formatVnd(pos.target_price)}</span>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Full Closed Trade Log Table (Mua ở đâu, Bán ở đâu, Cắt lỗ ở đâu) */}
          <div className="bg-white rounded-2xl border border-slate-200/80 shadow-xs overflow-hidden">
            <div className="p-5 border-b border-slate-100 flex flex-wrap items-center justify-between gap-3">
              <div>
                <h3 className="font-semibold text-slate-900 text-base">
                  Nhật ký chi tiết các lệnh đã thực hiện ({filteredTrades.length} lệnh)
                </h3>
                <p className="text-xs text-slate-500 mt-0.5">
                  Hiển thị rõ từng giao dịch mua ở giá nào, đặt mức cắt lỗ (SL) ở đâu, bán ra khi nào và lãi/lỗ thực nhận sau phí &amp; thuế HOSE.
                </p>
              </div>
              <div className="flex flex-wrap items-center gap-2">
                <div className="flex bg-slate-100 p-1 rounded-xl text-xs font-semibold">
                  {[
                    ['ALL', 'Tất cả'],
                    ['TP', 'Chốt lời'],
                    ['SL', 'Cắt lỗ'],
                  ].map(([k, lbl]) => (
                    <button
                      key={k}
                      onClick={() => setTradeFilter(k)}
                      className={`px-2.5 py-1 rounded-lg transition cursor-pointer ${
                        tradeFilter === k ? 'bg-white text-slate-900 shadow-xs' : 'text-slate-500 hover:text-slate-800'
                      }`}
                    >
                      {lbl}
                    </button>
                  ))}
                </div>
                {result.trades?.length > 0 && (
                  <button
                    onClick={exportTradesCsv}
                    className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs font-semibold transition cursor-pointer"
                  >
                    <FileSpreadsheet className="w-3.5 h-3.5" />
                    Xuất CSV
                  </button>
                )}
              </div>
            </div>

            {filteredTrades.length === 0 ? (
              <div className="p-8 text-center text-xs text-slate-500">
                Chưa có lệnh đóng nào phù hợp với bộ lọc trong khoảng thời gian này.
              </div>
            ) : (
              <div className="overflow-x-auto">
                <table className="w-full text-xs sm:text-sm">
                  <thead className="bg-slate-50 text-slate-500 text-[11px] uppercase">
                    <tr>
                      <th className="py-3 px-4 text-left">Mã CP</th>
                      <th className="py-3 px-3 text-left">Ngày mua</th>
                      <th className="py-3 px-3 text-right">Giá mua</th>
                      <th className="py-3 px-3 text-right">Cắt lỗ (SL)</th>
                      <th className="py-3 px-3 text-left">Ngày bán</th>
                      <th className="py-3 px-3 text-right">Giá bán</th>
                      <th className="py-3 px-3 text-right">Khối lượng</th>
                      <th className="py-3 px-3 text-right">Lãi / Lỗ thực</th>
                      <th className="py-3 px-4 text-left">Lý do đóng lệnh</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-100">
                    {filteredTrades.map((t, i) => {
                      const isWin = t.pnl_vnd >= 0
                      const isSL = (t.reason || '').includes('Cắt lỗ')
                      return (
                        <tr key={`${t.symbol}-${t.entry_date}-${i}`} className="hover:bg-slate-50/70">
                          <td className="py-2.5 px-4 font-bold text-slate-900">{t.symbol}</td>
                          <td className="py-2.5 px-3 text-slate-600 whitespace-nowrap">{formatDateVn(t.entry_date)}</td>
                          <td className="py-2.5 px-3 text-right font-medium text-slate-800">{formatVnd(t.entry_price)}</td>
                          <td className="py-2.5 px-3 text-right text-rose-600 font-medium">
                            {t.stop_loss_price ? formatVnd(t.stop_loss_price) : '—'}
                          </td>
                          <td className="py-2.5 px-3 text-slate-600 whitespace-nowrap">{formatDateVn(t.exit_date)}</td>
                          <td className="py-2.5 px-3 text-right font-semibold text-slate-900">{formatVnd(t.exit_price)}</td>
                          <td className="py-2.5 px-3 text-right text-slate-700">
                            {Number(t.shares).toLocaleString('vi-VN')} CP
                            <div className="text-[10px] text-slate-400">{t.days_held} phiên</div>
                          </td>
                          <td className="py-2.5 px-3 text-right">
                            <div className={`font-bold ${isWin ? 'text-emerald-600' : 'text-rose-600'}`}>
                              {formatPct(t.pnl_pct)}
                            </div>
                            <div className="text-[11px] text-slate-500">{formatVnd(t.pnl_vnd)}</div>
                          </td>
                          <td className="py-2.5 px-4">
                            <span
                              className={`inline-flex px-2 py-0.5 rounded-full text-[11px] font-semibold ${
                                isSL ? 'bg-rose-50 text-rose-700' : 'bg-emerald-50 text-emerald-700'
                              }`}
                            >
                              {isSL ? 'Cắt lỗ (Stop-Loss)' : 'Chốt lời (Đạt Fair Value)'}
                            </span>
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
