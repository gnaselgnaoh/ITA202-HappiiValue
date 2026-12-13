import React, { useEffect, useState } from 'react'
import {
  LayoutDashboard,
  Compass,
  Briefcase,
  Star,
  History,
  Sparkles,
  ShieldCheck,
  Search,
  Cpu,
  PlusCircle,
  Activity,
} from 'lucide-react'
import DashboardView from './components/DashboardView'
import ScreenerView from './components/ScreenerView'
import StockDetailView from './components/StockDetailView'
import PortfolioView from './components/PortfolioView'
import WatchlistView from './components/WatchlistView'
import BacktestView from './components/BacktestView'
import MethodologyView from './components/MethodologyView'
import TechnicalSignalsView from './components/TechnicalSignalsView'
import DataTrustModal from './components/DataTrustModal'
import CompareModal from './components/CompareModal'
import QuickSearchModal from './components/QuickSearchModal'
import QuickStockDrawer from './components/QuickStockDrawer'
import AddStockModal from './components/AddStockModal'
import { formatDateVn } from './utils/format'

export default function App() {
  const [tab, setTab] = useState('dashboard')
  const [drawerSymbol, setDrawerSymbol] = useState(null)
  const [fullDetailSymbol, setFullDetailSymbol] = useState(null)
  const [screenerData, setScreenerData] = useState(null)
  const [loading, setLoading] = useState(true)
  const [refreshKey, setRefreshKey] = useState(0)
  const [trustOpen, setTrustOpen] = useState(false)
  const [searchOpen, setSearchOpen] = useState(false)
  const [addBankOpen, setAddBankOpen] = useState(false)
  const [compareSymbols, setCompareSymbols] = useState([])

  const [watchlist, setWatchlist] = useState(() => {
    try {
      return JSON.parse(localStorage.getItem('happii_watchlist') || '[]')
    } catch {
      return []
    }
  })

  const [holdings, setHoldings] = useState(() => {
    try {
      return JSON.parse(localStorage.getItem('happii_holdings') || '[]')
    } catch {
      return []
    }
  })

  const fetchScreener = () => {
    setLoading(true)
    fetch('/api/screener')
      .then((r) => r.json())
      .then((d) => setScreenerData(d))
      .finally(() => setLoading(false))
  }

  useEffect(() => {
    fetchScreener()
  }, [refreshKey])

  // Global Cmd+K / Ctrl+K shortcut for Quick Search
  useEffect(() => {
    const onKeyDown = (e) => {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault()
        setSearchOpen((prev) => !prev)
      }
    }
    window.addEventListener('keydown', onKeyDown)
    return () => window.removeEventListener('keydown', onKeyDown)
  }, [])

  const toggleWatchlist = (sym) => {
    setWatchlist((prev) => {
      const next = prev.includes(sym) ? prev.filter((s) => s !== sym) : [...prev, sym]
      localStorage.setItem('happii_watchlist', JSON.stringify(next))
      return next
    })
  }

  const addDefaultWatchlist = () => {
    const top3 = (screenerData?.items || []).slice(0, 3).map((x) => x.symbol)
    const next = Array.from(new Set([...watchlist, ...top3]))
    setWatchlist(next)
    localStorage.setItem('happii_watchlist', JSON.stringify(next))
  }

  const saveHoldings = (next) => {
    setHoldings(next)
    localStorage.setItem('happii_holdings', JSON.stringify(next))
  }

  const addOrUpdateHolding = (item) => {
    const exists = holdings.findIndex((h) => h.symbol === item.symbol)
    const next =
      exists >= 0 ? holdings.map((h, i) => (i === exists ? item : h)) : [...holdings, item]
    saveHoldings(next)
  }

  // Option A signature flow: click any stock -> open Quick Drawer (no lost scroll/filters!)
  const handleQuickOpenStock = (symbol) => {
    setDrawerSymbol(symbol)
  }

  const handleExpandFullStock = (symbol) => {
    setDrawerSymbol(null)
    setFullDetailSymbol(symbol)
    window.scrollTo({ top: 0, behavior: 'smooth' })
  }

  const handleSwitchTab = (nextTab) => {
    setFullDetailSymbol(null)
    setDrawerSymbol(null)
    setTab(nextTab)
    window.scrollTo({ top: 0, behavior: 'smooth' })
  }

  const navItems = [
    { id: 'dashboard', label: 'Tổng quan', icon: LayoutDashboard, badge: null },
    { id: 'discovery', label: 'Khám phá', icon: Compass, badge: screenerData?.total_banks || 18 },
    { id: 'portfolio', label: 'Danh mục', icon: Briefcase, badge: holdings.length || null },
    { id: 'watchlist', label: 'Theo dõi', icon: Star, badge: watchlist.length || null },
    { id: 'ta_signals', label: 'Tín hiệu Kỹ thuật', icon: Activity, badge: null },
    { id: 'backtest', label: 'Kiểm chứng', icon: History, badge: null },
    { id: 'methodology', label: 'Mô hình AI', icon: Cpu, badge: null },
  ]

  return (
    <div className="min-h-screen bg-slate-50 flex flex-col lg:flex-row">
      {/* Desktop Left Sidebar (Option A) */}
      <aside className="hidden lg:flex lg:flex-col lg:w-64 lg:fixed lg:inset-y-0 bg-white border-r border-slate-200/80 z-20">
        {/* Brand */}
        <div className="p-5 pb-4 flex items-center gap-3">
          <button
            onClick={() => handleSwitchTab('dashboard')}
            className="flex items-center gap-2.5 cursor-pointer text-left"
          >
            <div className="w-9 h-9 rounded-xl bg-emerald-600 text-white flex items-center justify-center shadow-xs">
              <Sparkles className="w-5 h-5" />
            </div>
            <div>
              <div className="font-bold text-slate-900 leading-tight">HappiiValue</div>
              <div className="text-[11px] text-slate-400">Định giá Ngân hàng HOSE</div>
            </div>
          </button>
        </div>

        {/* Quick Search ⌘K + Add Bank Trigger */}
        <div className="px-4 pb-3 space-y-2">
          <button
            onClick={() => setSearchOpen(true)}
            className="w-full flex items-center justify-between px-3 py-2 bg-slate-50 hover:bg-slate-100 border border-slate-200/80 rounded-xl text-xs text-slate-500 transition cursor-pointer"
          >
            <span className="flex items-center gap-2">
              <Search className="w-3.5 h-3.5 text-slate-400" />
              Tìm mã nhanh...
            </span>
            <kbd className="px-1.5 py-0.5 text-[10px] font-mono bg-white border border-slate-200 rounded text-slate-500">
              ⌘K
            </kbd>
          </button>
          <button
            onClick={() => setAddBankOpen(true)}
            className="w-full flex items-center justify-center gap-1.5 px-3 py-2 bg-slate-900 hover:bg-slate-800 text-white rounded-xl text-xs font-semibold transition cursor-pointer"
          >
            <PlusCircle className="w-3.5 h-3.5" />
            Thêm mã Ngân hàng mới
          </button>
        </div>

        {/* Navigation Links */}
        <nav className="flex-1 px-3 space-y-1 overflow-y-auto">
          {navItems.map((item) => {
            const Icon = item.icon
            const active = !fullDetailSymbol && tab === item.id
            return (
              <button
                key={item.id}
                onClick={() => handleSwitchTab(item.id)}
                className={`w-full flex items-center justify-between px-3 py-2.5 rounded-xl text-sm font-semibold transition cursor-pointer ${
                  active
                    ? 'bg-emerald-50 text-emerald-800 ring-1 ring-emerald-600/15'
                    : 'text-slate-600 hover:bg-slate-50 hover:text-slate-900'
                }`}
              >
                <span className="flex items-center gap-2.5">
                  <Icon className={`w-4 h-4 ${active ? 'text-emerald-600' : 'text-slate-400'}`} />
                  {item.label}
                </span>
                {item.badge !== null && (
                  <span
                    className={`text-[11px] px-2 py-0.5 rounded-full font-semibold ${
                      active ? 'bg-emerald-600 text-white' : 'bg-slate-100 text-slate-500'
                    }`}
                  >
                    {item.badge}
                  </span>
                )}
              </button>
            )
          })}
        </nav>

        {/* Bottom Data Freshness & Trust Card */}
        <div className="p-4 border-t border-slate-100 space-y-2.5">
          <button
            onClick={() => setTrustOpen(true)}
            className="w-full p-3 rounded-xl bg-emerald-50/80 hover:bg-emerald-100/80 border border-emerald-200/70 text-left transition cursor-pointer space-y-1"
          >
            <div className="flex items-center gap-1.5 text-xs font-bold text-emerald-800">
              <ShieldCheck className="w-4 h-4 text-emerald-600 shrink-0" />
              Nguồn HOSE · Minh bạch
            </div>
            <div className="text-[11px] text-emerald-700/80">
              Dữ liệu đến <strong>{formatDateVn(screenerData?.latest_date)}</strong> · Bấm để cập nhật Live
            </div>
          </button>
          <p className="text-[10px] text-slate-400 leading-relaxed px-1">
            Phiên bản phân tích tham khảo, không thực hiện đặt lệnh giao dịch.
          </p>
        </div>
      </aside>

      {/* Mobile Compact Header (< lg) */}
      <header className="lg:hidden sticky top-0 z-20 bg-white/95 backdrop-blur border-b border-slate-200/80">
        <div className="px-4 h-14 flex items-center justify-between gap-2">
          <button onClick={() => handleSwitchTab('dashboard')} className="flex items-center gap-2 cursor-pointer">
            <div className="w-8 h-8 rounded-lg bg-emerald-600 text-white flex items-center justify-center">
              <Sparkles className="w-4 h-4" />
            </div>
            <span className="font-bold text-slate-900 text-sm">HappiiValue</span>
          </button>
          <div className="flex items-center gap-2">
            <button
              onClick={() => setSearchOpen(true)}
              className="p-2 rounded-lg bg-slate-100 text-slate-600 cursor-pointer"
              title="Tìm nhanh"
            >
              <Search className="w-4 h-4" />
            </button>
            <button
              onClick={() => setTrustOpen(true)}
              className="flex items-center gap-1 px-2.5 py-1.5 rounded-full bg-emerald-50 text-emerald-800 border border-emerald-200 text-xs font-medium cursor-pointer"
            >
              <ShieldCheck className="w-3.5 h-3.5 text-emerald-600" />
              {formatDateVn(screenerData?.latest_date)}
            </button>
          </div>
        </div>
        <div className="px-3 pb-2 flex gap-1 overflow-x-auto">
          {navItems.map((item) => {
            const Icon = item.icon
            const active = !fullDetailSymbol && tab === item.id
            return (
              <button
                key={item.id}
                onClick={() => handleSwitchTab(item.id)}
                className={`flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold whitespace-nowrap cursor-pointer ${
                  active ? 'bg-slate-900 text-white' : 'bg-slate-100 text-slate-600'
                }`}
              >
                <Icon className="w-3.5 h-3.5" />
                {item.label}
              </button>
            )
          })}
        </div>
      </header>

      {/* Main Content Area */}
      <div className="flex-1 lg:pl-64 flex flex-col min-w-0">
        <main className="flex-1 max-w-6xl w-full mx-auto px-4 sm:px-6 py-6">
          {fullDetailSymbol ? (
            <StockDetailView
              symbol={fullDetailSymbol}
              isWatched={watchlist.includes(fullDetailSymbol)}
              onToggleWatchlist={toggleWatchlist}
              onAddToPortfolio={addOrUpdateHolding}
              onBack={() => setFullDetailSymbol(null)}
            />
          ) : tab === 'dashboard' ? (
            <DashboardView
              refreshKey={refreshKey}
              onSelectStock={handleQuickOpenStock}
              onOpenTrust={() => setTrustOpen(true)}
              onGoDiscovery={() => handleSwitchTab('discovery')}
            />
          ) : tab === 'discovery' ? (
            <ScreenerView
              data={screenerData}
              loading={loading}
              watchlist={watchlist}
              onToggleWatchlist={toggleWatchlist}
              onSelectStock={handleQuickOpenStock}
              onOpenCompare={(syms) => setCompareSymbols(syms)}
              onOpenAddBank={() => setAddBankOpen(true)}
            />
          ) : tab === 'portfolio' ? (
            <PortfolioView
              holdings={holdings}
              availableSymbols={screenerData?.items || []}
              onSaveHoldings={saveHoldings}
              onSelectStock={handleQuickOpenStock}
            />
          ) : tab === 'watchlist' ? (
            <WatchlistView
              allItems={screenerData?.items || []}
              watchlist={watchlist}
              onToggleWatchlist={toggleWatchlist}
              onAddDefaults={addDefaultWatchlist}
              onSelectStock={handleQuickOpenStock}
            />
          ) : tab === 'ta_signals' ? (
            <TechnicalSignalsView availableSymbols={screenerData?.items || []} />
          ) : tab === 'methodology' ? (
            <MethodologyView />
          ) : (
            <BacktestView latestDate={screenerData?.latest_date} />
          )}
        </main>

        <footer className="border-t border-slate-200/70 py-3.5 px-4 text-center text-[11px] text-slate-400">
          HappiiValue · 18 Ngân hàng HOSE (DNSE &amp; Vietcap IQ) · Dữ liệu đến {formatDateVn(screenerData?.latest_date)} · Không thực hiện đặt lệnh giao dịch.
        </footer>
      </div>

      {/* Option A Slide-Over Quick Detail Drawer */}
      <QuickStockDrawer
        symbol={drawerSymbol}
        isWatched={drawerSymbol ? watchlist.includes(drawerSymbol) : false}
        onToggleWatchlist={toggleWatchlist}
        onAddToPortfolio={addOrUpdateHolding}
        onExpandFull={handleExpandFullStock}
        onClose={() => setDrawerSymbol(null)}
      />

      {/* Global Cmd+K Quick Search */}
      <QuickSearchModal
        open={searchOpen}
        items={screenerData?.items || []}
        onClose={() => setSearchOpen(false)}
        onSelectStock={handleQuickOpenStock}
      />

      {/* Data Trust & Live Sync Modal */}
      <DataTrustModal
        open={trustOpen}
        onClose={() => setTrustOpen(false)}
        onDataRefreshed={() => setRefreshKey((k) => k + 1)}
      />

      {/* Side-by-side Compare Modal */}
      <CompareModal
        symbols={compareSymbols}
        onClose={() => setCompareSymbols([])}
        onSelectStock={handleExpandFullStock}
      />

      {/* Add Custom Bank Modal */}
      <AddStockModal
        open={addBankOpen}
        existingSymbols={(screenerData?.items || []).map((x) => x.symbol)}
        onClose={() => setAddBankOpen(false)}
        onAdded={(newSym) => {
          setRefreshKey((k) => k + 1)
          setTimeout(() => {
            setAddBankOpen(false)
            setDrawerSymbol(newSym)
          }, 800)
        }}
      />
    </div>
  )
}
