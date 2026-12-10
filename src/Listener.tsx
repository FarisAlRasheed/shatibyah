import { useMemo, useState, type CSSProperties } from 'react'
import { Check, ChevronDown, ChevronLeft, Ear, Hand, Plus, Repeat, Share2, Trash2 } from 'lucide-react'
import { toArabicDigits, toLatinDigits } from './arabic'
import { sectionOf, verseRange } from './data'
import {
  SLIP_PALETTE,
  againCount,
  fixedCount,
  countByType,
  isDraft,
  newTypeId,
  slipKey,
  slipVerses,
  typeOf,
  words,
  type SessionKind,
  type Slip,
  type SlipLog,
  type SlipSession,
  type SlipType,
} from './slips'
import { slipsLabel } from './Tasmee'
import { plural, VERSES } from './sheets'
import type { SetState } from './sheets'
import type { Edition, Range, Verse } from './types'
import './listener.css'

const ar = toArabicDigits
const dateFmt = new Intl.DateTimeFormat('ar', { day: 'numeric', month: 'long', hour: 'numeric', minute: '2-digit' })
const when = (at: number) => ar(dateFmt.format(new Date(at)))
const rangeLabel = (r: Range) => (r.from === r.to ? `البيت ${ar(r.from)}` : `الأبيات ${ar(r.from)}–${ar(r.to)}`)
const versesWord = (n: number) => plural(n, VERSES)
const sessionsLabel = (n: number) =>
  n === 1 ? 'جلسة واحدة محفوظة' : n === 2 ? 'جلستان محفوظتان' : n % 100 >= 3 && n % 100 <= 10 ? `${ar(n)} جلسات محفوظة` : `${ar(n)} جلسةً محفوظةً`
const dot = (color: string) => ({ '--slip': color }) as CSSProperties

/** The row in الحفظ (inside the «الاختبار والتسميع» group). */
export function ListenerCard({ sessions, drafts, onOpen }: { sessions: number; drafts: number; onOpen: () => void }) {
  return (
        <button className="check-row" onClick={onOpen}>
          <Ear size={20} className="lis-icon" />
          <span className="list-main">
            التسميع
            <small className="muted">
              على مستمع أو ذاتيًّا، وتُحدَّد الأخطاء على النص{sessions > 0 ? ` · ${sessionsLabel(sessions)}` : ''}
              {drafts > 0 ? ` · ${drafts === 1 ? 'مسودة واحدة' : `${ar(drafts)} مسودات`}` : ''}
            </small>
          </span>
          <ChevronLeft size={18} className="chev" />
        </button>
  )
}

/** One verse of a report; a slipped word carries its slip type's colour (two lines under a repeated slip). */
function SlipVerse(p: { v: Verse; marks: Map<string, { t: SlipType; again: boolean; fixed: boolean }> }) {
  const half = (h: 'a' | 'b') => (
    <span className={`lis-half ${h}`}>
      {words(p.v[h]).map((word, w) => {
        const m = p.marks.get(slipKey({ n: p.v.n, h, w }))
        return (
          <span key={w} className={`lis-word${m ? ' slip' : ''}${m?.again ? ' again' : ''}${m?.fixed ? ' fixed' : ''}`} style={m && dot(m.t.color)} title={m ? `${m.t.name}${m.again ? ' · مكرر' : ''}${m.fixed ? ' · ضُبط' : ''}` : undefined}>
            {word}
          </span>
        )
      })}
    </span>
  )
  return (
    <div className="lis-verse">
      <span className="lis-num">{ar(p.v.n)}</span>
      <div className="lis-text verse-text">
        {half('a')}
        {half('b')}
      </div>
    </div>
  )
}

const marksOf = (slips: Slip[], types: SlipType[]) => new Map(slips.map((s) => [slipKey(s), { t: typeOf(types, s.t), again: !!s.again, fixed: !!s.fixed }]))

/** The report as plain text, to send to the one who recited (WhatsApp, messages…). */
export function reportText(s: { id: number; from: number; to: number; slips: Slip[] }, edition: Edition, types: SlipType[]): string {
  const slipped = slipVerses(s as SlipSession)
  const total = s.to - s.from + 1
  const lines = [`تقرير التسميع · ${rangeLabel(s)}`, when(s.id)]
  lines.push(
    s.slips.length === 0
      ? `${slipsLabel(0)} في ${versesWord(total)}`
      : `${slipsLabel(s.slips.length)} في ${slipped.length === 2 ? 'بيتين' : versesWord(slipped.length)} من أصل ${ar(total)}`,
  )
  const counts = [...countByType(s.slips)].map(([id, n]) => `${typeOf(types, id).name} ${ar(n)}`)
  const again = againCount(s.slips)
  if (again) counts.push(`مكرر ${ar(again)}`)
  if (counts.length) lines.push(counts.join(' · '))
  for (const n of slipped) {
    const v = edition.verses.find((x) => x.n === n)
    if (!v) continue
    const ws = s.slips
      .filter((x) => x.n === n)
      .sort((x, y) => (x.h === y.h ? x.w - y.w : x.h === 'a' ? -1 : 1))
      .map((x) => `«${words(v[x.h])[x.w] ?? ''}» (${typeOf(types, x.t).name}${x.again ? '، مكرر' : ''})`)
    lines.push('', `البيت ${ar(n)}: ${v.a} … ${v.b}`, ws.join('، '))
  }
  return lines.join('\n')
}

