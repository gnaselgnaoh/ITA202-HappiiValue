import React, { useEffect, useState } from 'react'
import {
  X,
  Maximize2,
  Star,
  CheckCircle2,
  ShieldAlert,
  Target,
  PlusCircle,
  TrendingUp,
  TrendingDown,
  Minus,
} from 'lucide-react'
import {
  ResponsiveContainer,
  ComposedChart,
  Line,
  ReferenceLine,
  ReferenceArea,
  YAxis,
  XAxis,
  Tooltip,
} from 'recharts'
import {
  formatVnd,
  formatPct,
  formatDateVn,
  signalBadgeClass,
  trendBadgeClass,
  riskBadgeClass,
} from '../utils/format'

export default function QuickStockDrawer({
  symbol,
  isWatched,
  onToggleWatchlist,
  onAddToPortfolio,
  onExpandFull,
  onClose,
}) {
  const [detail, setDetail] = useState(null)
  const [loading, setLoading] = useState(false)
  const [capitalMillion, setCapitalMillion] = useState(50)
  const [stopMode, setStopMode] = useState('atr')
  const [plan, setPlan] = useState(null)
  const [saved, setSaved] = useState(false)

  useEffect(() => {
    if (!symbol) return
    setLoading(true)
    setSaved(false)
    fetch(`/api/stocks/${symbol}?range_period=6M`)
      .then((r) => r.json())
      .then((d) => {
        setDetail(d)
        setPlan(d.default_plan)
      })
      .finally(() => setLoading(false))
  }, [symbol])

  useEffect(() => {
    if (!symbol || !detail) return
    const controller = new AbortController()
    fetch('/api/risk-plan', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      signal: controller.signal,
      body: JSON.stringify({
        symbol,
        entry_price: detail.close,
        capital_vnd: capitalMillion * 1_000_000,
        mode: stopMode,
        fixed_pct: 7.0,
      }),
    })
      .then((r) => r.json())
      .then((p) => setPlan(p))
      .catch(() => {})
    return () => controller.abort()
  }, [symbol, detail, capitalMillion, stopMode])

  useEffect(() => {
    const onKey = (e) => {
      if (e.key === 'Escape' && symbol) onClose()
    }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [symbol, onClose])

  if (!symbol) return null

  const handleSave = () => {
    if (!plan || !detail || plan.shares < 100) return
    onAddToPortfolio({
      symbol: detail.symbol,
      quantity: plan.shares,
      cost_basis: plan.entry_price,
      custom_stop_loss: plan.stop_loss_price,
    })
    setSaved(true)
    setTimeout(() => setSaved(false), 2000)
  }

  return (
    <div className="fixed inset-0 z-40 flex justify-end">
      {/* Subtle click-away backdrop */}
      <div onClick={onClose} className="fixed inset-0 bg-slate-900/30 backdrop-blur-[1px]" />

      {/* Slide-over panel */}
      <aside className="relative z-10 w-full max-w-lg bg-white h-full shadow-2xl border-l border-slate-200 flex flex-col">
        {/* Sticky Drawer Header */}
        <div className="p-4 border-b border-slate-100 flex items-center justify-between gap-2 bg-white">
          <div className="flex items-center gap-2 min-w-0">
            <span className="text-lg font-bold text-slate-900">{symbol}</span>
            {detail && (
              <span className={`px-2.5 py-0.5 rounded-full text-xs font-semibold ${signalBadgeClass(detail.signal_code)}`}>
                {detail.signal_short}
              </span>
            )}
          </div>

          <div className="flex items-center gap-1.5">
            <button
              onClick={() => onToggleWatchlist(symbol)}
              title="Lưu Watchlist"
              className="p-2 rounded-lg border border-slate-200 hover:bg-slate-50 cursor-pointer"
            >
              <Star className={`w-4 h-4 ${isWatched ? 'fill-amber-400 text-amber-400' : 'text-slate-400'}`} />
            </button>
            <button
              onClick={() => onExpandFull(symbol)}
              className="flex items-center gap-1.5 px-3 py-1.5 bg-slate-900 hover:bg-slate-800 text-white text-xs font-semibold rounded-lg transition cursor-pointer"
            >
              <Maximize2 className="w-3.5 h-3.5" />
              Mở toàn trang
            </button>
            <button onClick={onClose} className="p-2 rounded-lg hover:bg-slate-100 text-slate-500 cursor-pointer">
              <X className="w-4 h-4" />
            </button>
          </div>
        </div>

        {/* Drawer Body */}
        <div className="flex-1 overflow-y-auto p-4 sm:p-5 space-y-4">
          {loading || !detail ? (
            <div className="space-y-3 animate-pulse">
              <div className="h-16 bg-slate-100 rounded-xl" />
              <div className="h-44 bg-slate-100 rounded-xl" />
              <div className="h-36 bg-slate-100 rounded-xl" />
            </div>
          ) : (
            <>
              {/* Subtitle + Trend/Risk/Health pills */}
              <div className="space-y-2">
                <div className="text-xs text-slate-500">
                  {detail.full_name} · Định giá ngày <strong>{formatDateVn(detail.valuation_date)}</strong>
                </div>
                <div className="flex flex-wrap gap-1.5">
                  <span className={`inline-flex items-center gap-1 px-2 py-0.5 rounded-md text-xs font-semibold ${trendBadgeClass(detail.trend_code)}`}>
                    {detail.trend_code === 'UP' && <TrendingUp className="w-3 h-3" />}
                    {detail.trend_code === 'DOWN' && <TrendingDown className="w-3 h-3" />}
                    {detail.trend_code === 'SIDEWAYS' && <Minus className="w-3 h-3" />}
                    {detail.trend_label}
                  </span>
                  <span className={`px-2 py-0.5 rounded-full text-xs font-semibold ${riskBadgeClass(detail.risk_code)}`}>
                    {detail.risk_label}
                  </span>
                  {detail.health && (
                    <span className="px-2 py-0.5 rounded-full text-xs font-semibold bg-slate-100 text-slate-700">
                      Sức khỏe {detail.health.total}/100 ({detail.health.grade})
                    </span>
                  )}
                </div>
              </div>

              {/* 3 Valuation KPIs */}
              <div className="grid grid-cols-3 gap-2.5 text-center">
                <div className="bg-slate-50 rounded-xl p-3 border border-slate-100">
                  <div className="text-[11px] text-slate-400">Thị giá</div>
                  <div className="font-bold text-slate-900 text-sm mt-0.5">{formatVnd(detail.close)}</div>
                </div>
                <div className="bg-emerald-50/70 rounded-xl p-3 border border-emerald-200/70">
                  <div className="text-[11px] text-emerald-700">Fair Value</div>
                  <div className="font-bold text-emerald-700 text-sm mt-0.5">{formatVnd(detail.fair_value)}</div>
                </div>
                <div className="bg-slate-50 rounded-xl p-3 border border-slate-100">
                  <div className="text-[11px] text-slate-400">Tiềm năng</div>
                  <div className={`font-bold text-sm mt-0.5 ${detail.upside_pct >= 0 ? 'text-emerald-600' : 'text-rose-600'}`}>
                    {formatPct(detail.upside_pct)}
                  </div>
                </div>
              </div>

              {/* Entry Zone + Uncertainty */}
              <div className="bg-slate-50 rounded-xl px-3.5 py-2.5 text-xs flex flex-wrap justify-between gap-2 border border-slate-100">
                <span className="text-slate-500">
                  Vùng mua tham chiếu: <strong className="text-slate-900">{formatVnd(detail.entry_zone_low)} – {formatVnd(detail.entry_zone_high)}</strong>
                </span>
                <span className="text-slate-400">Chất lượng DL: {detail.data_quality?.completeness_pct}%</span>
              </div>

              {/* Mini 6M Chart */}
              <div className="border border-slate-200/80 rounded-xl p-3">
                <div className="text-[11px] font-semibold text-slate-500 mb-1">Biểu đồ 6 tháng · Thị giá vs. Fair Value &amp; Cắt lỗ</div>
                <div className="h-44 w-full">
                  <ResponsiveContainer width="100%" height="100%">
                    <ComposedChart data={detail.history} margin={{ top: 6, right: 6, left: 0, bottom: 0 }}>
                      <XAxis dataKey="date" hide />
                      <YAxis tick={{ fontSize: 10, fill: '#64748b' }} tickFormatter={(v) => `${(v / 1000).toFixed(0)}k`} domain={['auto', 'auto']} width={38} />
                      <Tooltip
                        formatter={(val, name) => [formatVnd(val), name === 'close' ? 'Thị giá' : 'Fair Value']}
                        labelFormatter={(l) => formatDateVn(l)}
                        contentStyle={{ borderRadius: 10, fontSize: 11 }}
                      />
                      <ReferenceArea y1={detail.entry_zone_low} y2={detail.entry_zone_high} fill="#10b981" fillOpacity={0.08} />
                      <Line type="stepAfter" dataKey="fair_value" stroke="#059669" strokeWidth={1.8} strokeDasharray="4 3" dot={false} isAnimationActive={false} />
                      <Line type="monotone" dataKey="close" stroke="#0f172a" strokeWidth={2} dot={false} isAnimationActive={false} />
                      {plan?.stop_loss_price && (
                        <ReferenceLine y={plan.stop_loss_price} stroke="#e11d48" strokeDasharray="3 3" />
                      )}
                    </ComposedChart>
                  </ResponsiveContainer>
                </div>
              </div>

              {/* Quick Trade & Stop-Loss Calculator */}
              <div className="bg-slate-50 rounded-xl p-3.5 border border-slate-200/80 space-y-3">
                <div className="flex items-center justify-between text-xs">
                  <span className="font-bold text-slate-800">Tính nhanh Cắt lỗ &amp; Vốn</span>
                  <div className="flex gap-1">
                    <button
                      onClick={() => setStopMode('atr')}
                      className={`px-2 py-0.5 rounded-md font-semibold cursor-pointer ${
                        stopMode === 'atr' ? 'bg-emerald-600 text-white' : 'bg-white border border-slate-200 text-slate-600'
                      }`}
                    >
                      Tự động
                    </button>
                    <button
                      onClick={() => setStopMode('fixed')}
                      className={`px-2 py-0.5 rounded-md font-semibold cursor-pointer ${
                        stopMode === 'fixed' ? 'bg-slate-900 text-white' : 'bg-white border border-slate-200 text-slate-600'
                      }`}
                    >
                      -7%
                    </button>
                  </div>
                </div>

                <div>
                  <div className="flex justify-between text-xs mb-1">
                    <span className="text-slate-500">Số vốn dự kiến</span>
                    <span className="font-bold text-slate-900">{capitalMillion} triệu VND</span>
                  </div>
                  <input
                    type="range"
                    min={2}
                    max={200}
                    step={2}
                    value={capitalMillion}
                    onChange={(e) => setCapitalMillion(Number(e.target.value))}
                    className="w-full accent-emerald-600"
                  />
                </div>

                {plan && (
                  <>
                    <div className="grid grid-cols-2 gap-2.5 text-xs">
                      <div className="bg-white rounded-lg p-2.5 border border-rose-200/70">
                        <div className="flex items-center gap-1 text-rose-700 font-semibold">
                          <ShieldAlert className="w-3.5 h-3.5" /> Cắt lỗ
                        </div>
                        <div className="font-bold text-rose-700 text-sm mt-0.5">{formatVnd(plan.stop_loss_price)}</div>
                        <div className="text-[11px] text-slate-400">-{plan.stop_loss_pct}% · Lỗ {formatVnd(plan.max_loss_vnd)}</div>
                      </div>
                      <div className="bg-white rounded-lg p-2.5 border border-emerald-200/70">
                        <div className="flex items-center gap-1 text-emerald-700 font-semibold">
                          <Target className="w-3.5 h-3.5" /> Mục tiêu
                        </div>
                        <div className="font-bold text-emerald-700 text-sm mt-0.5">{formatVnd(plan.target_price)}</div>
                        <div className="text-[11px] text-slate-400">R:R {plan.risk_reward_ratio}:1 · {plan.shares.toLocaleString('vi-VN')} CP</div>
                      </div>
                    </div>

                    <button
                      onClick={handleSave}
                      disabled={plan.shares < 100}
                      className="w-full flex items-center justify-center gap-1.5 py-2 bg-emerald-600 hover:bg-emerald-700 disabled:opacity-40 text-white text-xs font-semibold rounded-lg transition cursor-pointer"
                    >
                      <PlusCircle className="w-3.5 h-3.5" />
                      {saved ? `✓ Đã lưu ${detail.symbol} vào Danh mục!` : 'Lưu nhanh vào Danh mục (Portfolio)'}
                    </button>
                  </>
                )}
              </div>

              {/* Plain-language reasons */}
              <div className="space-y-1.5">
                <div className="text-xs font-bold text-slate-800">Lý do định giá</div>
                <ul className="space-y-1.5">
                  {detail.reasons.slice(0, 3).map((r, i) => (
                    <li key={i} className="flex items-start gap-2 text-xs text-slate-600">
                      <CheckCircle2 className="w-3.5 h-3.5 text-emerald-600 shrink-0 mt-0.5" />
                      <span>{r}</span>
                    </li>
                  ))}
                </ul>
              </div>
            </>
          )}
        </div>
      </aside>
    </div>
  )
}
