import React, { useEffect, useState } from 'react'
import {
  TrendingUp,
  TrendingDown,
  AlertTriangle,
  Sparkles,
  ArrowUpRight,
  Clock,
  RefreshCw,
  Info,
} from 'lucide-react'
import {
  ResponsiveContainer,
  ScatterChart,
  Scatter,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ReferenceLine,
  Cell,
  LabelList,
} from 'recharts'
import { formatVnd, formatPct, formatDateVn, riskBadgeClass, signalBadgeClass } from '../utils/format'

export default function DashboardView({ onSelectStock, onOpenTrust, onGoDiscovery, refreshKey }) {
  const [data, setData] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  const load = () => {
    setLoading(true)
    setError(null)
    fetch('/api/dashboard')
      .then((r) => {
        if (!r.ok) throw new Error('Không thể tải dữ liệu tổng quan thị trường.')
        return r.json()
      })
      .then((d) => setData(d))
      .catch((e) => setError(e.message))
      .finally(() => setLoading(false))
  }

  useEffect(() => {
    load()
  }, [refreshKey])

  if (loading) {
    return (
      <div className="space-y-4 animate-pulse">
        <div className="h-14 bg-slate-200/70 rounded-2xl" />
        <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
          {[1, 2, 3, 4].map((i) => <div key={i} className="h-28 bg-slate-200/70 rounded-2xl" />)}
        </div>
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          <div className="h-72 bg-slate-200/70 rounded-2xl" />
          <div className="h-72 bg-slate-200/70 rounded-2xl" />
        </div>
      </div>
    )
  }

  if (error) {
    return (
      <div className="bg-white rounded-2xl border border-rose-200 p-8 text-center space-y-3">
        <p className="text-sm font-medium text-rose-700">{error}</p>
        <button
          onClick={load}
          className="inline-flex items-center gap-1.5 px-4 py-2 bg-slate-900 text-white text-xs font-semibold rounded-xl cursor-pointer"
        >
          <RefreshCw className="w-3.5 h-3.5" /> Thử lại
        </button>
      </div>
    )
  }

  const ov = data.overview

  return (
    <div className="space-y-6">
      {/* Data Freshness Indicator Bar */}
      <div className="bg-white rounded-2xl border border-slate-200/80 px-4 py-3 flex flex-wrap items-center justify-between gap-3 text-xs">
        <div className="flex flex-wrap items-center gap-2 text-slate-600">
          <Clock className="w-4 h-4 text-emerald-600 shrink-0" />
          <span>
            Dữ liệu cập nhật đến <strong className="text-slate-900">{formatDateVn(data.latest_date)}</strong>
          </span>
          <span className="text-slate-300">·</span>
          <span>Phạm vi: <strong>{ov.total_banks} ngân hàng sàn HOSE</strong> (DNSE &amp; Vietcap IQ)</span>
        </div>
        <button
          onClick={onOpenTrust}
          className="text-emerald-700 hover:text-emerald-900 font-semibold underline cursor-pointer"
        >
          Xem nguồn dữ liệu &amp; Cập nhật Live
        </button>
      </div>

      {/* 4 Market Overview KPIs */}
      <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
        <div className="bg-white rounded-2xl border border-emerald-200/80 p-5 shadow-xs">
          <div className="text-xs font-medium text-emerald-700">Định giá hấp dẫn</div>
          <div className="mt-1.5 flex items-baseline gap-1.5">
            <span className="text-3xl font-bold text-slate-900">{ov.undervalued_count}</span>
            <span className="text-xs text-slate-500">/ {ov.total_banks} mã</span>
          </div>
          <p className="text-[11px] text-slate-500 mt-1">Biên an toàn từ +15% trở lên</p>
        </div>

        <div className="bg-white rounded-2xl border border-slate-200/80 p-5 shadow-xs">
          <div className="text-xs font-medium text-slate-500">Upside trung bình ngành</div>
          <div className={`mt-1.5 text-3xl font-bold ${ov.avg_upside_pct >= 0 ? 'text-emerald-600' : 'text-rose-600'}`}>
            {formatPct(ov.avg_upside_pct)}
          </div>
          <p className="text-[11px] text-slate-500 mt-1">So với giá trị ước tính hợp lý</p>
        </div>

        <div className="bg-white rounded-2xl border border-slate-200/80 p-5 shadow-xs">
          <div className="text-xs font-medium text-slate-500">Diễn biến giá ngành</div>
          <div className={`mt-1.5 text-3xl font-bold ${ov.avg_price_change_1d_pct >= 0 ? 'text-emerald-600' : 'text-rose-600'}`}>
            {formatPct(ov.avg_price_change_1d_pct)}
          </div>
          <p className="text-[11px] text-slate-500 mt-1">5 phiên gần nhất: <strong>{formatPct(ov.avg_price_change_5d_pct)}</strong></p>
        </div>

        <div className="bg-white rounded-2xl border border-rose-200/70 p-5 shadow-xs">
          <div className="text-xs font-medium text-rose-700">Rủi ro biến động cao</div>
          <div className="mt-1.5 flex items-baseline gap-1.5">
            <span className="text-3xl font-bold text-rose-600">{ov.high_risk_count}</span>
            <span className="text-xs text-slate-500">mã ngân hàng</span>
          </div>
          <p className="text-[11px] text-slate-500 mt-1">Cần kiểm soát tỷ trọng &amp; cắt lỗ</p>
        </div>
      </div>

      {/* Key Highlights Banner */}
      <div className="bg-slate-900 text-white rounded-2xl p-4 sm:p-5 flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div className="space-y-1.5">
          <div className="flex items-center gap-1.5 text-xs font-semibold text-emerald-400 uppercase tracking-wide">
            <Info className="w-3.5 h-3.5" /> Điểm nhấn phiên {formatDateVn(data.latest_date)}
          </div>
          <ul className="space-y-1 text-xs sm:text-sm text-slate-200">
            {data.highlights.map((h, i) => <li key={i}>• {h}</li>)}
          </ul>
        </div>
        <button
          onClick={onGoDiscovery}
          className="px-4 py-2.5 bg-emerald-500 hover:bg-emerald-600 text-white text-xs font-semibold rounded-xl transition shrink-0 cursor-pointer"
        >
          Mở bộ lọc toàn ngành →
        </button>
      </div>

      {/* Attractive Stocks vs High-Risk Stocks */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Top Attractive */}
        <div className="bg-white rounded-2xl border border-slate-200/80 shadow-xs overflow-hidden">
          <div className="p-4 border-b border-slate-100 flex items-center justify-between">
            <div className="flex items-center gap-2">
              <Sparkles className="w-4 h-4 text-emerald-600" />
              <h2 className="font-semibold text-slate-900 text-sm">Cổ phiếu Định giá Hấp dẫn nhất</h2>
            </div>
            <span className="text-[11px] text-slate-400">Rẻ + Nền tảng khỏe</span>
          </div>
          <div className="divide-y divide-slate-100">
            {data.attractive_stocks.map((s) => (
              <div
                key={s.symbol}
                onClick={() => onSelectStock(s.symbol)}
                className="p-3.5 px-4 flex items-center justify-between hover:bg-slate-50 transition cursor-pointer"
              >
                <div>
                  <div className="flex items-center gap-2">
                    <span className="font-bold text-slate-900">{s.symbol}</span>
                    <span className="text-xs text-slate-500">{s.short_name}</span>
                    <span className="text-[11px] px-1.5 py-0.5 rounded bg-emerald-50 text-emerald-700 font-semibold">
                      {s.health_score}đ
                    </span>
                  </div>
                  <div className="text-xs text-slate-400 mt-0.5">
                    Thị giá {formatVnd(s.close)} → Ước tính {formatVnd(s.fair_value)}
                  </div>
                </div>
                <div className="text-right">
                  <div className="font-bold text-emerald-600 text-sm">{formatPct(s.upside_pct)}</div>
                  <div className="text-[11px] text-slate-400">Cắt lỗ {formatVnd(s.stop_loss_price)}</div>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* High Risk / Overvalued */}
        <div className="bg-white rounded-2xl border border-slate-200/80 shadow-xs overflow-hidden">
          <div className="p-4 border-b border-slate-100 flex items-center justify-between">
            <div className="flex items-center gap-2">
              <AlertTriangle className="w-4 h-4 text-rose-600" />
              <h2 className="font-semibold text-slate-900 text-sm">Cổ phiếu Rủi ro cao / Định giá cao</h2>
            </div>
            <span className="text-[11px] text-slate-400">Cần thận trọng</span>
          </div>
          <div className="divide-y divide-slate-100">
            {data.high_risk_stocks.map((s) => (
              <div
                key={s.symbol}
                onClick={() => onSelectStock(s.symbol)}
                className="p-3.5 px-4 flex items-center justify-between hover:bg-slate-50 transition cursor-pointer"
              >
                <div>
                  <div className="flex items-center gap-2">
                    <span className="font-bold text-slate-900">{s.symbol}</span>
                    <span className="text-xs text-slate-500">{s.short_name}</span>
                    <span className={`text-[10px] px-2 py-0.5 rounded-full font-semibold ${riskBadgeClass(s.risk_code)}`}>
                      {s.risk_label}
                    </span>
                  </div>
                  <div className="text-xs text-slate-400 mt-0.5">
                    Thị giá {formatVnd(s.close)} · Biến động năm {s.volatility_pct}%
                  </div>
                </div>
                <div className="text-right">
                  <span className={`text-xs font-bold px-2 py-0.5 rounded-full ${signalBadgeClass(s.signal_code)}`}>
                    {formatPct(s.upside_pct)}
                  </span>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Price & Valuation Movers (5 sessions) */}
      <div className="bg-white rounded-2xl border border-slate-200/80 p-5 shadow-xs space-y-3">
        <div className="flex items-center justify-between">
          <h2 className="font-semibold text-slate-900 text-sm">Thay đổi Giá &amp; Định giá nổi bật (5 phiên)</h2>
          <span className="text-[11px] text-slate-400">Click bất kỳ mã nào để xem nhanh</span>
        </div>
        <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-2.5">
          {data.price_movers.map((m) => (
            <button
              key={m.symbol}
              onClick={() => onSelectStock(m.symbol)}
              className="p-3 rounded-xl bg-slate-50 hover:bg-slate-100 border border-slate-100 text-left transition cursor-pointer"
            >
              <div className="flex items-center justify-between">
                <span className="font-bold text-slate-900 text-sm">{m.symbol}</span>
                {m.price_change_5d_pct >= 0 ? (
                  <TrendingUp className="w-3.5 h-3.5 text-emerald-600" />
                ) : (
                  <TrendingDown className="w-3.5 h-3.5 text-rose-600" />
                )}
              </div>
              <div className={`text-xs font-bold mt-1 ${m.price_change_5d_pct >= 0 ? 'text-emerald-600' : 'text-rose-600'}`}>
                Giá: {formatPct(m.price_change_5d_pct)}
              </div>
              <div className="text-[11px] text-slate-500 mt-0.5">
                Upside: {formatPct(m.upside_change_5d_pct)}
              </div>
            </button>
          ))}
        </div>
      </div>

      {/* Full-Width Opportunity Quadrant Map (Spacious, Non-Overlapping Labels) */}
      {(() => {
        const items = data.all_items || []
        // Compute simple deterministic label offsets so nearby stocks never overlap
        const sorted = [...items].sort((a, b) => a.volatility_pct - b.volatility_pct || b.upside_pct - a.upside_pct)
        const placed = []
        const offsetMap = {}
        const candidates = [
          { dx: 0, dy: -11, anchor: 'middle' },
          { dx: 0, dy: 16, anchor: 'middle' },
          { dx: 11, dy: 4, anchor: 'start' },
          { dx: -11, dy: 4, anchor: 'end' },
          { dx: 10, dy: -9, anchor: 'start' },
          { dx: -10, dy: -9, anchor: 'end' },
          { dx: 10, dy: 14, anchor: 'start' },
          { dx: -10, dy: 14, anchor: 'end' },
        ]
        for (const item of sorted) {
          let chosen = candidates[0]
          for (const cand of candidates) {
            const lx = item.volatility_pct + cand.dx * 0.12
            const ly = item.upside_pct - cand.dy * 0.9
            const clash = placed.some(
              (p) => Math.abs(p.lx - lx) < 1.35 && Math.abs(p.ly - ly) < 11.5
            )
            if (!clash) {
              chosen = cand
              placed.push({ lx, ly })
              break
            }
          }
          offsetMap[item.symbol] = chosen
        }

        return (
          <div className="bg-white rounded-2xl border border-slate-200/80 p-5 shadow-xs space-y-3">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <div>
                <h2 className="font-semibold text-slate-900 text-sm">Bản đồ Cơ hội Ngành Ngân hàng (Rẻ vs. An toàn)</h2>
                <p className="text-xs text-slate-500">
                  Trục ngang: <strong>Độ biến động năm (càng sang trái càng êm)</strong> · Trục dọc: <strong>Tiềm năng tăng giá Upside (càng lên cao càng rẻ)</strong>.
                </p>
              </div>
              <div className="flex flex-wrap items-center gap-3 text-[11px] text-slate-500">
                <span className="flex items-center gap-1"><span className="w-2.5 h-2.5 rounded-full bg-emerald-500" /> Định giá rẻ (≥+15%)</span>
                <span className="flex items-center gap-1"><span className="w-2.5 h-2.5 rounded-full bg-amber-500" /> Hợp lý</span>
                <span className="flex items-center gap-1"><span className="w-2.5 h-2.5 rounded-full bg-rose-500" /> Định giá cao</span>
              </div>
            </div>

            <div className="h-80 w-full">
              <ResponsiveContainer width="100%" height="100%">
                <ScatterChart margin={{ top: 22, right: 28, bottom: 18, left: 6 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
                  <XAxis
                    type="number"
                    dataKey="volatility_pct"
                    unit="%"
                    tick={{ fontSize: 11, fill: '#64748b' }}
                    domain={['dataMin - 2', 'dataMax + 2']}
                    label={{ value: 'Độ biến động năm — Rủi ro (%)', position: 'insideBottom', offset: -10, fontSize: 11, fill: '#64748b' }}
                  />
                  <YAxis
                    type="number"
                    dataKey="upside_pct"
                    unit="%"
                    tick={{ fontSize: 11, fill: '#64748b' }}
                    width={48}
                  />
                  <ReferenceLine y={15} stroke="#10b981" strokeDasharray="4 4" label={{ value: 'Vùng định giá rẻ (+15%)', position: 'insideTopLeft', fill: '#059669', fontSize: 10, fontWeight: 600 }} />
                  <ReferenceLine y={0} stroke="#94a3b8" />
                  <ReferenceLine x={32} stroke="#cbd5e1" strokeDasharray="4 4" label={{ value: 'Rủi ro cao (>32%)', position: 'insideTopRight', fill: '#64748b', fontSize: 10 }} />
                  <Tooltip
                    cursor={{ strokeDasharray: '3 3' }}
                    content={({ active, payload }) => {
                      if (!active || !payload?.length) return null
                      const p = payload[0].payload
                      return (
                        <div className="bg-white border border-slate-200 rounded-xl p-3 shadow-lg text-xs space-y-1">
                          <div className="font-bold text-slate-900">{p.symbol} · {p.short_name}</div>
                          <div>Thị giá: <strong>{formatVnd(p.close)}</strong> → Ước tính: <strong className="text-emerald-700">{formatVnd(p.fair_value)}</strong></div>
                          <div>Tiềm năng: <strong className={p.upside_pct >= 0 ? 'text-emerald-600' : 'text-rose-600'}>{formatPct(p.upside_pct)}</strong> · Biến động: <strong>{p.volatility_pct}%</strong></div>
                          <div>Sức khỏe: <strong>{p.health_score}/100</strong> · {p.risk_label}</div>
                        </div>
                      )
                    }}
                  />
                  <Scatter
                    data={items}
                    onClick={(n) => n?.symbol && onSelectStock(n.symbol)}
                    style={{ cursor: 'pointer' }}
                    shape={(props) => {
                      const { cx, cy, payload } = props
                      if (cx == null || cy == null) return null
                      const fill = payload.signal_code === 'BUY' ? '#10b981' : payload.signal_code === 'CAUTION' ? '#f43f5e' : '#f59e0b'
                      const off = offsetMap[payload.symbol] || { dx: 0, dy: -11, anchor: 'middle' }
                      return (
                        <g style={{ cursor: 'pointer' }}>
                          <circle cx={cx} cy={cy} r={6} fill={fill} fillOpacity={0.9} stroke="#ffffff" strokeWidth={1.8} />
                          <text
                            x={cx + off.dx}
                            y={cy + off.dy}
                            textAnchor={off.anchor}
                            fontSize={10.5}
                            fontWeight={700}
                            fill="#0f172a"
                            style={{ paintOrder: 'stroke', stroke: '#ffffff', strokeWidth: 3.5, strokeLinejoin: 'round' }}
                          >
                            {payload.symbol}
                          </text>
                        </g>
                      )
                    }}
                  />
                </ScatterChart>
              </ResponsiveContainer>
            </div>
          </div>
        )
      })()}
    </div>
  )
}