/** Send text with the system share sheet; where there is none, copy it. Resolves true when copied. */
export async function shareText(text: string): Promise<boolean> {
  if (navigator.share) {
    try {
      await navigator.share({ text })
      return false
    } catch (e) {
      if ((e as Error).name === 'AbortError') return false
    }
  }
  await navigator.clipboard.writeText(text)
  return true
}

/** «مشاركة», which says «نُسخ» for a moment when the text was copied instead. */
export function ShareButton({ text, className = 'btn secondary' }: { text: () => string; className?: string }) {
  const [copied, setCopied] = useState(false)
  return (
    <button
      className={className}
      onClick={async () => {
        if (await shareText(text()).catch(() => false)) {
          setCopied(true)
          window.setTimeout(() => setCopied(false), 1800)
        }
      }}
    >
      {copied ? <Check size={18} /> : <Share2 size={18} />} {copied ? 'نُسخ' : 'مشاركة'}
    </button>
  )
}

type Stage = { at: 'setup' } | { at: 'report'; id: number; fresh: boolean }

export default function Listener(p: {
  edition: Edition
  types: SlipType[]
  log: SlipLog
  setLog: SetState<SlipLog>
  /** The verse the reader is on: its باب is the range offered first. */
  at: number
  /** Today's wird, when a plan has one due. */
  wird: Range | null
  hasAudio: boolean
  /** Open on this session's report (just finished, from the reader). */
  report?: number | null
  /** A range chosen beforehand (from the text), and the kind of session. */
  range?: Range | null
  kind?: SessionKind
  /** Start a session in the reader on this range. */
  onStart: (r: Range, kind: SessionKind) => void
  /** Choose the range by tapping verses in the reader instead. */
  onPickText: (kind: SessionKind) => void
  /** Carry on with a draft in the reader. */
  onResume: (id: number) => void
  /** Repeat these verses in the reader. */
  onRepeat: (verses: number[]) => void
  onClose: () => void
}) {
  const { edition, types } = p
  const all = verseRange(edition)
  const here = sectionOf(edition, p.at)
  const [stage, setStage] = useState<Stage>(p.report != null ? { at: 'report', id: p.report, fresh: true } : { at: 'setup' })
  const first = p.range ?? p.wird
  const [from, setFrom] = useState(String(first?.from ?? here?.start ?? all.from))
  const [to, setTo] = useState(String(first?.to ?? here?.end ?? all.to))
  const [kind, setKind] = useState<SessionKind>(p.kind ?? 'listener')
  const [confirmDelete, setConfirmDelete] = useState<number | null>(null)

  const num = (s: string) => parseInt(toLatinDigits(s).replace(/\D/g, ''), 10)
  const a = num(from), b = num(to)
  const valid = a >= all.from && b <= all.to && a <= b
  const sessions = useMemo(() => p.log.sessions.filter((s) => s.editionId === edition.id).sort((x, y) => y.id - x.id), [p.log, edition.id])

  const begin = () => valid && p.onStart({ from: a, to: b }, kind)
  const remove = (id: number) => {
    p.setLog((l) => ({ sessions: l.sessions.filter((s) => s.id !== id) }))
    setConfirmDelete(null)
    setStage({ at: 'setup' })
  }

  // ---- The report of one session ----
  const shownSession = stage.at === 'report' ? sessions.find((s) => s.id === stage.id) : undefined
  if (stage.at === 'report' && shownSession) {
    const s = shownSession
    const marks = marksOf(s.slips, types)
    const counts = countByType(s.slips)
    const again = againCount(s.slips)
    const fixed = fixedCount(s.slips)
    const slipped = slipVerses(s)
    const verses = edition.verses.filter((v) => slipped.includes(v.n))
    const total = s.to - s.from + 1
    return (
      <div className="listener" role="dialog" aria-label="تقرير التسميع">
        <header className="lis-top">
          <button className="icon-btn" onClick={() => (stage.fresh ? p.onClose() : setStage({ at: 'setup' }))} aria-label="إغلاق">
            <ChevronDown size={26} />
          </button>
          <span className="lis-title">
            تقرير التسميع
            <small>
              {rangeLabel(s)} · {when(s.id)}
            </small>
          </span>
          <button className="icon-btn" onClick={() => setConfirmDelete(s.id)} aria-label="حذف الجلسة">
            <Trash2 size={20} />
          </button>
        </header>
        <div className="lis-body">
          {confirmDelete === s.id && (
            <div className="lis-confirm">
              <span>حذف هذه الجلسة وعلاماتها من النص؟</span>
              <button className="btn danger" onClick={() => remove(s.id)}>
                حذف
              </button>
              <button className="btn secondary" onClick={() => setConfirmDelete(null)}>
                إلغاء
              </button>
            </div>
          )}
          <div className="lis-summary">
            <strong>{slipsLabel(s.slips.length)}</strong>
            <span>
              {slipped.length === 0 ? `${versesWord(total)} دون خطأ` : `في ${slipped.length === 2 ? 'بيتين' : versesWord(slipped.length)} من أصل ${ar(total)}`}
            </span>
          </div>
          {counts.size > 0 && (
            <ul className="lis-counts">
              {fixed > 0 && (
                <li className="fixed">
                  ضُبط <b>{ar(fixed)}</b>
                </li>
              )}
              {again > 0 && (
                <li className="again">
                  مكرر <b>{ar(again)}</b>
                </li>
              )}
              {[...counts].map(([id, n]) => {
                const t = typeOf(types, id)
                return (
                  <li key={id} style={dot(t.color)}>
                    <i /> {t.name} <b>{ar(n)}</b>
                  </li>
                )
              })}
            </ul>
          )}
          {verses.map((v) => (
            <SlipVerse key={v.n} v={v} marks={marks} />
          ))}
        </div>
        <footer className="lis-actions">
          {slipped.length > 0 && p.hasAudio && (
            <button className="btn" onClick={() => p.onRepeat(slipped)}>
              <Repeat size={18} /> تكرار أبيات الأخطاء
            </button>
          )}
          <ShareButton text={() => reportText(s, edition, types)} />
          <button className="btn secondary" onClick={() => (stage.fresh ? p.onClose() : setStage({ at: 'setup' }))}>
            تم
          </button>
        </footer>
      </div>
    )
  }

  // ---- Setup: the range, then the earlier sessions ----
  const setRange = (r: Range) => {
    setFrom(String(r.from))
    setTo(String(r.to))
  }
  const field = (label: string, value: string, set: (v: string) => void) => (
    <label className="lis-field">
      <span>{label}</span>
      <input type="text" inputMode="numeric" value={ar(value)} onChange={(e) => set(toLatinDigits(e.target.value).replace(/\D/g, '').slice(0, 4))} onFocus={(e) => e.target.select()} />
    </label>
  )
  const sectionId = edition.sections.find((s) => s.start === a && s.end === b)?.id ?? ''
  return (
    <div className="listener" role="dialog" aria-label="التسميع على مستمع">
      <header className="lis-top">
        <button className="icon-btn" onClick={p.onClose} aria-label="إغلاق">
          <ChevronDown size={26} />
        </button>
        <span className="lis-title">التسميع</span>
        <span className="lis-spacer" />
      </header>
      <div className="lis-body">
        <div className="group lis-kind" role="radiogroup" aria-label="نوع التسميع">
          <button role="radio" aria-checked={kind === 'listener'} className={kind === 'listener' ? 'on' : ''} onClick={() => setKind('listener')}>
            مع مستمع
            <small>يمسك المستمع الجهاز ويلمس الأخطاء</small>
          </button>
          <button role="radio" aria-checked={kind === 'self'} className={kind === 'self' ? 'on' : ''} onClick={() => setKind('self')}>
            التسميع الذاتي
            <small>تُخفى الأبيات، تُسمِّع ثم تكشف وتحدِّد</small>
          </button>
        </div>
        <h2 className="group-title">الأبيات</h2>
        <div className="group">
          <button className="check-row" onClick={() => p.onPickText(kind)}>
            <Hand size={18} className="lis-icon" />
            <span className="list-main">اختيار من النص</span>
            <small className="muted">المس أول بيت ثم آخر بيت</small>
          </button>
          <div className="lis-range">
            {field('من البيت', from, setFrom)}
            {field('إلى البيت', to, setTo)}
          </div>
          <label className="field-row">
            <span>الباب</span>
            <select
              value={sectionId}
              onChange={(e) => {
                const s = edition.sections.find((x) => x.id === +e.target.value)
                if (s) setRange({ from: s.start, to: s.end })
              }}
            >
              <option value="">—</option>
              {edition.sections.map((s) => (
                <option key={s.id} value={s.id}>
                  {s.title}
                </option>
              ))}
            </select>
          </label>
          {p.wird && (
            <button className="check-row" onClick={() => setRange(p.wird!)}>
              <span className="list-main">ورد اليوم</span>
              <small>{rangeLabel(p.wird)}</small>
            </button>
          )}
        </div>
        {!valid && (
          <p className="err lis-hint">
            اختر أبياتًا بين {ar(all.from)} و{ar(all.to)}، والبداية قبل النهاية.
          </p>
        )}
        <button className="btn wide" disabled={!valid} onClick={begin}>
          ابدأ التسميع{valid ? ` · ${versesWord(b - a + 1)}` : ''}
        </button>

        {sessions.length > 0 && (
          <>
            <h2 className="group-title">الجلسات السابقة</h2>
            <ul className="group list">
              {sessions.map((s) => (
                <li key={s.id}>
                  <button className="check-row" onClick={() => (isDraft(s) ? p.onResume(s.id) : setStage({ at: 'report', id: s.id, fresh: false }))}>
                    <span className="list-main">
                      {rangeLabel(s)}
                      <small className="muted">
                        {isDraft(s) ? 'مسودة · متابعة · ' : ''}
                        {s.kind === 'self' ? 'ذاتي · ' : ''}
                        {when(s.id)}
                      </small>
                    </span>
                    <small className={s.slips.length ? 'lis-bad' : 'lis-good'}>{slipsLabel(s.slips.length)}</small>
                    <ChevronLeft size={18} className="chev" />
                  </button>
                </li>
              ))}
            </ul>
          </>
        )}
      </div>
    </div>
  )
}

