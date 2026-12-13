export function formatVnd(val) {
  if (val === null || val === undefined || Number.isNaN(Number(val))) return '—'
  return `${Math.round(Number(val)).toLocaleString('vi-VN')}đ`
}

export function formatMillionVnd(val) {
  if (val === null || val === undefined || Number.isNaN(Number(val))) return '—'
  const m = Number(val) / 1_000_000
  return `${m.toLocaleString('vi-VN', { minimumFractionDigits: 1, maximumFractionDigits: 1 })} tr`
}

export function formatPct(val, withSign = true) {
  if (val === null || val === undefined || Number.isNaN(Number(val))) return '—'
  const n = Number(val)
  const sign = withSign && n > 0 ? '+' : ''
  return `${sign}${n.toFixed(1)}%`
}

export function formatDateVn(iso) {
  if (!iso) return '—'
  const [y, m, d] = iso.split('-')
  return d ? `${d}/${m}/${y}` : iso
}

export function signalBadgeClass(code) {
  if (code === 'BUY') return 'bg-emerald-50 text-emerald-700 ring-1 ring-emerald-600/20'
  if (code === 'CAUTION') return 'bg-rose-50 text-rose-700 ring-1 ring-rose-600/20'
  return 'bg-amber-50 text-amber-700 ring-1 ring-amber-600/20'
}

export function trendBadgeClass(code) {
  if (code === 'UP') return 'bg-emerald-50 text-emerald-700'
  if (code === 'DOWN') return 'bg-rose-50 text-rose-700'
  return 'bg-slate-100 text-slate-600'
}

export function riskBadgeClass(code) {
  if (code === 'HIGH') return 'bg-rose-50 text-rose-700 ring-1 ring-rose-600/20'
  if (code === 'LOW') return 'bg-emerald-50 text-emerald-700 ring-1 ring-emerald-600/20'
  return 'bg-amber-50 text-amber-700 ring-1 ring-amber-600/20'
}
