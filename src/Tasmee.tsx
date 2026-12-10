// The recitation session as a layer over the reader (TASMEE-PLAN.md): a line at the top with the
// range and the count, the slip types and «إنهاء» in a glass pill at the bottom, and the pill that
// offers a draft left unfinished.
import type { CSSProperties } from 'react'
import { useState } from 'react'
import { Check, Ear, Eraser, EyeOff, FileText, Hand, Pencil, Trash2, Undo2, X } from 'lucide-react'
import { toArabicDigits } from './arabic'
import { FloatCard } from './colors'
import type { SlipLook, SlipSession, SlipType } from './slips'

const ar = toArabicDigits
export const rangeLabel = (r: { from: number; to: number }) => (r.from === r.to ? `البيت ${ar(r.from)}` : `${ar(r.from)}–${ar(r.to)}`)
export const slipsLabel = (n: number) => (n === 0 ? 'بلا أخطاء' : n === 1 ? 'خطأ واحد' : n === 2 ? 'خطآن' : n <= 10 ? `${ar(n)} أخطاء` : `${ar(n)} خطأً`)
const dot = (color: string) => ({ '--slip': color }) as CSSProperties

/** «تسميع · ١٠١–١٢٥ · ٣ أخطاء · محفوظ», with 🗑 to cancel the session (after asking) and × to leave it as a draft. */
export function TasmeeTop({ session, onLeave, onCancel }: { session: SlipSession; onLeave: () => void; onCancel: () => void }) {
  const self = session.kind === 'self'
  const [asking, setAsking] = useState(false)
  return (
    <>
    {asking && (
      <div className="tasmee-confirm-layer" onClick={() => setAsking(false)}>
        <div className="tasmee-confirm" role="alertdialog" aria-modal="true" aria-labelledby="tc-title" onClick={(e) => e.stopPropagation()}>
          <h2 id="tc-title">إلغاء الجلسة؟</h2>
          <p>
            {session.slips.length
              ? `ستُحذف الجلسة وما حُدِّد فيها (${slipsLabel(session.slips.length)})، ولن تظهر في السجل. لا يمكن التراجع عن ذلك.`
              : 'ستُحذف الجلسة ولن تظهر في السجل.'}
          </p>
          <div className="tasmee-confirm-actions">
            <button className="btn secondary" onClick={() => setAsking(false)} autoFocus>
              متابعة التسميع
            </button>
            <button
              className="btn danger"
              onClick={() => {
                setAsking(false)
                onCancel()
              }}
            >
              إلغاء الجلسة
            </button>
          </div>
        </div>
      </div>
    )}
    <div className="tasmee-top" role="status">
      {self ? <EyeOff size={16} aria-hidden="true" /> : <Ear size={16} aria-hidden="true" />}
      <span>
        {self ? 'تسميع ذاتي' : 'تسميع'} · {rangeLabel(session)}
      </span>
      <small>{slipsLabel(session.slips.length)}</small>
      <span className="saved">محفوظ</span>
      <button className="icon-btn" onClick={() => setAsking(true)} aria-label="إلغاء الجلسة" title="إلغاء الجلسة">
        <Trash2 size={16} />
      </button>
      <button className="icon-btn" onClick={onLeave} aria-label="الخروج وحفظه مسودة" title="الخروج وحفظه مسودة">
        <X size={16} />
      </button>
    </div>
    </>
  )
}

/** What a tap on a word does in a session: mark it with the active type, erase its mark, or (browse)
 *  nothing special, so the verse's own taps (audio, codes, explanation) work as in the reader. */
export type TasmeeTool = 'mark' | 'erase' | 'browse'

/** The slip types (the active one ringed), the eraser, browse, undo and «إنهاء». */
export function TasmeeBar(p: {
  types: SlipType[]
  active: string
  onActive: (id: string) => void
  tool: TasmeeTool
  onTool: (t: TasmeeTool) => void
  onEditTypes: () => void
  canUndo: boolean
  onUndo: () => void
  onFinish: () => void
}) {
  const browse = p.tool === 'browse'
  return (
    <div className={`tasmee-bar${browse ? ' browsing' : ''}`} role="toolbar" aria-label="التسميع">
      <button
        className={`icon-btn tasmee-browse${browse ? ' on' : ''}`}
        aria-pressed={browse}
        onClick={() => p.onTool(browse ? 'mark' : 'browse')}
        aria-label={browse ? 'العودة إلى تحديد الأخطاء' : 'تصفّح: الضغط على البيت يشغّل الصوت ويعرض الرموز والشرح'}
        title={browse ? 'العودة إلى تحديد الأخطاء' : 'تصفّح'}
      >
        <Hand size={20} />
      </button>
      <span className="tasmee-types" role="radiogroup" aria-label="نوع الخطأ">
        {p.types.map((t) => (
          <button
            key={t.id}
            role="radio"
            aria-checked={p.tool === 'mark' && p.active === t.id}
            className={`lis-type${p.tool === 'mark' && p.active === t.id ? ' on' : ''}`}
            style={dot(t.color)}
            onClick={() => {
              p.onActive(t.id)
              p.onTool('mark')
            }}
          >
            <i /> {t.name}
          </button>
        ))}
        <button role="radio" aria-checked={p.tool === 'erase'} className={`lis-type tasmee-erase${p.tool === 'erase' ? ' on' : ''}`} onClick={() => p.onTool(p.tool === 'erase' ? 'mark' : 'erase')}>
          <Eraser size={16} /> ممحاة
        </button>
        <button className="lis-type tasmee-edit" onClick={p.onEditTypes} aria-label="تعديل أنواع الأخطاء" title="تعديل أنواع الأخطاء">
          <Pencil size={15} />
        </button>
      </span>
      <button className="icon-btn" onClick={p.onUndo} disabled={!p.canUndo} aria-label="تراجع">
        <Undo2 size={20} />
      </button>
      <button className="btn" onClick={p.onFinish}>
        <Check size={17} /> إنهاء
      </button>
    </div>
  )
}

