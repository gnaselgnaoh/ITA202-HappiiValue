import React from 'react'
import { Star, Bell, ArrowUpRight, Trash2, Sparkles, TrendingUp, TrendingDown, Minus } from 'lucide-react'
import { formatVnd, formatPct, signalBadgeClass, riskBadgeClass, trendBadgeClass } from '../utils/format'

export default function WatchlistView({
  allItems,
  watchlist,
  onToggleWatchlist,
  onAddDefaults,
  onSelectStock,
}) {
  const watchedItems = (allItems || []).filter((x) => watchlist.includes(x.symbol))

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div>
          <h1 className="text-lg font-bold text-slate-900">Danh sách Theo dõi &amp; Cảnh báo (Watchlist)</h1>
          <p className="text-xs text-slate-500">
            Theo dõi thay đổi giá, biến động định giá, trạng thái rủi ro và các cảnh báo hành động có ý nghĩa.
          </p>
        </div>
        <span className="text-xs text-slate-500 bg-white border border-slate-200 px-3 py-1.5 rounded-full">
          Đang theo dõi <strong>{watchedItems.length}</strong> mã
        </span>
      </div>

      {watchedItems.length === 0 ? (
        <div className="bg-white rounded-2xl border border-dashed border-slate-300 p-10 text-center space-y-4">
          <div className="w-12 h-12 rounded-2xl bg-amber-50 text-amber-500 flex items-center justify-center mx-auto">
            <Star className="w-6 h-6" />
          </div>
          <div className="max-w-md mx-auto space-y-1">
            <h2 className="font-bold text-slate-900">Chưa có cổ phiếu nào trong Watchlist</h2>
            <p className="text-xs text-slate-500">
              Bấm biểu tượng ngôi sao ★ ở trang Khám phá hoặc Chi tiết mã để theo dõi biến động định giá và nhận cảnh báo vùng mua.
            </p>
          </div>
          <button
            onClick={onAddDefaults}
            className="inline-flex items-center gap-2 px-4 py-2.5 bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-semibold rounded-xl transition cursor-pointer"
          >
            <Sparkles className="w-4 h-4" />
            Thêm nhanh Top 3 cổ phiếu định giá hấp dẫn nhất
          </button>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {watchedItems.map((item) => (
            <div
              key={item.symbol}
              className="bg-white rounded-2xl border border-slate-200/80 p-5 shadow-xs space-y-4 hover:border-emerald-300 transition"
            >
              <div className="flex items-start justify-between gap-3">
                <div onClick={() => onSelectStock(item.symbol)} className="cursor-pointer">
                  <div className="flex items-center gap-2">
                    <span className="text-lg font-bold text-slate-900">{item.symbol}</span>
                    <span className={`px-2 py-0.5 rounded-full text-[11px] font-semibold ${signalBadgeClass(item.signal_code)}`}>
                      {item.signal_short}
                    </span>
                    <span className={`px-2 py-0.5 rounded-full text-[11px] font-semibold ${riskBadgeClass(item.risk_code)}`}>
                      {item.risk_label}
                    </span>
                  </div>
                  <div className="text-xs text-slate-500 mt-0.5">{item.short_name}</div>
                </div>

                <div className="flex items-center gap-1">
                  <button
                    onClick={() => onSelectStock(item.symbol)}
                    className="p-1.5 rounded-lg bg-slate-100 hover:bg-emerald-50 text-slate-600 hover:text-emerald-700 cursor-pointer"
                    title="Xem chi tiết"
                  >
                    <ArrowUpRight className="w-4 h-4" />
                  </button>
                  <button
                    onClick={() => onToggleWatchlist(item.symbol)}
                    className="p-1.5 rounded-lg hover:bg-rose-50 text-slate-400 hover:text-rose-600 cursor-pointer"
                    title="Bỏ theo dõi"
                  >
                    <Trash2 className="w-4 h-4" />
                  </button>
                </div>
              </div>

              {/* Price & Valuation Change Grid */}
              <div className="grid grid-cols-3 gap-2.5 text-center bg-slate-50 rounded-xl p-3">
                <div>
                  <div className="text-[11px] text-slate-400">Giá / 5 phiên</div>
                  <div className="font-bold text-slate-900 text-sm">{formatVnd(item.close)}</div>
                  <div className={`text-[11px] font-semibold ${item.price_change_5d_pct >= 0 ? 'text-emerald-600' : 'text-rose-600'}`}>
                    {formatPct(item.price_change_5d_pct)}
                  </div>
                </div>
                <div>
                  <div className="text-[11px] text-slate-400">Định giá / 5 phiên</div>
                  <div className="font-bold text-emerald-700 text-sm">{formatPct(item.upside_pct)}</div>
                  <div className="text-[11px] text-slate-500">Δ {formatPct(item.upside_change_5d_pct)}</div>
                </div>
                <div>
                  <div className="text-[11px] text-slate-400">Xu hướng</div>
                  <div className="mt-1">
                    <span className={`inline-flex items-center gap-1 px-2 py-0.5 rounded-md text-xs font-semibold ${trendBadgeClass(item.trend_code)}`}>
                      {item.trend_code === 'UP' && <TrendingUp className="w-3 h-3" />}
                      {item.trend_code === 'DOWN' && <TrendingDown className="w-3 h-3" />}
                      {item.trend_code === 'SIDEWAYS' && <Minus className="w-3 h-3" />}
                      {item.trend_label.replace('Xu hướng ', '')}
                    </span>
                  </div>
                </div>
              </div>

              {/* Meaningful Alerts */}
              <div className="space-y-1.5">
                <div className="flex items-center gap-1.5 text-[11px] font-semibold text-slate-500 uppercase">
                  <Bell className="w-3.5 h-3.5 text-emerald-600" /> Cảnh báo đáng chú ý
                </div>
                {item.alerts?.length > 0 ? (
                  <div className="flex flex-wrap gap-1.5">
                    {item.alerts.map((al, i) => (
                      <span
                        key={i}
                        className={`text-xs px-2.5 py-1 rounded-lg font-medium ${
                          al.type === 'positive'
                            ? 'bg-emerald-50 text-emerald-700'
                            : al.type === 'danger'
                              ? 'bg-rose-50 text-rose-700'
                              : al.type === 'warning'
                                ? 'bg-amber-50 text-amber-800'
                                : 'bg-blue-50 text-blue-700'
                        }`}
                      >
                        {al.text}
                      </span>
                    ))}
                  </div>
                ) : (
                  <div className="text-xs text-slate-400">Chưa có biến động bất thường trong 5 phiên gần nhất.</div>
                )}
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}
