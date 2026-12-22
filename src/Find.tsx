// Search inside the reader's top bar: the page stays on screen, results drop down under the
// bar, and after choosing one the bar steps through the matches like find-in-page.
import { useDeferredValue, useEffect, useMemo, useRef, useState } from 'react'
import { ChevronDown, ChevronUp, Hash, Search, SearchX, X } from 'lucide-react'
import { normalize, toArabicDigits, toLatinDigits } from './arabic'
import { verseRange } from './data'
import type { HitLookup, VerseHits } from './Reader'
import { Empty, MarkedText, VerseHit } from './screens'
import { fold, matchRanges, matches, queryPattern } from './search'
import { plural, VERSES, VersePreview } from './sheets'
import type { Edition, Section } from './types'

export interface FindState {
  q: string
  /** The results list is showing (it closes once a result is chosen; the bar stays). */
  list: boolean
  /** Position in `verses` of the match last jumped to, or -1. */
  at: number
}

export interface FindResults {
  re: RegExp | null
  /** A verse number typed as the query, when it exists in this edition. */
  verse: number | null
  /** The query is a number with no such verse. */
  badNumber: number | null
  sections: Section[]
  verses: number[]
  /** Where to mark the matches in the reader. */
  hits: HitLookup | null
}

/**
 * Where a query's matches sit in one verse, worked out only when the reader draws that verse
 * (and then kept), so a query that matches hundreds of verses costs nothing for those off screen.
 */
function lazyHits(re: RegExp, byNumber: Map<number, { a: string; b: string }>): HitLookup {
  const done = new Map<number, VerseHits | undefined>()
  return {
    get(n) {
      if (done.has(n)) return done.get(n)
      const v = byNumber.get(n)
      let out: VerseHits | undefined
      if (v) {
        // Matched on both halves as one line, so a phrase across the two halves is found too.
        const cut = v.a.length
        const a: [number, number][] = []
        const b: [number, number][] = []
        for (const [s, e] of matchRanges(re, `${v.a} ${v.b}`)) {
          if (s < cut) a.push([s, Math.min(e, cut)])
          if (e > cut + 1) b.push([Math.max(0, s - cut - 1), e - cut - 1])
        }
        out = { a, b }
      }
      done.set(n, out)
      return out
    },
  }
}

/**
 * Everything the query matches. Matching ignores diacritics (search.ts).
 * The search over all verses follows the typing a step behind (`useDeferredValue`), so on a slow
 * phone each letter shows at once and the results catch up; a typed verse number is read from
 * the live text, so Enter right after typing it always goes to that verse.
 */
export function useFind(edition: Edition | null, q: string): FindResults {
  const index = useMemo(() => edition?.verses.map((v) => ({ v, text: fold(`${v.a} ${v.b}`).text })) ?? [], [edition])
  const matched = useMemo(() => {
    const m = new Map<number, { a: string; b: string }>()
    for (const v of edition?.verses ?? []) m.set(v.n, v)
    return m
  }, [edition])
  const later = useDeferredValue(q)
  const numbers = useMemo(() => {
    if (!edition) return { verse: null, badNumber: null, isNumber: false }
    const query = normalize(toLatinDigits(q))
    const num = /^\d+$/.test(query) ? +query : null
    const all = verseRange(edition)
    const exists = num != null && num >= all.from && num <= all.to
    return { verse: exists ? num : null, badNumber: num != null && !exists ? num : null, isNumber: num != null }
  }, [edition, q])
  const found = useMemo(() => {
    const none = { re: null, sections: [] as Section[], verses: [] as number[], hits: null }
    if (!edition) return none
    const re = /^\d+$/.test(normalize(toLatinDigits(later))) ? null : queryPattern(later)
    if (!re) return none
    const verses = index.filter((x) => {
      re.lastIndex = 0
      return re.test(x.text)
    })
    // One letter matches nearly every verse: list them, but don't paint the whole page.
    const hits = fold(later).text.length >= 2 ? lazyHits(re, matched) : null
    return { re, sections: edition.sections.filter((s) => matches(re, s.title)), verses: verses.map((x) => x.v.n), hits }
  }, [edition, index, matched, later])
  // While the live text is a number, the deferred search of an older text must not show.
  return numbers.isNumber
    ? { re: null, verse: numbers.verse, badNumber: numbers.badNumber, sections: [], verses: [], hits: null }
    : { ...found, verse: null, badNumber: null }
}

