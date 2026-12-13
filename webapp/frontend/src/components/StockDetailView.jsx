import React, { useEffect, useState } from 'react'
import {
  ArrowLeft,
  CheckCircle2,
  ShieldAlert,
  Target,
  Scale,
  Copy,
  Check,
  HeartPulse,
  Star,
  PlusCircle,
  Database,
  TrendingUp,
  TrendingDown,
  Minus,
} from 'lucide-react'
import {
  ResponsiveContainer,
  ComposedChart,
  Line,
  Area,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid,
  ReferenceLine,
  ReferenceArea,
} from 'recharts'
import {
  formatVnd,
  formatPct,
  formatDateVn,
  signalBadgeClass,
  trendBadgeClass,
  riskBadgeClass,
} from '../utils/format'

const RANGES = ['6M', '1Y', '3Y', 'ALL']
const PRESET_PCTS = [5, 7, 10]

export default function StockDetailView({
  symbol,
  isWatched,
  onToggleWatchlist,
  onAddToPortfolio,
  onBack,
}) {
  const [range, setRange] = useState('1Y')
  const [detail, setDetail] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  const [entryPrice, setEntryPrice] = useState('')
  const [capitalMillion, setCapitalMillion] = useState(50)
  const [stopMode, setStopMode] = useState('atr')
  const [fixedPct, setFixedPct] = useState(7)
  const [plan, setPlan] = useState(null)
  const [copied, setCopied] = useState(false)
  const [savedToPort, setSavedToPort] = useState(false)

  useEffect(() => {
    setLoading(true)
    setError(null)
    fetch(`/api/stocks/${symbol}?range_period=${range}`)
      .then((r) => {
        if (!r.ok) throw new Error(`Không thể tải dữ liệu cho mã ${symbol}`)
        return r.json()
      })
      .then((d) => {
        setDetail(d)
        setEntryPrice((prev) => (prev === '' ? String(d.close) : prev))
        setPlan(d.default_plan)
      })
      .catch((e) => setError(e.message))
      .finally(() => setLoading(false))
  }, [symbol, range])

  useEffect(() => {
    if (!detail) return
    const parsedEntry = Number(entryPrice) || detail.close
    const controller = new AbortController()
    fetch('/api/risk-plan', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      signal: controller.signal,
      body: JSON.stringify({
        symbol,
        entry_price: parsedEntry,
        capital_vnd: (Number(capitalMillion) || 0) * 1_000_000,
        mode: stopMode,
        fixed_pct: Number(fixedPct),
      }),
    })
      .then((r) => r.json())
      .then((p) => setPlan(p))
      .catch(() => {})
    return () => controller.abort()
  }, [symbol, detail, entryPrice, capitalMillion, stopMode, fixedPct])

  const copyTradePlan = () => {
    if (!plan || !detail) return
    const text = [
      `KẾ HOẠCH ĐẦU TƯ ${detail.symbol} (${detail.short_name}) — HappiiValue`,
      `- Ngày định giá: ${formatDateVn(detail.valuation_date)}`,
      `- Giá dự kiến mua: ${formatVnd(plan.entry_price)}`,
      `- Giá trị ước tính: ${formatVnd(plan.target_price)} (${formatPct(plan.upside_from_entry_pct)})`,
      `- Vùng mua tham chiếu: ${formatVnd(detail.entry_zone_low)} – ${formatVnd(detail.entry_zone_high)}`,
      `- Cắt lỗ (${plan.mode_label}): ${formatVnd(plan.stop_loss_price)}`,
      `- Tỷ lệ Lời/Lỗ (R:R): ${plan.risk_reward_ratio}:1 (${plan.rr_verdict})`,
      `- Khối lượng: ${plan.shares.toLocaleString('vi-VN')} CP (${formatVnd(plan.invested_vnd)})`,
    ].join('\n')
    navigator.clipboard?.writeText(text)
    setCopied(true)
    setTimeout(() => setCopied(false), 2000)
  }

  const handleSaveHolding = () => {
    if (!plan || !detail || plan.shares < 100) return
    onAddToPortfolio({
      symbol: detail.symbol,
      quantity: plan.shares,
      cost_basis: plan.entry_price,
      custom_stop_loss: plan.stop_loss_price,
    })
    setSavedToPort(true)
    setTimeout(() => setSavedToPort(false), 2500)
  }

  if (loading && !detail) {
    return (
      <div className="space-y-4 animate-pulse">
        <div className="h-14 bg-slate-200/70 rounded-2xl" />
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
          {[1, 2, 3, 4].map((i) => <div key={i} className="h-28 bg-slate-200/70 rounded-2xl" />)}
        </div>
        <div className="h-80 bg-slate-200/70 rounded-2xl" />
      </div>
    )
  }

  if (error) {
    return (
      <div className="bg-white rounded-2xl border border-rose-200 p-8 text-center space-y-3">
        <p className="text-sm text-rose-700 font-medium">{error}</p>
        <button onClick={onBack} className="px-4 py-2 bg-slate-900 text-white text-xs font-semibold rounded-xl cursor-pointer">
          Quay lại
        </button>
      </div>
    )
  }
  if (!detail) return null

  const gaugePos = Math.min(Math.max(((detail.upside_pct + 30) / 80) * 100, 4), 96)

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4">
        <div className="flex items-start sm:items-center gap-3">
          <button
            onClick={onBack}
            className="p-2 rounded-xl bg-white border border-slate-200 hover:bg-slate-100 text-slate-600 transition cursor-pointer mt-0.5 sm:mt-0"
          >
            <ArrowLeft className="w-4 h-4" />
          </button>
          <div>
            <div className="flex flex-wrap items-center gap-2">
              <h1 className="text-2xl font-bold text-slate-900">{detail.symbol}</h1>
              <span className={`px-3 py-0.5 rounded-full text-xs font-semibold ${signalBadgeClass(detail.signal_code)}`}>
                {detail.signal_label}
              </span>
              <span className={`inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-xs font-semibold ${trendBadgeClass(detail.trend_code)}`}>
                {detail.trend_code === 'UP' && <TrendingUp className="w-3.5 h-3.5" />}
                {detail.trend_code === 'DOWN' && <TrendingDown className="w-3.5 h-3.5" />}
                {detail.trend_code === 'SIDEWAYS' && <Minus className="w-3.5 h-3.5" />}
                {detail.trend_label}
              </span>
              <span className={`px-2.5 py-0.5 rounded-full text-xs font-semibold ${riskBadgeClass(detail.risk_code)}`}>
                {detail.risk_label}
              </span>
            </div>
            <p className="text-xs sm:text-sm text-slate-500 mt-1">
              {detail.full_name} · Ngày định giá: <strong className="text-slate-700">{formatDateVn(detail.valuation_date)}</strong>
            </p>
          </div>
        </div>

        <button
          onClick={() => onToggleWatchlist(detail.symbol)}
          className={`flex items-center gap-1.5 px-3.5 py-2 rounded-xl border text-xs font-semibold transition cursor-pointer shrink-0 ${
            isWatched
              ? 'bg-amber-50 border-amber-300 text-amber-800'
              : 'bg-white border-slate-200 text-slate-700 hover:bg-slate-50'
          }`}
        >
          <Star className={`w-4 h-4 ${isWatched ? 'fill-amber-400 text-amber-400' : 'text-slate-400'}`} />
          {isWatched ? 'Đang theo dõi' : 'Thêm Watchlist'}
        </button>
      </div>

      {/* 4 Core Decision Summary Cards (Section 9.3) */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <div className="bg-white rounded-2xl border border-slate-200/80 p-4 shadow-xs">
          <div className="text-xs font-medium text-slate-500">Thị giá hiện tại</div>
          <div className="mt-1 flex items-baseline gap-2">
            <span className="text-2xl font-bold text-slate-900">{formatVnd(detail.close)}</span>
            <span className={`text-xs font-semibold ${detail.price_change_1d_pct >= 0 ? 'text-emerald-600' : 'text-rose-600'}`}>
              {formatPct(detail.price_change_1d_pct)}
            </span>
          </div>
          <div className="mt-1 text-[11px] text-slate-400">5 phiên: {formatPct(detail.price_change_5d_pct)}</div>
        </div>

        <div className="bg-white rounded-2xl border border-emerald-200/80 p-4 shadow-xs">
          <div className="text-xs font-medium text-emerald-700">Giá trị ước tính (Fair Value)</div>
          <div className="mt-1 flex items-baseline gap-2">
            <span className="text-2xl font-bold text-emerald-700">{formatVnd(detail.fair_value)}</span>
            <span className={`text-xs font-bold ${detail.upside_pct >= 0 ? 'text-emerald-600' : 'text-rose-600'}`}>
              {formatPct(detail.upside_pct)}
            </span>
          </div>
          <div className="mt-1 text-[11px] text-slate-500">
            Khoảng hợp lý: <strong>{formatVnd(detail.fair_value_low)} – {formatVnd(detail.fair_value_high)}</strong>
          </div>
        </div>

        <div className="bg-white rounded-2xl border border-slate-200/80 p-4 shadow-xs">
          <div className="text-xs font-medium text-slate-500">Vùng mua tham chiếu (Entry Zone)</div>
          <div className="mt-1 text-lg font-bold text-slate-900">
            {formatVnd(detail.entry_zone_low)} – {formatVnd(detail.entry_zone_high)}
          </div>
          <div className="mt-1.5">
            <div className="h-1.5 rounded-full bg-gradient-to-r from-rose-400 via-amber-300 to-emerald-500 relative">
              <div
                className="w-3 h-3 rounded-full bg-slate-900 border-2 border-white shadow-sm absolute top-1/2 -translate-y-1/2 -translate-x-1/2"
                style={{ left: `${gaugePos}%` }}
              />
            </div>
          </div>
        </div>

        <div className="bg-white rounded-2xl border border-slate-200/80 p-4 shadow-xs">
          <div className="flex items-center justify-between text-xs font-medium text-slate-500">
            <span>Chất lượng dữ liệu</span>
            <Database className="w-3.5 h-3.5 text-emerald-600" />
          </div>
          <div className="mt-1 text-lg font-bold text-slate-900">
            {detail.data_quality?.completeness_pct ?? 100}% · {detail.data_quality?.status_label}
          </div>
          <div className="mt-1 text-[11px] text-slate-500">
            BCTC {detail.data_quality?.report_period} · Bất định ±{((detail.data_quality?.uncertainty_band_pct || 20) / 2).toFixed(0)}%
          </div>
        </div>
      </div>

      {/* Main 2-column Layout */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        {/* Left: Chart + Explanation + Financial Health + Data Transparency */}
        <div className="lg:col-span-7 space-y-6">
          <div className="bg-white rounded-2xl border border-slate-200/80 p-5 shadow-xs space-y-4">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <div>
                <h2 className="font-semibold text-slate-900">Biểu đồ Giá, Vùng Hợp lý &amp; Vùng Mua tham chiếu</h2>
                <p className="text-xs text-slate-500">
                  Dải xanh nhạt là vùng mua tham chiếu; đường đứt nét xanh là Fair Value; đường đứt nét đỏ là Stop Loss.
                </p>
              </div>
              <div className="flex gap-1 bg-slate-100 p-1 rounded-xl">
                {RANGES.map((r) => (
                  <button
                    key={r}
                    onClick={() => setRange(r)}
                    className={`px-2.5 py-1 text-xs font-semibold rounded-lg transition cursor-pointer ${
                      range === r ? 'bg-white text-slate-900 shadow-xs' : 'text-slate-500 hover:text-slate-800'
                    }`}
                  >
                    {r}
                  </button>
                ))}
              </div>
            </div>

            <div className="flex flex-wrap items-center gap-x-4 gap-y-1.5 text-[11px] text-slate-600 bg-slate-50 px-3 py-2 rounded-xl border border-slate-100">
              <span className="flex items-center gap-1.5">
                <span className="w-4 h-0.5 bg-slate-900 inline-block" /> Thị giá thực tế (hàng ngày)
              </span>
              <span className="flex items-center gap-1.5">
                <span className="w-4 h-0 border-t-2 border-dashed border-emerald-600 inline-block" /> Giá trị ước tính (nhảy bậc khi ra BCTC quý)
              </span>
              <span className="flex items-center gap-1.5">
                <span className="w-3 h-3 rounded-xs bg-emerald-500/15 border border-emerald-500/30 inline-block" /> Vùng mua tham chiếu
              </span>
              <span className="flex items-center gap-1.5">
                <span className="w-4 h-0 border-t-2 border-dashed border-rose-600 inline-block" /> Ngưỡng cắt lỗ
              </span>
            </div>

            <div className="h-72 w-full">
              <ResponsiveContainer width="100%" height="100%">
                <ComposedChart data={detail.history} margin={{ top: 10, right: 12, left: 0, bottom: 0 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
                  <XAxis dataKey="date" tick={{ fontSize: 11, fill: '#64748b' }} tickFormatter={(d) => d.slice(2, 7)} minTickGap={30} />
                  <YAxis tick={{ fontSize: 11, fill: '#64748b' }} tickFormatter={(v) => `${(v / 1000).toFixed(0)}k`} domain={['auto', 'auto']} width={48} />
                  <Tooltip
                    formatter={(value, name) => {
                      if (name === 'close') return [formatVnd(value), 'Thị giá thực tế']
                      if (name === 'fair_value') return [formatVnd(value), 'Giá trị ước tính']
                      return [formatVnd(value), name]
                    }}
                    labelFormatter={(l) => `Ngày ${formatDateVn(l)}`}
                    contentStyle={{ borderRadius: 12, borderColor: '#e2e8f0', fontSize: 12 }}
                  />
                  <ReferenceArea y1={detail.entry_zone_low} y2={detail.entry_zone_high} fill="#10b981" fillOpacity={0.12} />
                  <Line type="stepAfter" dataKey="fair_value" stroke="#059669" strokeWidth={2} strokeDasharray="5 4" dot={false} isAnimationActive={false} />
                  <Line type="monotone" dataKey="close" stroke="#0f172a" strokeWidth={2.2} dot={false} isAnimationActive={false} />
                  {plan?.stop_loss_price && (
                    <ReferenceLine
                      y={plan.stop_loss_price}
                      stroke="#e11d48"
                      strokeDasharray="3 3"
                      label={{ value: `Cắt lỗ ${formatVnd(plan.stop_loss_price)}`, position: 'insideTopLeft', fill: '#e11d48', fontSize: 10, fontWeight: 600 }}
                    />
                  )}
                </ComposedChart>
              </ResponsiveContainer>
            </div>

            {/* Valuation Explanation */}
            <div className="pt-3 border-t border-slate-100">
              <h3 className="text-sm font-semibold text-slate-900 mb-2">Diễn giải Định giá (Valuation Explanation)</h3>
              <ul className="space-y-2">
                {detail.reasons.map((reason, idx) => (
                  <li key={idx} className="flex items-start gap-2 text-sm text-slate-600">
                    <CheckCircle2 className="w-4 h-4 text-emerald-600 shrink-0 mt-0.5" />
                    <span>{reason}</span>
                  </li>
                ))}
              </ul>
              {detail.data_quality?.note && (
                <p className="mt-3 text-[11px] text-slate-400 bg-slate-50 rounded-lg px-3 py-2">
                  <strong>Minh bạch dữ liệu &amp; bất định:</strong> {detail.data_quality.note}
                </p>
              )}
            </div>
          </div>

          {/* Financial Health 4-Pillar Scorecard */}
          {detail.health && (
            <div className="bg-white rounded-2xl border border-slate-200/80 p-5 shadow-xs space-y-4">
              <div className="flex items-center justify-between">
                <div className="flex items-center gap-2">
                  <HeartPulse className="w-5 h-5 text-emerald-600" />
                  <div>
                    <h3 className="font-semibold text-slate-900 text-sm">Sức khỏe Tài chính (Financial Health)</h3>
                    <p className="text-xs text-slate-500">Đối chiếu 4 trụ cột với trung vị 18 ngân hàng HOSE</p>
                  </div>
                </div>
                <div className="text-right">
                  <span className="text-2xl font-bold text-emerald-700">{detail.health.total}</span>
                  <span className="text-xs text-slate-400">/100 ({detail.health.grade})</span>
                </div>
              </div>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                {detail.health.pillars.map((p) => (
                  <div key={p.name} className="bg-slate-50 rounded-xl p-3 space-y-1.5">
                    <div className="flex justify-between text-xs">
                      <span className="font-semibold text-slate-800">{p.name}</span>
                      <span className="font-bold text-emerald-700">{p.score}/{p.max}</span>
                    </div>
                    <div className="h-2 bg-slate-200 rounded-full overflow-hidden">
                      <div className="h-full bg-emerald-500 rounded-full" style={{ width: `${(p.score / p.max) * 100}%` }} />
                    </div>
                    <div className="flex justify-between text-[11px] text-slate-500">
                      <span>{detail.symbol}: <strong>{p.value}</strong></span>
                      <span>Ngành: {p.sector_avg}</span>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>

        {/* Right: 9.4 Investment Calculator */}
        <div className="lg:col-span-5 bg-white rounded-2xl border border-slate-200/80 p-5 shadow-xs space-y-5 h-fit">
          <div className="flex items-start justify-between gap-2">
            <div>
              <h2 className="font-semibold text-slate-900">Công cụ Tính Kế hoạch &amp; Rủi ro</h2>
              <p className="text-xs text-slate-500">Investment Calculator · Tính cắt lỗ &amp; lời/lỗ trước khi giải ngân</p>
            </div>
            <button
              onClick={copyTradePlan}
              className="flex items-center gap-1 px-2.5 py-1.5 text-xs font-medium bg-slate-100 hover:bg-slate-200 text-slate-700 rounded-lg transition cursor-pointer shrink-0"
            >
              {copied ? <Check className="w-3.5 h-3.5 text-emerald-600" /> : <Copy className="w-3.5 h-3.5" />}
              {copied ? 'Đã chép' : 'Chép'}
            </button>
          </div>

          <div className="space-y-2">
            <label className="text-xs font-semibold text-slate-600">Chế độ tính ngưỡng cắt lỗ</label>
            <div className="grid grid-cols-2 gap-2">
              <button
                onClick={() => setStopMode('atr')}
                className={`p-2.5 rounded-xl border text-left transition cursor-pointer ${
                  stopMode === 'atr'
                    ? 'border-emerald-600 bg-emerald-50/70 text-emerald-900'
                    : 'border-slate-200 bg-white text-slate-600 hover:bg-slate-50'
                }`}
              >
                <div className="text-xs font-bold">Tự động theo mã</div>
                <div className="text-[11px] opacity-75">Khuyên dùng · Theo độ biến động</div>
              </button>
              <button
                onClick={() => setStopMode('fixed')}
                className={`p-2.5 rounded-xl border text-left transition cursor-pointer ${
                  stopMode === 'fixed'
                    ? 'border-slate-900 bg-slate-900 text-white'
                    : 'border-slate-200 bg-white text-slate-600 hover:bg-slate-50'
                }`}
              >
                <div className="text-xs font-bold">Tự chọn mức %</div>
                <div className="text-[11px] opacity-75">Kéo chỉnh -3% đến -20%</div>
              </button>
            </div>
          </div>

          <div className="grid grid-cols-2 gap-3">
            <div>
              <label className="block text-xs font-medium text-slate-600 mb-1">Giá dự kiến mua (VND)</label>
              <input
                type="number"
                step={100}
                value={entryPrice}
                onChange={(e) => setEntryPrice(e.target.value)}
                className="w-full px-3 py-2 text-sm font-semibold bg-slate-50 border border-slate-200 rounded-xl focus:outline-none focus:border-emerald-500"
              />
            </div>
            <div>
              <label className="block text-xs font-medium text-slate-600 mb-1">Số vốn dự kiến (Triệu)</label>
              <input
                type="number"
                min={1}
                step={1}
                value={capitalMillion}
                onChange={(e) => setCapitalMillion(Number(e.target.value))}
                className="w-full px-3 py-2 text-sm font-semibold bg-slate-50 border border-slate-200 rounded-xl focus:outline-none focus:border-emerald-500"
              />
            </div>
          </div>

          {stopMode === 'fixed' && (
            <div className="bg-slate-50 rounded-xl p-3.5 space-y-2.5">
              <div className="flex items-center justify-between text-xs">
                <span className="font-medium text-slate-600">Ngưỡng cắt lỗ cố định</span>
                <span className="font-bold text-rose-600">-{fixedPct}%</span>
              </div>
              <input
                type="range"
                min={3}
                max={20}
                step={0.5}
                value={fixedPct}
                onChange={(e) => setFixedPct(Number(e.target.value))}
                className="w-full accent-rose-600"
              />
              <div className="flex gap-2">
                {PRESET_PCTS.map((p) => (
                  <button
                    key={p}
                    onClick={() => setFixedPct(p)}
                    className={`px-2.5 py-1 text-xs rounded-lg font-medium cursor-pointer ${
                      fixedPct === p ? 'bg-rose-600 text-white' : 'bg-white border border-slate-200 text-slate-600'
                    }`}
                  >
                    -{p}%
                  </button>
                ))}
              </div>
            </div>
          )}

          {plan && (
            <div className="space-y-3 pt-2 border-t border-slate-100">
              <div className="grid grid-cols-2 gap-3">
                <div className="bg-rose-50/70 border border-rose-200/70 rounded-xl p-3.5">
                  <div className="flex items-center gap-1.5 text-xs font-semibold text-rose-700">
                    <ShieldAlert className="w-3.5 h-3.5" />
                    Stop Loss
                  </div>
                  <div className="mt-1 text-xl font-bold text-rose-700">{formatVnd(plan.stop_loss_price)}</div>
                  <div className="text-xs text-rose-600/80">
                    -{plan.stop_loss_pct.toFixed(1)}% · Lỗ tối đa {formatVnd(plan.max_loss_vnd)}
                  </div>
                </div>

                <div className="bg-emerald-50/70 border border-emerald-200/70 rounded-xl p-3.5">
                  <div className="flex items-center gap-1.5 text-xs font-semibold text-emerald-700">
                    <Target className="w-3.5 h-3.5" />
                    Lợi nhuận ước tính
                  </div>
                  <div className="mt-1 text-xl font-bold text-emerald-700">{formatVnd(plan.target_price)}</div>
                  <div className="text-xs text-emerald-600/80">
                    {formatPct(plan.upside_from_entry_pct)} · Lãi {formatVnd(plan.expected_profit_vnd)}
                  </div>
                </div>
              </div>

              <div className="bg-slate-50 rounded-xl p-3.5 flex items-start gap-3">
                <Scale className="w-5 h-5 text-slate-700 shrink-0 mt-0.5" />
                <div className="text-xs space-y-1">
                  <div className="flex items-center gap-2">
                    <span className="font-semibold text-slate-800">Tỷ lệ Lời / Lỗ (R:R):</span>
                    <span className="font-bold text-slate-900">{plan.risk_reward_ratio}:1</span>
                    <span
                      className={`px-2 py-0.5 rounded-full font-semibold ${
                        plan.risk_reward_ratio >= 2
                          ? 'bg-emerald-100 text-emerald-700'
                          : plan.risk_reward_ratio >= 1.2
                            ? 'bg-amber-100 text-amber-700'
                            : 'bg-rose-100 text-rose-700'
                      }`}
                    >
                      {plan.rr_verdict}
                    </span>
                  </div>
                  <p className="text-slate-500 leading-relaxed">{plan.rr_note}</p>
                  <p className="text-slate-400">
                    Khối lượng (lô 100 CP): <strong>{plan.shares.toLocaleString('vi-VN')} cổ phiếu</strong> ({formatVnd(plan.invested_vnd)})
                  </p>
                </div>
              </div>

              <button
                onClick={handleSaveHolding}
                disabled={plan.shares < 100}
                className="w-full flex items-center justify-center gap-2 py-2.5 px-4 bg-slate-900 hover:bg-slate-800 disabled:opacity-40 text-white text-xs font-semibold rounded-xl transition cursor-pointer"
              >
                <PlusCircle className="w-4 h-4" />
                {savedToPort
                  ? `✓ Đã lưu ${detail.symbol} vào Danh mục theo dõi!`
                  : `Lưu kế hoạch này vào Danh mục (Portfolio)`}
              </button>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}
