import React, { useEffect, useState } from 'react'
import { Cpu, CheckCircle2, Sparkles, ShieldCheck, Layers } from 'lucide-react'

export default function MethodologyView() {
  const [data, setData] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetch('/api/model/overview')
      .then((r) => r.json())
      .then((d) => setData(d))
      .finally(() => setLoading(false))
  }, [])

  if (loading || !data) {
    return (
      <div className="space-y-4 animate-pulse">
        <div className="h-28 bg-slate-200/70 rounded-2xl" />
        <div className="h-64 bg-slate-200/70 rounded-2xl" />
      </div>
    )
  }

  return (
    <div className="space-y-6">
      {/* Header Banner */}
      <div className="bg-white rounded-2xl border border-slate-200/80 p-5 sm:p-6 shadow-xs space-y-4">
        <div className="flex flex-wrap items-start justify-between gap-4">
          <div className="space-y-1 max-w-2xl">
            <div className="inline-flex items-center gap-1.5 text-xs font-semibold text-emerald-700 bg-emerald-50 px-2.5 py-1 rounded-full">
              <Cpu className="w-3.5 h-3.5" /> Minh bạch Phương pháp &amp; Thuật toán
            </div>
            <h1 className="text-xl font-bold text-slate-900">
              Mô hình Định giá &amp; Lý do Lựa chọn Thuật toán
            </h1>
            <p className="text-xs sm:text-sm text-slate-500 leading-relaxed">
              Thay vì là một "hộp đen", HappiiValue giải thích rõ cách hệ thống ước lượng Giá trị hợp lý, so sánh độ chính xác thực tế của 5 thuật toán và lý do chọn <strong>{data.selected_model}</strong>.
            </p>
          </div>

          <div className="grid grid-cols-2 gap-3 shrink-0">
            <div className="bg-emerald-50/80 border border-emerald-200/80 rounded-xl px-4 py-3 text-center">
              <div className="text-[11px] font-medium text-emerald-700">Độ khớp định giá</div>
              <div className="text-2xl font-bold text-emerald-700">{data.selected_accuracy_pct}%</div>
              <div className="text-[10px] text-emerald-600/80">Trên dữ liệu tương lai</div>
            </div>
            <div className="bg-slate-50 border border-slate-200/80 rounded-xl px-4 py-3 text-center">
              <div className="text-[11px] font-medium text-slate-500">Kiểm chứng 20 phiên</div>
              <div className="text-2xl font-bold text-slate-900">{data.live_20d_accuracy_pct}%</div>
              <div className="text-[10px] text-slate-400">Độ sát thực tế</div>
            </div>
          </div>
        </div>

        {/* 4-Step How We Use It */}
        <div className="pt-2 border-t border-slate-100">
          <h2 className="text-xs font-bold uppercase tracking-wide text-slate-500 mb-3 flex items-center gap-1.5">
            <Layers className="w-3.5 h-3.5 text-emerald-600" /> Cách HappiiValue sử dụng mô hình (Quy trình 4 bước)
          </h2>
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
            {data.steps.map((st, idx) => (
              <div key={idx} className="bg-slate-50 rounded-xl p-3.5 border border-slate-100 space-y-1">
                <div className="text-xs font-bold text-slate-900">{st.step}</div>
                <p className="text-xs text-slate-600 leading-relaxed">{st.desc}</p>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Accuracy Comparison (Clean Visual Bars Only) */}
      <div className="bg-white rounded-2xl border border-slate-200/80 p-5 sm:p-6 shadow-xs space-y-4">
        <div>
          <h2 className="font-bold text-slate-900 text-base">So sánh Độ chính xác giữa 5 Thuật toán</h2>
          <p className="text-xs text-slate-500 mt-0.5">
            Đánh giá công tâm trên giai đoạn kiểm thử tương lai (2025 – 2026, dữ liệu chưa từng thấy lúc huấn luyện).
          </p>
        </div>

        <div className="space-y-3.5">
          {data.models.map((m) => (
            <div
              key={m.name}
              className={`rounded-xl p-4 border transition ${
                m.selected
                  ? 'bg-emerald-50/60 border-emerald-300 ring-1 ring-emerald-500/20'
                  : 'bg-slate-50/70 border-slate-200/70'
              }`}
            >
              <div className="flex flex-wrap items-center justify-between gap-2 mb-2">
                <div className="flex flex-wrap items-center gap-2">
                  <span className="font-bold text-sm text-slate-900">{m.name}</span>
                  {m.selected && (
                    <span className="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-emerald-600 text-white">
                      <Sparkles className="w-3 h-3" /> Đang sử dụng chính
                    </span>
                  )}
                  <span className="text-xs text-slate-500">· {m.role}</span>
                </div>
                <div className="flex items-center gap-2">
                  <span
                    className={`px-2 py-0.5 rounded-md text-[11px] font-semibold ${
                      m.selected
                        ? 'bg-emerald-100 text-emerald-800'
                        : m.suitability.includes('Ít')
                          ? 'bg-rose-50 text-rose-700'
                          : 'bg-slate-200/70 text-slate-700'
                    }`}
                  >
                    {m.suitability}
                  </span>
                  <span className={`font-bold text-sm ${m.selected ? 'text-emerald-700' : 'text-slate-800'}`}>
                    {m.accuracy_pct}%
                  </span>
                </div>
              </div>

              {/* Clean Accuracy Bar */}
              <div className="h-2.5 bg-slate-200/80 rounded-full overflow-hidden mb-3">
                <div
                  className={`h-full rounded-full ${m.selected ? 'bg-emerald-600' : 'bg-slate-500'}`}
                  style={{ width: `${Math.min(m.accuracy_pct, 100)}%` }}
                />
              </div>

              {/* Plain-language knowledge & reason */}
              <div className="grid grid-cols-1 md:grid-cols-2 gap-2.5 text-xs text-slate-600">
                <div>
                  <strong className="text-slate-800">Hiểu đơn giản:</strong> {m.easy_explain}
                </div>
                <div>
                  <strong className="text-slate-800">{m.selected ? 'Lý do lựa chọn:' : 'Nhận xét độ phù hợp:'}</strong>{' '}
                  {m.why_or_not}
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Key Takeaways for Users */}
      <div className="bg-slate-900 text-white rounded-2xl p-5 space-y-2.5">
        <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-wide text-emerald-400">
          <ShieldCheck className="w-4 h-4" /> Vì sao sự kết hợp này an toàn cho nhà đầu tư?
        </div>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-3 text-xs text-slate-200">
          <div className="flex items-start gap-2">
            <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0 mt-0.5" />
            <span><strong>Không bị chặn trần khi ngân hàng tăng trưởng:</strong> Ridge (L2) ngoại suy mượt khi EPS &amp; BVPS lập đỉnh mới.</span>
          </div>
          <div className="flex items-start gap-2">
            <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0 mt-0.5" />
            <span><strong>Không giấu sự bất định:</strong> Kết hợp Random Forest tạo Vùng giá hợp lý thay vì chỉ đưa 1 con số tuyệt đối.</span>
          </div>
          <div className="flex items-start gap-2">
            <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0 mt-0.5" />
            <span><strong>Chuyên sâu 1 ngành duy nhất:</strong> Chỉ áp dụng cho ngành Ngân hàng (có NIM, CIR, ROE đặc thù) để tránh sai lệch định giá.</span>
          </div>
        </div>
      </div>
    </div>
  )
}
