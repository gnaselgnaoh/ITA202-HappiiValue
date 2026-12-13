import React, { useState } from 'react'
import { X, PlusCircle, Loader2, CheckCircle2, AlertCircle, Building2 } from 'lucide-react'

const SUGGESTED_BANKS = [
  { symbol: 'BAB', name: 'Bắc Á Bank' },
  { symbol: 'ABB', name: 'ABBank' },
  { symbol: 'KLB', name: 'Kiên Long Bank' },
  { symbol: 'VAB', name: 'Việt Á Bank' },
  { symbol: 'BVB', name: 'BVBank' },
]

export default function AddStockModal({ open, existingSymbols = [], onClose, onAdded }) {
  const [symbol, setSymbol] = useState('')
  const [shortName, setShortName] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [successMsg, setSuccessMsg] = useState(null)

  if (!open) return null

  const submitAdd = (symInput, nameInput) => {
    const cleanSym = (symInput || symbol).trim().toUpperCase()
    const cleanName = (nameInput !== undefined ? nameInput : shortName).trim()
    if (!cleanSym) return

    setLoading(true)
    setError(null)
    setSuccessMsg(null)

    fetch('/api/stocks/add', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ symbol: cleanSym, short_name: cleanName || null }),
    })
      .then(async (r) => {
        const body = await r.json()
        if (!r.ok) throw new Error(body.detail || 'Không thể thêm mã cổ phiếu này.')
        setSuccessMsg(body.message)
        setSymbol('')
        setShortName('')
        if (onAdded) onAdded(cleanSym)
      })
      .catch((e) => setError(e.message))
      .finally(() => setLoading(false))
  }

  return (
    <div
      onClick={onClose}
      className="fixed inset-0 z-50 bg-slate-900/50 backdrop-blur-xs flex items-center justify-center p-4"
    >
      <div
        onClick={(e) => e.stopPropagation()}
        className="bg-white rounded-2xl border border-slate-200 max-w-lg w-full shadow-2xl overflow-hidden"
      >
        <div className="p-5 border-b border-slate-100 flex items-center justify-between">
          <div className="flex items-center gap-2.5">
            <div className="w-9 h-9 rounded-xl bg-emerald-50 text-emerald-700 flex items-center justify-center">
              <Building2 className="w-5 h-5" />
            </div>
            <div>
              <h2 className="font-bold text-slate-900">Thêm mã Ngân hàng mới</h2>
              <p className="text-xs text-slate-500">Tự động tải lịch sử giá, BCTC quý &amp; định giá toàn luồng</p>
            </div>
          </div>
          <button onClick={onClose} className="p-1.5 rounded-lg hover:bg-slate-100 text-slate-500 cursor-pointer">
            <X className="w-5 h-5" />
          </button>
        </div>

        <div className="p-5 space-y-4">
          <form
            onSubmit={(e) => {
              e.preventDefault()
              submitAdd()
            }}
            className="space-y-3"
          >
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
              <div>
                <label className="block text-xs font-semibold text-slate-700 mb-1">Mã ngân hàng *</label>
                <input
                  type="text"
                  maxLength={5}
                  value={symbol}
                  onChange={(e) => setSymbol(e.target.value.toUpperCase())}
                  placeholder="VD: BAB, ABB, KLB..."
                  className="w-full px-3.5 py-2 text-sm font-bold uppercase bg-slate-50 border border-slate-200 rounded-xl focus:outline-none focus:border-emerald-500"
                />
              </div>
              <div>
                <label className="block text-xs font-semibold text-slate-700 mb-1">Tên gọi ngắn (tùy chọn)</label>
                <input
                  type="text"
                  value={shortName}
                  onChange={(e) => setShortName(e.target.value)}
                  placeholder="VD: Bắc Á Bank"
                  className="w-full px-3.5 py-2 text-sm bg-slate-50 border border-slate-200 rounded-xl focus:outline-none focus:border-emerald-500"
                />
              </div>
            </div>

            <button
              type="submit"
              disabled={loading || symbol.trim().length < 3}
              className="w-full flex items-center justify-center gap-2 py-2.5 px-4 bg-emerald-600 hover:bg-emerald-700 disabled:opacity-50 text-white text-xs font-semibold rounded-xl transition cursor-pointer"
            >
              {loading ? (
                <>
                  <Loader2 className="w-4 h-4 animate-spin" />
                  Đang tải dữ liệu sàn &amp; chạy định giá (~4 giây)...
                </>
              ) : (
                <>
                  <PlusCircle className="w-4 h-4" />
                  Tải dữ liệu &amp; Định giá mã này
                </>
              )}
            </button>
          </form>

          {/* Suggested Vietnamese banks not yet in list */}
          <div className="space-y-2">
            <div className="text-[11px] font-semibold text-slate-500 uppercase">Gợi ý ngân hàng mở rộng (HNX / UPCoM)</div>
            <div className="flex flex-wrap gap-1.5">
              {SUGGESTED_BANKS.map((b) => {
                const exists = existingSymbols.includes(b.symbol)
                return (
                  <button
                    key={b.symbol}
                    disabled={loading || exists}
                    onClick={() => {
                      setSymbol(b.symbol)
                      setShortName(b.name)
                      submitAdd(b.symbol, b.name)
                    }}
                    className={`px-2.5 py-1.5 rounded-lg text-xs font-medium border transition cursor-pointer ${
                      exists
                        ? 'bg-slate-50 border-slate-200 text-slate-400 cursor-not-allowed'
                        : 'bg-white border-slate-200 hover:border-emerald-500 hover:text-emerald-700 text-slate-700'
                    }`}
                  >
                    {b.symbol} · {b.name} {exists ? '(Đã có)' : '+'}
                  </button>
                )
              })}
            </div>
          </div>

          {successMsg && (
            <div className="flex items-start gap-2 text-xs text-emerald-800 bg-emerald-50 border border-emerald-200 rounded-xl p-3">
              <CheckCircle2 className="w-4 h-4 text-emerald-600 shrink-0 mt-0.5" />
              <span>{successMsg}</span>
            </div>
          )}

          {error && (
            <div className="flex items-start gap-2 text-xs text-rose-800 bg-rose-50 border border-rose-200 rounded-xl p-3">
              <AlertCircle className="w-4 h-4 text-rose-600 shrink-0 mt-0.5" />
              <span>{error}</span>
            </div>
          )}

          <p className="text-[11px] text-slate-400 leading-relaxed">
            <strong>Lưu ý phạm vi:</strong> Hệ thống chỉ chấp nhận cổ phiếu thuộc nhóm ngành <strong>Ngân hàng</strong> (tự động kiểm tra chỉ tiêu BCTC tổ chức tín dụng) để giữ độ chính xác định giá cao nhất.
          </p>
        </div>
      </div>
    </div>
  )
}
