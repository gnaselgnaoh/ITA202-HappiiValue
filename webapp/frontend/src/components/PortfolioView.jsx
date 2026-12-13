import React, { useEffect, useState } from 'react'
import { Briefcase, Plus, Trash2, AlertTriangle, ShieldCheck, Sparkles, ArrowUpRight } from 'lucide-react'
import { ResponsiveContainer, PieChart, Pie, Cell, Tooltip } from 'recharts'
import PortfolioBuilderView from './PortfolioBuilderView'
import { formatVnd, formatMillionVnd, formatPct } from '../utils/format'

const COLORS = ['#059669', '#2563eb', '#f59e0b', '#7c3aed', '#0ea5e9', '#e11d48']

const SAMPLE_HOLDINGS = [
  { symbol: 'CTG', quantity: 2000, cost_basis: 28500, custom_stop_loss: 26500 },
  { symbol: 'MBB', quantity: 3000, cost_basis: 18200, custom_stop_loss: 16900 },
  { symbol: 'SHB', quantity: 4000, cost_basis: 10500, custom_stop_loss: 9700 },
]

export default function PortfolioView({
  holdings,
  availableSymbols,
  onSaveHoldings,
  onSelectStock,
}) {
  const [subTab, setSubTab] = useState('holdings')
  const [analysis, setAnalysis] = useState(null)
  const [loading, setLoading] = useState(false)

  // Add holding form state
  const [newSymbol, setNewSymbol] = useState('CTG')
  const [newQty, setNewQty] = useState(1000)
  const [newCost, setNewCost] = useState('')
  const [newStop, setNewStop] = useState('')

  useEffect(() => {
    if (!holdings || holdings.length === 0) {
      setAnalysis(null)
      return
    }
    setLoading(true)
    fetch('/api/portfolio/analyze', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ holdings }),
    })
      .then((r) => r.json())
      .then((d) => setAnalysis(d))
      .finally(() => setLoading(false))
  }, [holdings])

  const handleAdd = (e) => {
    e.preventDefault()
    const sym = newSymbol.toUpperCase()
    const qty = Math.max(100, Math.floor(Number(newQty) / 100) * 100)
    const foundItem = availableSymbols.find((s) => s.symbol === sym)
    const cost = Number(newCost) > 0 ? Number(newCost) : foundItem?.close || 20000
    const stop = Number(newStop) > 0 ? Number(newStop) : null

    const existingIdx = holdings.findIndex((h) => h.symbol === sym)
    let updated
    if (existingIdx >= 0) {
      updated = holdings.map((h, idx) =>
        idx === existingIdx ? { symbol: sym, quantity: qty, cost_basis: cost, custom_stop_loss: stop } : h
      )
    } else {
      updated = [...holdings, { symbol: sym, quantity: qty, cost_basis: cost, custom_stop_loss: stop }]
    }
    onSaveHoldings(updated)
    setNewCost('')
    setNewStop('')
  }

  const handleRemove = (sym) => {
    onSaveHoldings(holdings.filter((h) => h.symbol !== sym))
  }

  const loadSamplePortfolio = () => {
    onSaveHoldings(SAMPLE_HOLDINGS)
  }

  return (
    <div className="space-y-6">
      {/* Sub-tab Switcher */}
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div>
          <h1 className="text-lg font-bold text-slate-900">Quản lý Danh mục Đầu tư (Portfolio)</h1>
          <p className="text-xs text-slate-500">
            Theo dõi Holdings, Giá vốn, Lãi/Lỗ, Khoảng cách tới Cắt lỗ, Tỷ trọng phân bổ và Rủi ro tập trung.
          </p>
        </div>
        <div className="flex gap-1 bg-slate-200/70 p-1 rounded-xl">
          <button
            onClick={() => setSubTab('holdings')}
            className={`px-3.5 py-1.5 rounded-lg text-xs font-semibold transition cursor-pointer ${
              subTab === 'holdings' ? 'bg-white text-slate-900 shadow-xs' : 'text-slate-600'
            }`}
          >
            Danh mục của tôi ({holdings.length})
          </button>
          <button
            onClick={() => setSubTab('builder')}
            className={`px-3.5 py-1.5 rounded-lg text-xs font-semibold transition cursor-pointer ${
              subTab === 'builder' ? 'bg-white text-slate-900 shadow-xs' : 'text-slate-600'
            }`}
          >
            Gợi ý phân bổ tự động
          </button>
        </div>
      </div>

      {subTab === 'builder' ? (
        <PortfolioBuilderView onSelectStock={onSelectStock} />
      ) : (
        <>
          {/* Add Holding Form */}
          <form
            onSubmit={handleAdd}
            className="bg-white rounded-2xl border border-slate-200/80 p-4 shadow-xs grid grid-cols-2 md:grid-cols-5 gap-3 items-end"
          >
            <div>
              <label className="block text-xs font-medium text-slate-600 mb-1">Mã cổ phiếu</label>
              <select
                value={newSymbol}
                onChange={(e) => setNewSymbol(e.target.value)}
                className="w-full px-3 py-2 text-sm font-semibold bg-slate-50 border border-slate-200 rounded-xl"
              >
                {availableSymbols.map((s) => (
                  <option key={s.symbol} value={s.symbol}>
                    {s.symbol} — {s.short_name}
                  </option>
                ))}
              </select>
            </div>
            <div>
              <label className="block text-xs font-medium text-slate-600 mb-1">Số lượng (lô 100)</label>
              <input
                type="number"
                min={100}
                step={100}
                value={newQty}
                onChange={(e) => setNewQty(Number(e.target.value))}
                className="w-full px-3 py-2 text-sm bg-slate-50 border border-slate-200 rounded-xl"
              />
            </div>
            <div>
              <label className="block text-xs font-medium text-slate-600 mb-1">Giá vốn (để trống = thị giá)</label>
              <input
                type="number"
                step={100}
                placeholder="VD: 28500"
                value={newCost}
                onChange={(e) => setNewCost(e.target.value)}
                className="w-full px-3 py-2 text-sm bg-slate-50 border border-slate-200 rounded-xl"
              />
            </div>
            <div>
              <label className="block text-xs font-medium text-slate-600 mb-1">Cắt lỗ riêng (tùy chọn)</label>
              <input
                type="number"
                step={100}
                placeholder="Tự động theo mã"
                value={newStop}
                onChange={(e) => setNewStop(e.target.value)}
                className="w-full px-3 py-2 text-sm bg-slate-50 border border-slate-200 rounded-xl"
              />
            </div>
            <button
              type="submit"
              className="flex items-center justify-center gap-1.5 py-2.5 px-4 bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-semibold rounded-xl transition cursor-pointer col-span-2 md:col-span-1"
            >
              <Plus className="w-4 h-4" /> Thêm / Cập nhật
            </button>
          </form>

          {/* Useful Empty State */}
          {holdings.length === 0 ? (
            <div className="bg-white rounded-2xl border border-dashed border-slate-300 p-10 text-center space-y-4">
              <div className="w-12 h-12 rounded-2xl bg-emerald-50 text-emerald-600 flex items-center justify-center mx-auto">
                <Briefcase className="w-6 h-6" />
              </div>
              <div className="max-w-md mx-auto space-y-1">
                <h2 className="font-bold text-slate-900">Danh mục của bạn đang trống</h2>
                <p className="text-xs text-slate-500">
                  Thêm mã cổ phiếu ngân hàng bạn đang nắm giữ ở khung trên để theo dõi Lãi/Lỗ, khoảng cách cắt lỗ và rủi ro tập trung — hoặc dùng thử danh mục mẫu 3 mã ngay.
                </p>
              </div>
              <div className="flex flex-wrap justify-center gap-2.5">
                <button
                  onClick={loadSamplePortfolio}
                  className="inline-flex items-center gap-2 px-4 py-2.5 bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-semibold rounded-xl transition cursor-pointer"
                >
                  <Sparkles className="w-4 h-4" />
                  Dùng thử danh mục mẫu (3 mã: CTG, MBB, SHB)
                </button>
                <button
                  onClick={() => setSubTab('builder')}
                  className="px-4 py-2.5 bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs font-semibold rounded-xl transition cursor-pointer"
                >
                  Hoặc nhờ hệ thống gợi ý phân bổ vốn
                </button>
              </div>
            </div>
          ) : loading && !analysis ? (
            <div className="h-48 bg-slate-200/70 rounded-2xl animate-pulse" />
          ) : (
            analysis?.summary && (
              <>
                {/* Summary KPIs */}
                <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
                  <div className="bg-white rounded-2xl border border-slate-200/80 p-4 shadow-xs">
                    <div className="text-xs text-slate-500">Tổng giá trị danh mục</div>
                    <div className="mt-1 text-2xl font-bold text-slate-900">{formatMillionVnd(analysis.summary.total_value_vnd)}</div>
                    <div className="text-[11px] text-slate-400">Vốn gốc: {formatMillionVnd(analysis.summary.total_cost_vnd)}</div>
                  </div>

                  <div className="bg-white rounded-2xl border border-slate-200/80 p-4 shadow-xs">
                    <div className="text-xs text-slate-500">Tổng Lãi / Lỗ (P&amp;L)</div>
                    <div className={`mt-1 text-2xl font-bold ${analysis.summary.total_pnl_vnd >= 0 ? 'text-emerald-600' : 'text-rose-600'}`}>
                      {formatPct(analysis.summary.total_pnl_pct)}
                    </div>
                    <div className="text-[11px] text-slate-500">{formatVnd(analysis.summary.total_pnl_vnd)}</div>
                  </div>

                  <div className="bg-white rounded-2xl border border-slate-200/80 p-4 shadow-xs">
                    <div className="text-xs text-slate-500">Cảnh báo Cắt lỗ</div>
                    <div className={`mt-1 text-2xl font-bold ${analysis.summary.near_stop_loss_count > 0 ? 'text-rose-600' : 'text-emerald-600'}`}>
                      {analysis.summary.near_stop_loss_count} mã
                    </div>
                    <div className="text-[11px] text-slate-500">Đang tiệm cận hoặc chạm cắt lỗ</div>
                  </div>

                  <div className="bg-white rounded-2xl border border-slate-200/80 p-4 shadow-xs">
                    <div className="text-xs text-slate-500">Rủi ro tập trung</div>
                    <div
                      className={`mt-1 text-lg font-bold ${
                        analysis.concentration_risk.level === 'HIGH'
                          ? 'text-rose-600'
                          : analysis.concentration_risk.level === 'MEDIUM'
                            ? 'text-amber-600'
                            : 'text-emerald-600'
                      }`}
                    >
                      {analysis.concentration_risk.label}
                    </div>
                    <div className="text-[11px] text-slate-500">
                      Tỷ trọng cao nhất: {analysis.concentration_risk.max_allocation_pct}% ({analysis.concentration_risk.top_symbol})
                    </div>
                  </div>
                </div>

                {/* Concentration Risk Banner */}
                <div
                  className={`rounded-2xl p-4 border flex items-start gap-3 text-xs ${
                    analysis.concentration_risk.level === 'HIGH'
                      ? 'bg-rose-50 border-rose-200 text-rose-800'
                      : analysis.concentration_risk.level === 'MEDIUM'
                        ? 'bg-amber-50 border-amber-200 text-amber-800'
                        : 'bg-emerald-50 border-emerald-200 text-emerald-800'
                  }`}
                >
                  {analysis.concentration_risk.level === 'LOW' ? (
                    <ShieldCheck className="w-4 h-4 shrink-0 mt-0.5" />
                  ) : (
                    <AlertTriangle className="w-4 h-4 shrink-0 mt-0.5" />
                  )}
                  <div>
                    <strong>Đánh giá Rủi ro Tập trung (Concentration Risk):</strong> {analysis.concentration_risk.note}
                  </div>
                </div>

                {/* Holdings Table + Allocation Chart */}
                <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
                  <div className="lg:col-span-8 bg-white rounded-2xl border border-slate-200/80 shadow-xs overflow-hidden">
                    <div className="overflow-x-auto">
                      <table className="w-full text-left border-collapse text-sm">
                        <thead>
                          <tr className="bg-slate-50/70 text-[11px] font-semibold uppercase text-slate-500 border-b border-slate-200/80">
                            <th className="py-3 px-4">Mã CP</th>
                            <th className="py-3 px-3 text-right">SL / Giá vốn</th>
                            <th className="py-3 px-3 text-right">Thị giá</th>
                            <th className="py-3 px-3 text-right">Lãi / Lỗ</th>
                            <th className="py-3 px-3 text-right">Cách Cắt lỗ</th>
                            <th className="py-3 px-3 text-right">Tỷ trọng</th>
                            <th className="py-3 px-3" />
                          </tr>
                        </thead>
                        <tbody className="divide-y divide-slate-100">
                          {analysis.holdings.map((h) => (
                            <tr key={h.symbol} className="hover:bg-slate-50 transition">
                              <td className="py-3 px-4">
                                <button
                                  onClick={() => onSelectStock(h.symbol)}
                                  className="font-bold text-slate-900 hover:text-emerald-700 inline-flex items-center gap-1 cursor-pointer"
                                >
                                  {h.symbol} <ArrowUpRight className="w-3 h-3 text-slate-400" />
                                </button>
                                <div className="text-[11px] text-slate-400">{h.short_name}</div>
                              </td>
                              <td className="py-3 px-3 text-right">
                                <div className="font-medium text-slate-800">{h.quantity.toLocaleString('vi-VN')}</div>
                                <div className="text-[11px] text-slate-400">{formatVnd(h.cost_basis)}</div>
                              </td>
                              <td className="py-3 px-3 text-right font-semibold text-slate-900">{formatVnd(h.current_price)}</td>
                              <td className="py-3 px-3 text-right">
                                <div className={`font-bold ${h.pnl_vnd >= 0 ? 'text-emerald-600' : 'text-rose-600'}`}>
                                  {formatPct(h.pnl_pct)}
                                </div>
                                <div className="text-[11px] text-slate-400">{formatVnd(h.pnl_vnd)}</div>
                              </td>
                              <td className="py-3 px-3 text-right">
                                <span
                                  className={`inline-flex px-2 py-0.5 rounded-full text-xs font-semibold ${
                                    h.stop_loss_status === 'BREACHED'
                                      ? 'bg-rose-100 text-rose-700'
                                      : h.stop_loss_status === 'WARNING'
                                        ? 'bg-amber-100 text-amber-700'
                                        : 'bg-emerald-50 text-emerald-700'
                                  }`}
                                >
                                  {h.stop_loss_distance_pct <= 0 ? 'Chạm cắt lỗ' : `+${h.stop_loss_distance_pct}%`}
                                </span>
                                <div className="text-[11px] text-slate-400 mt-0.5">SL: {formatVnd(h.stop_loss_price)}</div>
                              </td>
                              <td className="py-3 px-3 text-right font-semibold text-slate-700">{h.allocation_pct}%</td>
                              <td className="py-3 px-3 text-right">
                                <button
                                  onClick={() => handleRemove(h.symbol)}
                                  title="Xóa khỏi danh mục"
                                  className="p-1.5 text-slate-400 hover:text-rose-600 rounded-lg cursor-pointer"
                                >
                                  <Trash2 className="w-4 h-4" />
                                </button>
                              </td>
                            </tr>
                          ))}
                        </tbody>
                      </table>
                    </div>
                  </div>

                  {/* Allocation Pie Chart */}
                  <div className="lg:col-span-4 bg-white rounded-2xl border border-slate-200/80 p-5 shadow-xs flex flex-col justify-between">
                    <h3 className="font-semibold text-slate-900 text-sm">Tỷ trọng Phân bổ (Allocation)</h3>
                    <div className="h-52 w-full">
                      <ResponsiveContainer width="100%" height="100%">
                        <PieChart>
                          <Pie
                            data={analysis.holdings}
                            dataKey="market_value_vnd"
                            nameKey="symbol"
                            innerRadius={48}
                            outerRadius={78}
                            paddingAngle={3}
                          >
                            {analysis.holdings.map((entry, i) => (
                              <Cell key={entry.symbol} fill={COLORS[i % COLORS.length]} />
                            ))}
                          </Pie>
                          <Tooltip formatter={(val) => formatVnd(val)} />
                        </PieChart>
                      </ResponsiveContainer>
                    </div>
                    <div className="space-y-1.5 text-xs">
                      {analysis.holdings.map((h, i) => (
                        <div key={h.symbol} className="flex items-center justify-between">
                          <span className="flex items-center gap-2">
                            <span className="w-2.5 h-2.5 rounded-full" style={{ background: COLORS[i % COLORS.length] }} />
                            <strong className="text-slate-800">{h.symbol}</strong>
                          </span>
                          <span className="text-slate-600">{h.allocation_pct}%</span>
                        </div>
                      ))}
                    </div>
                  </div>
                </div>
              </>
            )
          )}
        </>
      )}
    </div>
  )
}
