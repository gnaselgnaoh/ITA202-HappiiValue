import React, { useEffect, useMemo, useRef, useState } from 'react'
import { Search, X, ArrowRight } from 'lucide-react'
import { formatVnd, formatPct, signalBadgeClass } from '../utils/format'

export default function QuickSearchModal({ open, items, onClose, onSelectStock }) {
  const [query, setQuery] = useState('')
  const inputRef = useRef(null)

  useEffect(() => {
    if (open) {
      setQuery('')
      setTimeout(() => inputRef.current?.focus(), 30)
    }
  }, [open])

  useEffect(() => {
    const onKey = (e) => {
      if (e.key === 'Escape' && open) onClose()
    }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [open, onClose])

  const results = useMemo(() => {
    if (!items) return []
    const q = query.trim().toLowerCase()
    if (!q) return items.slice(0, 7)
    return items
      .filter(
        (x) =>
          x.symbol.toLowerCase().includes(q) ||
          x.short_name.toLowerCase().includes(q) ||
          (x.full_name || '').toLowerCase().includes(q)
      )
      .slice(0, 8)
  }, [items, query])

  if (!open) return null

  return (
    <div
      onClick={onClose}
      className="fixed inset-0 z-50 bg-slate-900/45 backdrop-blur-xs flex items-start justify-center pt-[12vh] p-4"
    >
      <div
        onClick={(e) => e.stopPropagation()}
        className="bg-white rounded-2xl border border-slate-200 max-w-lg w-full shadow-2xl overflow-hidden"
      >
        <div className="flex items-center gap-2.5 px-4 py-3.5 border-b border-slate-100">
          <Search className="w-4 h-4 text-slate-400 shrink-0" />
          <input
            ref={inputRef}
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === 'Enter' && results.length > 0) {
                onSelectStock(results[0].symbol)
                onClose()
              }
            }}
            placeholder="Nhập mã hoặc tên ngân hàng (VD: CTG, MBB, Vietcombank)..."
            className="flex-1 text-sm text-slate-900 placeholder:text-slate-400 focus:outline-none"
          />
          <button onClick={onClose} className="p-1 text-slate-400 hover:text-slate-700 cursor-pointer">
            <X className="w-4 h-4" />
          </button>
        </div>

        <div className="max-h-80 overflow-y-auto divide-y divide-slate-100">
          {results.map((item) => (
            <button
              key={item.symbol}
              onClick={() => {
                onSelectStock(item.symbol)
                onClose()
              }}
              className="w-full px-4 py-3 flex items-center justify-between hover:bg-slate-50 transition text-left cursor-pointer group"
            >
              <div className="flex items-center gap-3">
                <div className="w-9 h-9 rounded-xl bg-slate-100 group-hover:bg-emerald-50 flex items-center justify-center font-bold text-xs text-slate-800 group-hover:text-emerald-700">
                  {item.symbol}
                </div>
                <div>
                  <div className="text-sm font-semibold text-slate-900">{item.short_name}</div>
                  <div className="text-xs text-slate-400">
                    Thị giá {formatVnd(item.close)} · Ước tính {formatVnd(item.fair_value)}
                  </div>
                </div>
              </div>
              <div className="flex items-center gap-2.5">
                <span className={`text-xs font-bold ${item.upside_pct >= 15 ? 'text-emerald-600' : item.upside_pct <= -10 ? 'text-rose-600' : 'text-slate-600'}`}>
                  {formatPct(item.upside_pct)}
                </span>
                <span className={`px-2 py-0.5 rounded-full text-[10px] font-semibold ${signalBadgeClass(item.signal_code)}`}>
                  {item.signal_short}
                </span>
                <ArrowRight className="w-3.5 h-3.5 text-slate-300 group-hover:text-emerald-600" />
              </div>
            </button>
          ))}
          {results.length === 0 && (
            <div className="py-10 text-center text-xs text-slate-400">
              Không tìm thấy mã ngân hàng nào khớp "{query}".
            </div>
          )}
        </div>

        <div className="px-4 py-2 bg-slate-50 border-t border-slate-100 flex items-center justify-between text-[11px] text-slate-400">
          <span>Enter để mở mã đầu tiên · ESC để đóng</span>
          <span>18 ngân hàng sàn HOSE</span>
        </div>
      </div>
    </div>
  )
}
