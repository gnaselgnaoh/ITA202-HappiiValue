import React, { useEffect, useState } from 'react'
import { X, Database, ShieldCheck, RefreshCw, CheckCircle2, RotateCcw, Clock } from 'lucide-react'
import { formatDateVn } from '../utils/format'

export default function DataTrustModal({ open, onClose, onDataRefreshed }) {
  const [status, setStatus] = useState(null)
  const [syncing, setSyncing] = useState(false)
  const [syncMsg, setSyncMsg] = useState(null)
  const [syncErr, setSyncErr] = useState(null)

  const loadStatus = () => {
    fetch('/api/data/status')
      .then((r) => r.json())
      .then((d) => setStatus(d))
  }

  useEffect(() => {
    if (open) {
      setSyncMsg(null)
      setSyncErr(null)
      loadStatus()
    }
  }, [open])

  if (!open) return null

  const triggerRefresh = (mode) => {
    setSyncing(true)
    setSyncMsg(null)
    setSyncErr(null)
    fetch('/api/data/refresh', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ mode }),
    })
      .then(async (r) => {
        const body = await r.json()
        if (!r.ok) throw new Error(body.detail || 'Lỗi đồng bộ dữ liệu')
        setSyncMsg(body.message)
        loadStatus()
        if (onDataRefreshed) onDataRefreshed()
      })
      .catch((e) => setSyncErr(e.message))
      .finally(() => setSyncing(false))
  }

  return (
    <div className="fixed inset-0 z-50 bg-slate-900/50 backdrop-blur-xs flex items-center justify-center p-4">
      <div className="bg-white rounded-2xl border border-slate-200 max-w-2xl w-full max-h-[90vh] overflow-y-auto shadow-xl">
        <div className="p-5 border-b border-slate-100 flex items-center justify-between sticky top-0 bg-white z-10">
          <div className="flex items-center gap-2.5">
            <div className="w-9 h-9 rounded-xl bg-emerald-50 text-emerald-700 flex items-center justify-center">
              <Database className="w-5 h-5" />
            </div>
            <div>
              <h2 className="font-bold text-slate-900">Nguồn Dữ liệu, Độ tin cậy &amp; Cập nhật Live</h2>
              <p className="text-xs text-slate-500">Minh bạch xuất xứ dữ liệu sàn HOSE và cơ chế kiểm chứng thực tế</p>
            </div>
          </div>
          <button onClick={onClose} className="p-1.5 rounded-lg hover:bg-slate-100 text-slate-500 cursor-pointer">
            <X className="w-5 h-5" />
          </button>
        </div>

        <div className="p-5 space-y-5">
          {/* Current Freshness & Live Refresh Controls */}
          <div className="bg-slate-50 rounded-xl p-4 border border-slate-200/80 space-y-3">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <div className="flex items-center gap-2 text-xs text-slate-600">
                <Clock className="w-4 h-4 text-emerald-600" />
                <span>
                  Trạng thái: <strong className="text-slate-900">{status?.data_mode || 'Đang tải...'}</strong>
                </span>
              </div>
              <span className="text-[11px] text-slate-400">Đồng bộ lúc: {status?.last_synced_at}</span>
            </div>

            {status?.stats && (
              <div className="grid grid-cols-3 gap-2.5 text-center">
                <div className="bg-white rounded-lg p-2.5 border border-slate-100">
                  <div className="text-[11px] text-slate-400">Phiên gần nhất</div>
                  <div className="font-bold text-slate-900 text-sm">{formatDateVn(status.stats.latest_date)}</div>
                </div>
                <div className="bg-white rounded-lg p-2.5 border border-slate-100">
                  <div className="text-[11px] text-slate-400">Tổng dữ liệu sạch</div>
                  <div className="font-bold text-slate-900 text-sm">
                    {status.stats.total_rows.toLocaleString('vi-VN')} phiên
                  </div>
                </div>
                <div className="bg-white rounded-lg p-2.5 border border-slate-100">
                  <div className="text-[11px] text-slate-400">Phạm vi</div>
                  <div className="font-bold text-slate-900 text-sm">{status.stats.banks_count} NH sàn HOSE</div>
                </div>
              </div>
            )}

            <div className="flex flex-wrap gap-2 pt-1">
              <button
                onClick={() => triggerRefresh('live_today')}
                disabled={syncing}
                className="flex items-center gap-2 px-4 py-2 bg-emerald-600 hover:bg-emerald-700 disabled:opacity-50 text-white text-xs font-semibold rounded-xl transition cursor-pointer"
              >
                <RefreshCw className={`w-3.5 h-3.5 ${syncing ? 'animate-spin' : ''}`} />
                {syncing ? 'Đang kéo dữ liệu từ sàn HOSE (~15 giây)...' : 'Cập nhật Live mới nhất từ sàn HOSE'}
              </button>
              <button
                onClick={() => triggerRefresh('research_snapshot')}
                disabled={syncing}
                className="flex items-center gap-1.5 px-3.5 py-2 bg-white hover:bg-slate-100 disabled:opacity-50 border border-slate-200 text-slate-700 text-xs font-semibold rounded-xl transition cursor-pointer"
              >
                <RotateCcw className="w-3.5 h-3.5" />
                Khôi phục mốc báo cáo (13/11/2026)
              </button>
            </div>

            {syncMsg && (
              <div className="text-xs text-emerald-700 bg-emerald-50 border border-emerald-200 rounded-lg px-3 py-2 font-medium">
                ✓ {syncMsg}
              </div>
            )}
            {syncErr && (
              <div className="text-xs text-rose-700 bg-rose-50 border border-rose-200 rounded-lg px-3 py-2 font-medium">
                ! {syncErr}
              </div>
            )}
          </div>

          {/* Data Sources */}
          <div className="space-y-2.5">
            <h3 className="text-sm font-bold text-slate-900">1. Dữ liệu được lấy từ đâu?</h3>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
              {(status?.sources || []).map((src, i) => (
                <div key={i} className="rounded-xl border border-slate-200/80 p-3.5 space-y-1">
                  <div className="flex items-center justify-between gap-2">
                    <span className="font-semibold text-xs text-slate-900">{src.name}</span>
                  </div>
                  <div className="text-[11px] font-medium text-emerald-700">{src.type}</div>
                  <p className="text-xs text-slate-500 leading-relaxed">{src.detail}</p>
                </div>
              ))}
            </div>
          </div>

          {/* Proof of Trust */}
          <div className="space-y-2.5">
            <h3 className="text-sm font-bold text-slate-900 flex items-center gap-1.5">
              <ShieldCheck className="w-4 h-4 text-emerald-600" />
              2. Làm sao chứng minh dữ liệu &amp; định giá đáng tin cậy?
            </h3>
            <ul className="space-y-2">
              {(status?.trust_guarantees || []).map((g, i) => (
                <li key={i} className="flex items-start gap-2 text-xs text-slate-600 leading-relaxed">
                  <CheckCircle2 className="w-4 h-4 text-emerald-600 shrink-0 mt-0.5" />
                  <span>{g}</span>
                </li>
              ))}
            </ul>
          </div>
        </div>
      </div>
    </div>
  )
}
