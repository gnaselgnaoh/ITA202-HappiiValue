import React, { useMemo, useState } from 'react'
import {
  Search,
  Star,
  GitCompare,
  CheckSquare,
  Square,
  TrendingUp,
  TrendingDown,
  Minus,
  ArrowUpDown,
  RotateCcw,
  PlusCircle,
} from 'lucide-react'
import { formatVnd, formatPct, signalBadgeClass, trendBadgeClass, riskBadgeClass } from '../utils/format'

export default function ScreenerView({
  data,
  loading,
  watchlist,
  onToggleWatchlist,
  onSelectStock,
  onOpenCompare,
  onOpenAddBank,
}) {
  const [query, setQuery] = useState('')
  const [valStatus, setValStatus] = useState('ALL')
  const [trendFilter, setTrendFilter] = useState('ALL')
  const [riskFilter, setRiskFilter] = useState('ALL')
  const [minUpside, setMinUpside] = useState('')
  const [maxPrice, setMaxPrice] = useState('')
  const [sortBy, setSortBy] = useState('upside_pct')
  const [sortDir, setSortDir] = useState('desc')
  const [compareList, setCompareList] = useState([])

  const toggleCompare = (e, sym) => {
    e.stopPropagation()
    setCompareList((prev) => {
      if (prev.includes(sym)) return prev.filter((s) => s !== sym)
      if (prev.length >= 4) return prev
      return [...prev, sym]
    })
  }

  const handleSort = (col) => {
    if (sortBy === col) {
      setSortDir((d) => (d === 'desc' ? 'asc' : 'desc'))
    } else {
      setSortBy(col)
      setSortDir('desc')
    }
  }

  const resetFilters = () => {
    setQuery('')
    setValStatus('ALL')
    setTrendFilter('ALL')
    setRiskFilter('ALL')
    setMinUpside('')
    setMaxPrice('')
  }

  const filtered = useMemo(() => {
    if (!data?.items) return []
    const q = query.trim().toLowerCase()
    const list = data.items.filter((item) => {
      if (q && !item.symbol.toLowerCase().includes(q) && !item.short_name.toLowerCase().includes(q)) return false
      if (valStatus !== 'ALL' && item.signal_code !== valStatus) return false
      if (trendFilter !== 'ALL' && item.trend_code !== trendFilter) return false
      if (riskFilter !== 'ALL' && item.risk_code !== riskFilter) return false
      if (minUpside !== '' && item.upside_pct < Number(minUpside)) return false
      if (maxPrice !== '' && item.close > Number(maxPrice) * 1000) return false
      return true
    })
    return [...list].sort((a, b) => {
      const av = a[sortBy] ?? 0
      const bv = b[sortBy] ?? 0
      if (typeof av === 'string') return sortDir === 'asc' ? av.localeCompare(bv) : bv.localeCompare(av)
      return sortDir === 'asc' ? av - bv : bv - av
    })
  }, [data, query, valStatus, trendFilter, riskFilter, minUpside, maxPrice, sortBy, sortDir])

  if (loading) {
    return (
      <div className="space-y-4 animate-pulse">
        <div className="h-28 bg-slate-200/70 rounded-2xl" />
        <div className="h-96 bg-slate-200/70 rounded-2xl" />
      </div>
    )
  }

  const hasActiveFilter = query || valStatus !== 'ALL' || trendFilter !== 'ALL' || riskFilter !== 'ALL' || minUpside !== '' || maxPrice !== ''

  return (
    <div className="space-y-5">
      {/* 9.2 Stock Discovery Filter Panel */}
      <div className="bg-white rounded-2xl border border-slate-200/80 p-4 sm:p-5 shadow-xs space-y-4">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <div>
            <h1 className="text-lg font-bold text-slate-900">Khám phá Cổ phiếu Ngân hàng (Stock Discovery)</h1>
            <p className="text-xs text-slate-500">
              Lọc nhanh theo Ticker, Giá hiện tại, Fair Value, Upside, Trạng thái định giá, Xu hướng và Mức độ rủi ro.
            </p>
          </div>
          <div className="flex items-center gap-2">
            <button
              onClick={onOpenAddBank}
              className="flex items-center gap-1.5 px-3 py-1.5 bg-slate-900 hover:bg-slate-800 text-white text-xs font-semibold rounded-lg transition cursor-pointer"
            >
              <PlusCircle className="w-3.5 h-3.5" /> Thêm mã NH
            </button>
            {hasActiveFilter && (
              <button
                onClick={resetFilters}
                className="flex items-center gap-1 px-3 py-1.5 text-xs font-medium text-slate-600 bg-slate-100 hover:bg-slate-200 rounded-lg cursor-pointer"
              >
                <RotateCcw className="w-3.5 h-3.5" /> Xóa lọc
              </button>
            )}
            {compareList.length >= 2 && (
              <button
                onClick={() => onOpenCompare(compareList)}
                className="flex items-center gap-1.5 px-3.5 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-semibold rounded-lg shadow-xs transition cursor-pointer"
              >
                <GitCompare className="w-3.5 h-3.5" />
                So sánh {compareList.length} mã
              </button>
            )}
          </div>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-6 gap-3">
          <div className="relative lg:col-span-2">
            <Search className="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2" />
            <input
              type="text"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="Tìm Ticker hoặc tên (VD: CTG, MBB)..."
              className="w-full pl-9 pr-3 py-2 text-xs sm:text-sm bg-slate-50 border border-slate-200 rounded-xl focus:outline-none focus:border-emerald-500"
            />
          </div>

          <select
            value={valStatus}
            onChange={(e) => setValStatus(e.target.value)}
            className="px-3 py-2 text-xs sm:text-sm bg-slate-50 border border-slate-200 rounded-xl"
          >
            <option value="ALL">Định giá: Tất cả</option>
            <option value="BUY">Định giá rẻ (Mua)</option>
            <option value="HOLD">Hợp lý (Giữ)</option>
            <option value="CAUTION">Định giá cao</option>
          </select>

          <select
            value={trendFilter}
            onChange={(e) => setTrendFilter(e.target.value)}
            className="px-3 py-2 text-xs sm:text-sm bg-slate-50 border border-slate-200 rounded-xl"
          >
            <option value="ALL">Xu hướng: Tất cả</option>
            <option value="UP">Xu hướng tăng</option>
            <option value="SIDEWAYS">Đi ngang</option>
            <option value="DOWN">Xu hướng giảm</option>
          </select>

          <select
            value={riskFilter}
            onChange={(e) => setRiskFilter(e.target.value)}
            className="px-3 py-2 text-xs sm:text-sm bg-slate-50 border border-slate-200 rounded-xl"
          >
            <option value="ALL">Rủi ro: Tất cả</option>
            <option value="LOW">Rủi ro thấp</option>
            <option value="MEDIUM">Rủi ro trung bình</option>
            <option value="HIGH">Rủi ro cao</option>
          </select>

          <div className="grid grid-cols-2 gap-1.5">
            <input
              type="number"
              placeholder="Upside ≥%"
              value={minUpside}
              onChange={(e) => setMinUpside(e.target.value)}
              className="px-2.5 py-2 text-xs bg-slate-50 border border-slate-200 rounded-xl"
            />
            <input
              type="number"
              placeholder="Giá ≤(k)"
              value={maxPrice}
              onChange={(e) => setMaxPrice(e.target.value)}
              className="px-2.5 py-2 text-xs bg-slate-50 border border-slate-200 rounded-xl"
            />
          </div>
        </div>
      </div>

      {/* Discovery Table */}
      <div className="bg-white rounded-2xl border border-slate-200/80 shadow-xs overflow-hidden">
        <div className="px-4 py-2.5 bg-slate-50/60 border-b border-slate-100 flex items-center justify-between text-xs text-slate-500">
          <span>Hiển thị <strong>{filtered.length}</strong> / {data?.total_banks ?? 18} ngân hàng HOSE</span>
          <span>Bấm tiêu đề cột để sắp xếp · Tích ô vuông để so sánh 2–4 mã</span>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-left border-collapse">
            <thead>
              <tr className="bg-slate-50/70 text-[11px] font-semibold uppercase tracking-wider text-slate-500 border-b border-slate-200/80">
                <th className="py-3 pl-4 pr-2 w-16">Chọn</th>
                <th className="py-3 px-3 cursor-pointer" onClick={() => handleSort('symbol')}>
                  <span className="inline-flex items-center gap-1">Ticker <ArrowUpDown className="w-3 h-3" /></span>
                </th>
                <th className="py-3 px-3 text-right cursor-pointer" onClick={() => handleSort('close')}>
                  <span className="inline-flex items-center gap-1">Giá hiện tại <ArrowUpDown className="w-3 h-3" /></span>
                </th>
                <th className="py-3 px-3 text-right cursor-pointer" onClick={() => handleSort('fair_value')}>
                  <span className="inline-flex items-center gap-1">Fair Value <ArrowUpDown className="w-3 h-3" /></span>
                </th>
                <th className="py-3 px-3 text-right cursor-pointer" onClick={() => handleSort('upside_pct')}>
                  <span className="inline-flex items-center gap-1">Upside <ArrowUpDown className="w-3 h-3" /></span>
                </th>
                <th className="py-3 px-3 text-center">Định giá</th>
                <th className="py-3 px-3 text-center">Xu hướng</th>
                <th className="py-3 px-3 text-center">Rủi ro</th>
                <th className="py-3 px-4 text-right cursor-pointer" onClick={() => handleSort('health_score')}>
                  <span className="inline-flex items-center gap-1">Sức khỏe <ArrowUpDown className="w-3 h-3" /></span>
                </th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100 text-sm">
              {filtered.map((item) => {
                const isStarred = watchlist.includes(item.symbol)
                const isChecked = compareList.includes(item.symbol)
                return (
                  <tr
                    key={item.symbol}
                    onClick={() => onSelectStock(item.symbol)}
                    className="hover:bg-slate-50/90 transition cursor-pointer group"
                  >
                    <td className="py-3.5 pl-4 pr-2">
                      <div className="flex items-center gap-2">
                        <button
                          title="Chọn so sánh (2–4 mã)"
                          onClick={(e) => toggleCompare(e, item.symbol)}
                          className="text-slate-400 hover:text-emerald-600 cursor-pointer"
                        >
                          {isChecked ? <CheckSquare className="w-4 h-4 text-emerald-600" /> : <Square className="w-4 h-4" />}
                        </button>
                        <button
                          title="Thêm vào Watchlist"
                          onClick={(e) => {
                            e.stopPropagation()
                            onToggleWatchlist(item.symbol)
                          }}
                          className="text-slate-300 hover:text-amber-500 cursor-pointer"
                        >
                          <Star className={`w-4 h-4 ${isStarred ? 'fill-amber-400 text-amber-400' : ''}`} />
                        </button>
                      </div>
                    </td>
                    <td className="py-3.5 px-3">
                      <div className="font-bold text-slate-900 group-hover:text-emerald-700">{item.symbol}</div>
                      <div className="text-xs text-slate-400">{item.short_name}</div>
                    </td>
                    <td className="py-3.5 px-3 text-right">
                      <div className="font-medium text-slate-800">{formatVnd(item.close)}</div>
                      <div className={`text-[11px] ${item.price_change_1d_pct >= 0 ? 'text-emerald-600' : 'text-rose-600'}`}>
                        {formatPct(item.price_change_1d_pct)}
                      </div>
                    </td>
                    <td className="py-3.5 px-3 text-right font-semibold text-slate-900">{formatVnd(item.fair_value)}</td>
                    <td className="py-3.5 px-3 text-right">
                      <span
                        className={`font-bold ${
                          item.upside_pct >= 15 ? 'text-emerald-600' : item.upside_pct <= -10 ? 'text-rose-600' : 'text-slate-600'
                        }`}
                      >
                        {formatPct(item.upside_pct)}
                      </span>
                    </td>
                    <td className="py-3.5 px-3 text-center">
                      <span className={`inline-flex px-2.5 py-0.5 rounded-full text-xs font-semibold ${signalBadgeClass(item.signal_code)}`}>
                        {item.signal_short}
                      </span>
                    </td>
                    <td className="py-3.5 px-3 text-center">
                      <span className={`inline-flex items-center gap-1 px-2 py-0.5 rounded-md text-xs font-medium ${trendBadgeClass(item.trend_code)}`}>
                        {item.trend_code === 'UP' && <TrendingUp className="w-3 h-3" />}
                        {item.trend_code === 'DOWN' && <TrendingDown className="w-3 h-3" />}
                        {item.trend_code === 'SIDEWAYS' && <Minus className="w-3 h-3" />}
                        {item.trend_label.replace('Xu hướng ', '')}
                      </span>
                    </td>
                    <td className="py-3.5 px-3 text-center">
                      <span className={`inline-flex px-2 py-0.5 rounded-full text-[11px] font-semibold ${riskBadgeClass(item.risk_code)}`}>
                        {item.risk_label.replace('Rủi ro ', '')}
                      </span>
                    </td>
                    <td className="py-3.5 px-4 text-right font-semibold text-slate-700">{item.health_score}/100</td>
                  </tr>
                )
              })}
              {filtered.length === 0 && (
                <tr>
                  <td colSpan={9} className="py-12 text-center space-y-2">
                    <div className="text-sm font-medium text-slate-600">Không có cổ phiếu nào khớp điều kiện lọc.</div>
                    <button
                      onClick={resetFilters}
                      className="text-xs font-semibold text-emerald-700 underline cursor-pointer"
                    >
                      Đặt lại tất cả bộ lọc
                    </button>
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  )
}