/** Asked before a new session while a draft waits: only one draft is kept at a time. */
export function DraftAsk(p: { session: SlipSession; onResume: () => void; onFinish: () => void; onDelete: () => void; onBack: () => void }) {
  const [deleting, setDeleting] = useState(false)
  return (
    <div className="tasmee-confirm-layer" onClick={p.onBack}>
      <div className="tasmee-confirm" role="alertdialog" aria-modal="true" aria-labelledby="da-title" onClick={(e) => e.stopPropagation()}>
        <h2 id="da-title">عندك مسودة تسميع</h2>
        <p>
          {p.session.kind === 'self' ? 'تسميع ذاتي' : 'تسميع'} · {rangeLabel(p.session)} · {slipsLabel(p.session.slips.length)}.
          {deleting ? ' ستُحذف المسودة وما حُدِّد فيها، ولا يمكن التراجع عن ذلك.' : ' أكمِلها، أو أنهِها وتُحفظ في السجل، أو احذفها، ثم تبدأ الجلسة الجديدة.'}
        </p>
        {deleting ? (
          <div className="tasmee-confirm-actions">
            <button className="btn secondary" onClick={() => setDeleting(false)} autoFocus>
              رجوع
            </button>
            <button className="btn danger" onClick={p.onDelete}>
              حذفها والبدء
            </button>
          </div>
        ) : (
          <div className="tasmee-confirm-actions stack">
            <button className="btn" onClick={p.onResume} autoFocus>
              متابعة المسودة
            </button>
            <button className="btn secondary" onClick={p.onFinish}>
              إنهاؤها والبدء
            </button>
            <button className="btn secondary danger-text" onClick={() => setDeleting(true)}>
              حذفها والبدء
            </button>
            <button className="btn secondary" onClick={p.onBack}>
              رجوع
            </button>
          </div>
        )}
      </div>
    </div>
  )
}

/** «مسودة تسميع · ١٠١–١٢٥ · متابعة · إنهاء», on opening the reader with a draft waiting. */
export function DraftPill(p: { session: SlipSession; onResume: () => void; onFinish: () => void; onHide: () => void }) {
  return (
    <div className="draft-pill" role="status">
      <FileText size={16} aria-hidden="true" />
      <span>
        مسودة تسميع · {rangeLabel(p.session)} · {slipsLabel(p.session.slips.length)}
      </span>
      <button onClick={p.onResume}>متابعة</button>
      <button onClick={p.onFinish}>إنهاء</button>
      <button className="x" onClick={p.onHide} aria-label="إخفاء">
        <X size={15} />
      </button>
    </div>
  )
}

const dateFmt = new Intl.DateTimeFormat('ar', { day: 'numeric', month: 'long' })

/** The card beside a slipped word in the reader: its type, its session, and «ضُبط» (learnt: no longer drawn). */
export function SlipCard(p: { word: string; look: SlipLook; session?: SlipSession; rect: DOMRect; onFixed: () => void; onClose: () => void }) {
  const { type, look } = p.look
  return (
    <FloatCard rect={p.rect} className="color-card slip-card" label="خطأ في التسميع" style={dot(type.color)} onClose={p.onClose}>
      <div className="cc-head">
        <span className="cc-word verse-text">{p.word}</span>
        <span className="cc-kind">
          <i className="slip-dot" /> {type.name}
          {look === 'again' ? ' · مكرر' : ''}
        </span>
      </div>
      {p.session && (
        <p className="cc-sub">
          {p.session.kind === 'self' ? 'تسميع ذاتي' : 'تسميع'} · {rangeLabel(p.session)} · {ar(dateFmt.format(new Date(p.session.id)))}
        </p>
      )}
      <button
        className="btn slip-fixed"
        onClick={() => {
          p.onFixed()
          p.onClose()
        }}
      >
        <Check size={17} /> ضُبط
      </button>
      <p className="cc-sub">تختفي العلامة من النص وتبقى في سجل الجلسة.</p>
    </FloatCard>
  )
}