/** الإعدادات ← التسميع: marks in the reader, and the user's own slip types (name and colour). */
export function ListenerSettings(p: {
  types: SlipType[]
  setTypes: (list: SlipType[]) => void
  showMarks: boolean
  setShowMarks: (on: boolean) => void
  /** Sessions whose marks are drawn in the reader now. */
  marked: number
  onClearMarks: () => void
}) {
  const { types } = p
  return (
    <>
      <h2 className="group-title">التسميع</h2>
      <div className="group">
        <label className="field-row">
          <span className="list-main">
            إظهار أخطاء التسميع في النص
            <small className="muted">تبقى الكلمات التي أخطأت فيها ملوّنة في صفحة القراءة</small>
          </span>
          <input type="checkbox" className="switch" checked={p.showMarks} onChange={(e) => p.setShowMarks(e.target.checked)} />
        </label>
        {p.marked > 0 && (
          <button className="check-row lis-clear" onClick={p.onClearMarks}>
            <span className="list-main">
              مسح علامات الأخطاء من النص
              <small className="muted">تبقى الجلسات وتقاريرها محفوظة في الحفظ</small>
            </span>
          </button>
        )}
      </div>
      <h2 className="group-title">أنواع الأخطاء</h2>
      <SlipTypesEditor types={types} setTypes={p.setTypes} />
    </>
  )
}

