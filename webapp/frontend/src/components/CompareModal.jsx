import React, { useEffect, useState } from 'react'
import { X, Crown, ArrowRight } from 'lucide-react'
import { formatVnd, formatPct, signalBadgeClass } from '../utils/format'

export default function CompareModal({ symbols, onClose, onSelectStock }) {
  const [data, setData] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    if (!symbols || symbols.length < 2) return
    setLoading(true)
    fetch('/api/compare', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ symbols }),
    })
      .then((r) => r.json())
      .then((d) => setData(d))
      .finally(() => setLoading(false))
  }, [symbols])

  if (!symbols || symbols.length < 2) return null

  const metrics = [
    { key: 'close', label: 'Thị giá hiện tại', fmt: (x) => formatVnd(x.close) },
    { key: 'fair_value', label: 'Giá trị ước tính', fmt: (x) => formatVnd(x.fair_value), bold: true },
    { key: 'upside_pct', label: 'Tiềm năng (Upside)', fmt: (x) => formatPct(x.upside_pct), highlight: true },
    { key: 'health_score', label: 'Điểm Sức khỏe (0–100)', fmt: (x) => `${x.health_score}/100 (${x.health_grade})` },
    { key: 'roe_pct', label: 'Hiệu quả ROE', fmt: (x) => `${x.roe_pct}%` },
    { key: 'pb', label: 'Định giá P/B', fmt: (x) => `${x.pb}x` },
    { key: 'profit_growth_pct', label: 'Tăng trưởng LN (YoY)', fmt: (x) => formatPct(x.profit_growth_pct) },
    { key: 'stop_loss_price', label: 'Cắt lỗ gợi ý', fmt: (x) => `${formatVnd(x.stop_loss_price)} (-${x.stop_loss_pct}%)` },
    { key: 'risk_reward_ratio', label: 'Tỷ lệ Lời/Lỗ (R:R)', fmt: (x) => `${x.risk_reward_ratio}:1` },
    { key: 'risk_profile', label: 'Nhóm biến động', fmt: (x) => x.risk_profile },
  ]

  return (
    <div className="fixed inset-0 z-50 bg-slate-900/50 backdrop-blur-xs flex items-center justify-center p-4">
      <div className="bg-white rounded-2xl border border-slate-200 max-w-4xl w-full max-h-[90vh] overflow-y-auto shadow-xl">
        <div className="p-5 border-b border-slate-100 flex items-center justify-between sticky top-0 bg-white">
          <div>
            <h2 className="font-bold text-slate-900 text-lg">So sánh trực tiếp cổ phiếu ngân hàng</h2>
            <p className="text-xs text-slate-500">Đặt cạnh nhau để chọn mã có biên an toàn và nền tảng tốt nhất</p>
          </div>
          <button onClick={onClose} className="p-1.5 rounded-lg hover:bg-slate-100 text-slate-500 cursor-pointer">
            <X className="w-5 h-5" />
          </button>
        </div>

        <div className="p-5">
          {loading ? (
            <div className="py-12 text-center text-slate-400 text-sm">Đang đối chiếu các mã...</div>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full text-left border-collapse text-sm">
                <thead>
                  <tr className="border-b border-slate-200">
                    <th className="py-3 px-3 text-xs font-semibold text-slate-500 uppercase">Tiêu chí</th>
                    {(data?.items || []).map((item) => {
                      const isWinner = item.symbol === data.winner_symbol
                      return (
                        <th key={item.symbol} className={`py-3 px-4 text-center ${isWinner ? 'bg-emerald-50/70 rounded-t-xl' : ''}`}>
                          <div className="flex flex-col items-center gap-1">
                            {isWinner && (
                              <span className="inline-flex items-center gap-1 text-[10px] font-bold bg-emerald-600 text-white px-2 py-0.5 rounded-full">
                                <Crown className="w-3 h-3" /> Nổi bật nhất
                              </span>
                            )}
                            <span className="text-base font-bold text-slate-900">{item.symbol}</span>
                            <span className="text-[11px] font-normal text-slate-500">{item.short_name}</span>
                            <span className={`px-2 py-0.5 rounded-full text-[10px] font-semibold ${signalBadgeClass(item.signal_code)}`}>
                              {item.signal_short}
                            </span>
                          </div>
                        </th>
                      )
                    })}
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-100">
                  {metrics.map((m) => (
                    <tr key={m.key}>
                      <td className="py-2.5 px-3 text-xs font-medium text-slate-500">{m.label}</td>
                      {(data?.items || []).map((item) => {
                        const isWinner = item.symbol === data.winner_symbol
                        return (
                          <td
                            key={item.symbol}
                            className={`py-2.5 px-4 text-center ${isWinner ? 'bg-emerald-50/40' : ''} ${
                              m.bold ? 'font-bold text-slate-900' : 'text-slate-700'
                            } ${
                              m.highlight
                                ? item.upside_pct >= 15
                                  ? 'font-bold text-emerald-600'
                                  : item.upside_pct <= -10
                                    ? 'font-bold text-rose-600'
                                    : 'font-semibold text-slate-600'
                                : ''
                            }`}
                          >
                            {m.fmt(item)}
                          </td>
                        )
                      })}
                    </tr>
                  ))}
                  <tr>
                    <td className="py-3 px-3" />
                    {(data?.items || []).map((item) => (
                      <td key={item.symbol} className="py-3 px-4 text-center">
                        <button
                          onClick={() => {
                            onClose()
                            onSelectStock(item.symbol)
                          }}
                          className="inline-flex items-center gap-1 text-xs font-semibold text-emerald-700 hover:text-emerald-900 cursor-pointer"
                        >
                          Lập kế hoạch mua <ArrowRight className="w-3.5 h-3.5" />
                        </button>
                      </td>
                    ))}
                  </tr>
                </tbody>
              </table>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}