/** The search field that takes the title's place in the top bar. */
export function FindBar(p: {
  find: FindState
  results: FindResults
  onChange: (q: string) => void
  onStep: (d: 1 | -1) => void
  /** Enter: jump to the typed verse number or to the next match. */
  onEnter: () => void
  onFocus: () => void
  onClose: () => void
}) {
  const input = useRef<HTMLInputElement>(null)
  useEffect(() => input.current?.focus(), [])
  const n = p.results.verses.length
  return (
    <div className="find-bar" role="search">
      <label className="search-box">
        <Search size={18} />
        <input
          ref={input}
          type="search"
          enterKeyHint="search"
          placeholder="كلمة، أو رقم بيت، أو اسم باب"
          value={p.find.q}
          onChange={(e) => p.onChange(e.target.value)}
          onFocus={p.onFocus}
          onKeyDown={(e) => {
            if (e.key === 'Enter') {
              e.preventDefault()
              if (e.shiftKey) p.onStep(-1)
              else p.onEnter()
            } else if (e.key === 'Escape') p.onClose()
          }}
        />
        {n > 0 && (
          <span className="find-count" aria-live="polite">
            {p.find.at >= 0 ? `${toArabicDigits(p.find.at + 1)} من ${toArabicDigits(n)}` : toArabicDigits(n)}
          </span>
        )}
      </label>
      <button className="icon-btn" onClick={() => p.onStep(-1)} disabled={!n} aria-label="النتيجة السابقة">
        <ChevronUp size={21} />
      </button>
      <button className="icon-btn" onClick={() => p.onStep(1)} disabled={!n} aria-label="النتيجة التالية">
        <ChevronDown size={21} />
      </button>
      <button className="icon-btn" onClick={p.onClose} aria-label="إغلاق البحث">
        <X size={21} />
      </button>
    </div>
  )
}

const LIST_MAX = 100
const PAGE = 25 // rows drawn at first; more are added as the list is scrolled

/** The results under the bar. */
export function FindList(p: { edition: Edition; find: FindState; results: FindResults; onJump: (n: number, at: number) => void; onDismiss: () => void }) {
  const { re, verse, badNumber, sections, verses } = p.results
  const byNumber = useMemo(() => new Map(p.edition.verses.map((v) => [v.n, v])), [p.edition])
  const query = p.find.q.trim()
  // Draw the rows a page at a time: a long list drawn in one go froze slow phones while typing.
  const [shown, setShown] = useState(PAGE)
  useEffect(() => setShown(PAGE), [verses])
  const more = useRef<HTMLDivElement>(null)
  const limit = Math.min(LIST_MAX, verses.length)
  useEffect(() => {
    const el = more.current
    if (!el || shown >= limit) return
    const io = new IntersectionObserver((e) => e.some((x) => x.isIntersecting) && setShown((k) => k + PAGE), { rootMargin: '400px' })
    io.observe(el)
    return () => io.disconnect()
  }, [shown, limit])
  return (
    <div className="find-layer" onClick={p.onDismiss}>
      <div className="find-list" onClick={(e) => e.stopPropagation()}>
        {verse != null && (
          <button className="result" onClick={() => p.onJump(verse, -1)}>
            <VersePreview edition={p.edition} n={verse} />
          </button>
        )}
        {badNumber != null && (
          <Empty icon={<Hash size={26} />}>
            البيت {toArabicDigits(badNumber)} غير موجود في هذه النسخة{p.edition.partial ? ' التجريبية' : ''}.
          </Empty>
        )}
        {sections.length > 0 && <h2 className="group-title">الأبواب</h2>}
        {sections.map((s) => (
          <button key={s.id} className="result section-hit" onClick={() => p.onJump(s.start, -1)}>
            <strong className="verse-text">
              <MarkedText text={s.title} ranges={matchRanges(re!, s.title)} />
            </strong>
            <small>
              {toArabicDigits(s.start)}–{toArabicDigits(s.end)}
            </small>
          </button>
        ))}
        {verses.length > 0 && (
          <h2 className="group-title">
            {plural(verses.length, VERSES)}
            {verses.length > LIST_MAX ? ` · أول ${toArabicDigits(LIST_MAX)}` : ''}
          </h2>
        )}
        {verses.slice(0, Math.min(shown, LIST_MAX)).map((n, i) => (
          <button key={n} className={`result${i === p.find.at ? ' current' : ''}`} onClick={() => p.onJump(n, i)}>
            <VerseHit v={byNumber.get(n)!} re={re!} />
          </button>
        ))}
        {shown < limit && <div ref={more} style={{ height: 1 }} aria-hidden="true" />}
        {re && !sections.length && !verses.length && <Empty icon={<SearchX size={26} />}>لا نتائج لـ«{query}».</Empty>}
        {!query && <Empty icon={<Search size={26} />}>ابحث دون تشكيل، مثل: وانجلى، أو اكتب رقم البيت.</Empty>}
      </div>
    </div>
  )
}