/** The slip types: colour, name, delete, and «إضافة نوع» (in الإعدادات and from the session bar). */
export function SlipTypesEditor(p: { types: SlipType[]; setTypes: (list: SlipType[]) => void }) {
  const { types } = p
  const edit = (id: string, patch: Partial<SlipType>) => p.setTypes(types.map((t) => (t.id === id ? { ...t, ...patch } : t)))
  const add = () => {
    const color = SLIP_PALETTE.find((c) => !types.some((t) => t.color.toLowerCase() === c)) ?? SLIP_PALETTE[types.length % SLIP_PALETTE.length]
    p.setTypes([...types, { id: newTypeId(types), name: 'نوع جديد', color }])
  }
  return (
      <div className="group">
        {types.map((t) => (
          <div key={t.id} className="lis-type-row">
            <input type="color" value={t.color} aria-label={`لون «${t.name}»`} onChange={(e) => edit(t.id, { color: e.target.value })} />
            <input type="text" value={t.name} maxLength={24} aria-label="اسم النوع" onChange={(e) => edit(t.id, { name: e.target.value })} />
            <button className="icon-btn" aria-label={`حذف «${t.name}»`} disabled={types.length <= 1} onClick={() => p.setTypes(types.filter((x) => x.id !== t.id))}>
              <Trash2 size={18} />
            </button>
          </div>
        ))}
        <button className="check-row" onClick={add} disabled={types.length >= 8}>
          <Plus size={18} className="lis-icon" />
          <span className="list-main">إضافة نوع</span>
        </button>
      </div>
  )
}
