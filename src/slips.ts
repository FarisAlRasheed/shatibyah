// Listener mode (التسميع على مستمع): slip types, sessions, and the marks they leave on the text.
// A slip points at one word: verse, half-line, and the word's index among the half's words (split on spaces).

export interface SlipType {
  id: string
  name: string
  /** Any CSS colour; the editor stores #rrggbb. */
  color: string
}

export interface Slip {
  n: number
  h: 'a' | 'b'
  /** Word index inside the half-line. */
  w: number
  /** SlipType id. */
  t: string
  /** The word was already marked by an earlier session: a repeated slip (double underline). */
  again?: true
  /** When the reciter marked the word «ضُبط» (learnt): it stays in the session's history but is no longer drawn. */
  fixed?: number
}

export interface SlipSession {
  /** When the session started (ms since epoch); also its id. */
  id: number
  editionId: string
  from: number
  to: number
  slips: Slip[]
  /** Its marks are drawn in the reader («مسح العلامات» turns this off, the session stays in the history). */
  shown: boolean
  /** With a listener holding the device (text shown), or the reciter alone (verses hidden until tapped). Absent = listener. */
  kind?: SessionKind
  /** A draft is saved but not finished yet; absent = done (sessions from before drafts). */
  status?: 'draft' | 'done'
  /** Last change (ms since epoch). */
  touched?: number
}

export type SessionKind = 'listener' | 'self'
export const isDraft = (s: SlipSession) => s.status === 'draft'
/** A session left this long without a mark is not carried on by itself: it waits as a draft. */
export const IDLE_MS = 30 * 60 * 1000

export interface SlipTypesStore {
  list: SlipType[]
}
export interface SlipLog {
  sessions: SlipSession[]
}

export const DEFAULT_SLIP_TYPES: SlipType[] = [
  { id: 'letter', name: 'خطأ حرفي', color: '#d64545' },
  { id: 'vowel', name: 'خطأ تشكيل', color: '#e0a800' },
  { id: 'stop', name: 'توقّف', color: '#3b82c4' },
]
/** Colours offered in turn when the user adds a type. */
export const SLIP_PALETTE = ['#d64545', '#e0a800', '#3b82c4', '#3f9d6b', '#8e5bc0', '#e07b39', '#d1509b', '#5f6b7a']
/** Drawn for a slip whose type the user deleted since. */
export const GONE_TYPE: SlipType = { id: '', name: 'نوع محذوف', color: '#8a8780' }

export const slipKey = (s: Pick<Slip, 'n' | 'h' | 'w'>) => `${s.n}:${s.h}:${s.w}`
export const words = (text: string) => text.match(/\S+/g) ?? []

export const typeOf = (types: SlipType[], id: string) => types.find((t) => t.id === id) ?? GONE_TYPE

/** Tap on a word: mark it with the active type, change its type, or (same type again) clear it.
 *  `again`: the word carries a mark from an earlier session, so this is a repeated slip. */
export function toggleSlip(slips: Slip[], at: Pick<Slip, 'n' | 'h' | 'w'>, type: string, again = false): Slip[] {
  const key = slipKey(at)
  const cur = slips.find((s) => slipKey(s) === key)
  const rest = slips.filter((s) => slipKey(s) !== key)
  return cur?.t === type ? rest : [...rest, again ? { ...at, t: type, again: true } : { ...at, t: type }]
}

/** Repeated slips in a session. */
export const againCount = (slips: Slip[]) => slips.filter((s) => s.again).length

/** Verses of a session that have a slip, in order. */
export const slipVerses = (s: SlipSession) => [...new Set(s.slips.map((x) => x.n))].sort((a, b) => a - b)

/** Slips per type id. */
export function countByType(slips: Slip[]): Map<string, number> {
  const out = new Map<string, number>()
  for (const s of slips) out.set(s.t, (out.get(s.t) ?? 0) + 1)
  return out
}

/** How a slipped word is drawn: this session's mark, an earlier session's (faded), or a repeated slip. */
export interface SlipLook {
  type: SlipType
  look: 'now' | 'old' | 'again'
  /** The session the mark comes from. */
  sid: number
}

/** Word index → how it is marked, for each half of a verse. */
export interface VerseSlips {
  a?: Map<number, SlipLook>
  b?: Map<number, SlipLook>
}

const put = (out: Map<number, VerseSlips>, slip: Slip, mark: SlipLook) => {
  const v = { ...out.get(slip.n) }
  v[slip.h] = new Map(v[slip.h]).set(slip.w, mark)
  out.set(slip.n, v)
}

/**
 * The marks the reader draws. Finished sessions are applied oldest first, and a session wipes the
 * earlier marks of every verse it covers: reciting a verse again replaces what was marked on it before.
 * While a session runs (`live`), those marks are drawn faded and the live session's own on top.
 */
export function readerMarks(log: SlipSession[], types: SlipType[], editionId: string, live?: SlipSession | null, withFixed = false): Map<number, VerseSlips> {
  const out = new Map<number, VerseSlips>()
  const sessions = log.filter((s) => s.shown && !isDraft(s) && s.editionId === editionId && s.id !== live?.id).sort((x, y) => x.id - y.id)
  for (const s of sessions) {
    for (const n of out.keys()) if (n >= s.from && n <= s.to) out.delete(n)
    for (const slip of s.slips) if (withFixed || !slip.fixed) put(out, slip, { type: typeOf(types, slip.t), look: live ? 'old' : slip.again ? 'again' : 'now', sid: s.id })
  }
  if (live) for (const slip of live.slips) put(out, slip, { type: typeOf(types, slip.t), look: slip.again ? 'again' : 'now', sid: live.id })
  return out
}

/** Whether the word carries a mark from a finished session, even one marked «ضُبط» since (a slip on it now is a repeated one). */
export function markedBefore(log: SlipSession[], editionId: string, liveId: number, at: Pick<Slip, 'n' | 'h' | 'w'>) {
  return readerMarks(log.filter((s) => s.id !== liveId), [], editionId, null, true).get(at.n)?.[at.h]?.has(at.w) ?? false
}

/** Mark one word of a session «ضُبط». */
export const fixSlip = (log: SlipLog, sid: number, at: Pick<Slip, 'n' | 'h' | 'w'>): SlipLog => ({
  sessions: log.sessions.map((s) =>
    s.id !== sid ? s : { ...s, slips: s.slips.map((x) => (slipKey(x) === slipKey(at) ? { ...x, fixed: Date.now() } : x)) },
  ),
})
export const fixedCount = (slips: Slip[]) => slips.filter((s) => s.fixed).length

export function newTypeId(types: SlipType[]) {
  let i = types.length + 1
  while (types.some((t) => t.id === `t${i}`)) i++
  return `t${i}`
}

const sameHalf = (x?: Map<number, SlipLook>, y?: Map<number, SlipLook>) =>
  x === y || (!!x && !!y && x.size === y.size && [...x].every(([w, m]) => { const o = y.get(w); return !!o && o.look === m.look && o.type === m.type && o.sid === m.sid }))

/** `next`, with each verse's entry taken from `prev` when nothing in it changed, so only the verse
 *  that was tapped draws again. */
export function keepSame(prev: Map<number, VerseSlips> | null, next: Map<number, VerseSlips>): Map<number, VerseSlips> {
  if (!prev) return next
  for (const [n, v] of next) {
    const o = prev.get(n)
    if (o && sameHalf(o.a, v.a) && sameHalf(o.b, v.b)) next.set(n, o)
  }
  return next
}
