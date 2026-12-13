import React, { useEffect, useState } from 'react'
import { Briefcase, Shield, Scale, Rocket, ArrowUpRight, Sparkles } from 'lucide-react'
import { formatVnd, formatMillionVnd, formatPct } from '../utils/format'

const APPETITES = [
  { id: 'safe', label: 'An toàn & Phòng thủ', desc: 'Biến động thấp, nền tảng khỏe', icon: Shield },
  { id: 'balanced', label: 'Cân bằng (Khuyên dùng)', desc: 'Hài hòa giá rẻ & sức khỏe', icon: Scale },
  { id: 'growth', label: 'Tăng trưởng & Săn rẻ', desc: 'Ưu tiên chiết khấu sâu, lợi nhuận cao', icon: Rocket },
]

export default function PortfolioBuilderView({ onSelectStock }) {
  const [capitalMillion, setCapitalMillion] = useState(200)
  const [appetite, setAppetite] = useState('balanced')
  const [maxStocks, setMaxStocks] = useState(4)
  const [stopMode, setStopMode] = useState('atr')
  const [data, setData] = useState(null)
  const [loading, setLoading] = useState(false)

  const generate = () => {
    setLoading(true)
    fetch('/api/portfolio-builder', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        capital_vnd: (Number(capitalMillion) || 100) * 1_000_000,
        risk_appetite: appetite,
        max_stocks: Number(maxStocks),
        stop_loss_mode: stopMode,
        fixed_stop_pct: 7.0,
      }),
    })
      .then((r) => r.json())
      .then((d) => setData(d))
      .finally(() => setLoading(false))
  }

  useEffect(() => {
    generate()
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [appetite, maxStocks, stopMode])

  return (
    <div className="space-y-6">
      {/* Builder Form */}
      <div className="bg-white rounded-2xl border border-slate-200/80 p-5 shadow-xs space-y-5">
        <div className="flex items-start justify-between gap-4">
          <div>
            <h1 className="text-lg font-bold text-slate-900 flex items-center gap-2">
              <Briefcase className="w-5 h-5 text-emerald-600" />
              Gợi ý Phân bổ Danh mục Đầu tư Tự động
            </h1>
            <p className="text-xs text-slate-500 mt-0.5">
              Nhập số vốn và chọn khẩu vị rủi ro — hệ thống tự chọn các mã ngân hàng rẻ &amp; khỏe nhất, chia tỷ trọng theo lô 100 CP sàn HOSE và đặt sẵn cắt lỗ cho từng mã.
            </p>
          </div>
        </div>

        {/* Risk Appetite Selector */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
          {APPETITES.map((a) => {
            const Icon = a.icon
            const active = appetite === a.id
            return (
              <button
                key={a.id}
                onClick={() => setAppetite(a.id)}
                className={`p-4 rounded-xl border text-left transition cursor-pointer ${
                  active
                    ? 'border-emerald-600 bg-emerald-50/70 ring-1 ring-emerald-600/30'
                    : 'border-slate-200 hover:bg-slate-50'
                }`}
              >
                <div className="flex items-center gap-2">
                  <Icon className={`w-4 h-4 ${active ? 'text-emerald-700' : 'text-slate-500'}`} />
                  <span className={`text-sm font-bold ${active ? 'text-emerald-900' : 'text-slate-800'}`}>{a.label}</span>
                </div>
                <p className="text-xs text-slate-500 mt-1">{a.desc}</p>
              </button>
            )
          })}
        </div>

        {/* Capital + Controls */}
        <div className="grid grid-cols-1 sm:grid-cols-4 gap-3 items-end">
          <div>
            <label className="block text-xs font-medium text-slate-600 mb-1">Số vốn dự kiến (Triệu VND)</label>
            <input
              type="number"
              min={2}
              step={1}
              value={capitalMillion}
              onChange={(e) => setCapitalMillion(Number(e.target.value))}
              className="w-full px-3.5 py-2 text-sm font-bold bg-slate-50 border border-slate-200 rounded-xl"
            />
          </div>
          <div>
            <label className="block text-xs font-medium text-slate-600 mb-1">Số mã muốn nắm giữ</label>
            <select
              value={maxStocks}
              onChange={(e) => setMaxStocks(Number(e.target.value))}
              className="w-full px-3 py-2 text-sm bg-slate-50 border border-slate-200 rounded-xl"
            >
              {[1, 2, 3, 4, 5, 6].map((n) => (
                <option key={n} value={n}>{n} mã ngân hàng</option>
              ))}
            </select>
          </div>
          <div>
            <label className="block text-xs font-medium text-slate-600 mb-1">Chế độ cắt lỗ</label>
            <select
              value={stopMode}
              onChange={(e) => setStopMode(e.target.value)}
              className="w-full px-3 py-2 text-sm bg-slate-50 border border-slate-200 rounded-xl"
            >
              <option value="atr">Tự động theo biến động mã</option>
              <option value="fixed">Cố định -7%</option>
            </select>
          </div>
          <button
            onClick={generate}
            disabled={loading}
            className="flex items-center justify-center gap-2 py-2.5 px-4 bg-emerald-600 hover:bg-emerald-700 text-white text-sm font-semibold rounded-xl transition cursor-pointer"
          >
            <Sparkles className="w-4 h-4" />
            {loading ? 'Đang tính toán...' : 'Tính lại phân bổ'}
          </button>
        </div>
      </div>

      {/* Portfolio Summary KPIs */}
      {data && (
        <>
          <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="bg-white rounded-2xl border border-slate-200/80 p-5 shadow-xs">
              <div className="text-xs font-medium text-slate-500">Tổng vốn giải ngân</div>
              <div className="mt-1 text-2xl font-bold text-slate-900">{formatMillionVnd(data.summary.invested_vnd)}</div>
              <div className="text-xs text-slate-400 mt-1">Tiền mặt dư: {formatVnd(data.summary.cash_remaining_vnd)}</div>
            </div>
            <div className="bg-white rounded-2xl border border-emerald-200/80 p-5 shadow-xs">
              <div className="text-xs font-medium text-emerald-700">Lợi nhuận kỳ vọng</div>
              <div className="mt-1 text-2xl font-bold text-emerald-600">
                {formatPct(data.summary.expected_return_pct)}
              </div>
              <div className="text-xs text-slate-500 mt-1">+{formatMillionVnd(data.summary.expected_profit_vnd)}</div>
            </div>
            <div className="bg-white rounded-2xl border border-rose-200/80 p-5 shadow-xs">
              <div className="text-xs font-medium text-rose-700">Rủi ro tối đa (nếu chạm cắt lỗ)</div>
              <div className="mt-1 text-2xl font-bold text-rose-600">
                -{data.summary.max_risk_pct.toFixed(1)}%
              </div>
              <div className="text-xs text-slate-500 mt-1">-{formatMillionVnd(data.summary.max_loss_vnd)}</div>
            </div>
            <div className="bg-white rounded-2xl border border-slate-200/80 p-5 shadow-xs">
              <div className="text-xs font-medium text-slate-500">Tỷ lệ Lời / Lỗ toàn danh mục</div>
              <div className="mt-1 text-2xl font-bold text-slate-900">{data.summary.portfolio_rr}:1</div>
              <div className="text-xs text-emerald-600 font-medium mt-1">
                {data.summary.portfolio_rr >= 2 ? 'Cân đối rất hấp dẫn' : 'Mức chấp nhận được'}
              </div>
            </div>
          </div>

          {/* Allocation Table */}
          <div className="bg-white rounded-2xl border border-slate-200/80 shadow-xs overflow-hidden">
            <div className="p-4 border-b border-slate-100 flex items-center justify-between">
              <div>
                <h2 className="font-semibold text-slate-900">Danh mục đề xuất — {data.appetite_label}</h2>
                <p className="text-xs text-slate-500">{data.appetite_desc}</p>
              </div>
            </div>
            <div className="overflow-x-auto">
              <table className="w-full text-left border-collapse text-sm">
                <thead>
                  <tr className="bg-slate-50/70 text-[11px] font-semibold uppercase tracking-wider text-slate-500 border-b border-slate-200/80">
                    <th className="py-3 px-5">Mã cổ phiếu</th>
                    <th className="py-3 px-3 text-right">Tỷ trọng</th>
                    <th className="py-3 px-3 text-right">Số lượng (CP)</th>
                    <th className="py-3 px-3 text-right">Giá trị mua</th>
                    <th className="py-3 px-3 text-right">Giá mục tiêu</th>
                    <th className="py-3 px-3 text-right">Cắt lỗ bảo vệ</th>
                    <th className="py-3 px-5 text-right">Chi tiết</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-100">
                  {data.allocations.map((a) => (
                    <tr
                      key={a.symbol}
                      onClick={() => onSelectStock(a.symbol)}
                      className="hover:bg-slate-50 transition cursor-pointer"
                    >
                      <td className="py-3.5 px-5">
                        <div className="font-bold text-slate-900">{a.symbol} <span className="font-normal text-slate-500">· {a.short_name}</span></div>
                        <div className="text-xs text-slate-400">Sức khỏe {a.health_score}/100 · {a.risk_profile}</div>
                      </td>
                      <td className="py-3.5 px-3 text-right font-semibold text-slate-900">{a.weight_pct}%</td>
                      <td className="py-3.5 px-3 text-right font-semibold text-slate-800">{a.shares.toLocaleString('vi-VN')}</td>
                      <td className="py-3.5 px-3 text-right text-slate-700">{formatVnd(a.invested_vnd)}</td>
                      <td className="py-3.5 px-3 text-right">
                        <div className="font-semibold text-emerald-700">{formatVnd(a.fair_value)}</div>
                        <div className="text-xs text-emerald-600">{formatPct(a.upside_pct)}</div>
                      </td>
                      <td className="py-3.5 px-3 text-right">
                        <div className="font-semibold text-rose-600">{formatVnd(a.stop_loss_price)}</div>
                        <div className="text-xs text-slate-400">-{a.stop_loss_pct}%</div>
                      </td>
                      <td className="py-3.5 px-5 text-right">
                        <span className="inline-flex items-center gap-1 text-xs font-semibold text-emerald-700">
                          Xem <ArrowUpRight className="w-3.5 h-3.5" />
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </>
      )}
    </div>
  )
}
