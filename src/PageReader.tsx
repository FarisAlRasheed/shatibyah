// The poem as the printed book: the edition's own pages (pages.json), one at a time or two side by
// side, for big screens. Book.tsx turns the pages; this file puts verses on them, sizes the text so
// any page fits, and opens the page of whatever the app asks for (search, index, audio, «رجوع»).
import { useEffect, useLayoutEffect, useMemo, useRef, useState } from 'react'
import { toArabicDigits } from './arabic'
import Book, { type BookLook } from './book/Book'
import { openAt, openPages, pageOf, rulesOf } from './book/pages'
import { localNumbers, sectionOf } from './data'
import { DEFAULT_HALF_EM } from './kashida'
import { PoemVerse, useFitCheck, wordClick, type ReaderProps } from './Reader'
import { plural, VERSES } from './sheets'
import type { PrintedPage, Section } from './types'
import './pages.css'

export interface Screen {
  w: number
  h: number
}
/** Big enough for pages: tablets and computers, not phones (either way up) or narrow windows. */
export const fitsPages = ({ w, h }: Screen) => Math.min(w, h) >= 600 && Math.max(w, h) >= 900
/** Lying flat with room for two pages. */
export const twoPages = ({ w, h }: Screen) => w >= 1000 && w > h * 1.05

/** The window's size. The on-screen keyboard shortens it on Android: that is not a smaller screen. */
export function useScreen(): Screen {
  const [screen, setScreen] = useState<Screen>(() => ({ w: innerWidth, h: innerHeight }))
  useEffect(() => {
    const read = () => {
      const typing = document.activeElement?.matches('input, textarea')
      setScreen((s) => (s.w === innerWidth && (s.h === innerHeight || (typing && innerHeight < s.h)) ? s : { w: innerWidth, h: innerHeight }))
    }
    addEventListener('resize', read)
    addEventListener('focusout', read)
    return () => {
      removeEventListener('resize', read)
      removeEventListener('focusout', read)
    }
  }, [])
  return screen
}

// The page's inside (pages.css uses the same numbers).
const GUTTER = 26 // px at each side of a page
const HEAD = 56 // px: the page's padding and its running head
const ROWS = 10.8 // the fullest page: ten verses, or nine under a chapter title, and a little air
const NUMBER_EM = 2.75 // the verse number and its gap, in em of the verse
const GAP_EM = 2 // between the two halves (--halves-gap)
const TIGHT = 1.75 // least row height, in em
const LOOSE = 3.3 // most

/** The bars as they stand: how much of the screen they take at the top and bottom, in px. */
interface Insets {
  top: number
  /** Below the paper: the tab bar. */
  bottom: number
  /** Below the last verse: also the player or the session bar, which float over the paper's foot. */
  clear: number
}

/** Measured from the bars themselves (offsets, so a bar sliding in or out already counts as arrived). */
function useInsets(hidden: boolean, key: string): Insets {
  const [insets, setInsets] = useState<Insets>({ top: 78, bottom: 84, clear: 84 })
  useLayoutEffect(() => {
    const at = (sel: string) => document.querySelector<HTMLElement>(sel)
    const read = () => {
      const safe = at('.page-safe')
      const safeTop = safe?.offsetTop ?? 0
      const safeBottom = safe ? innerHeight - safe.offsetTop - safe.offsetHeight : 0
      const foot = (el: HTMLElement | null) => (el ? el.offsetTop + el.offsetHeight + 10 : 0)
      const dock = at('.bottom-dock')
      const tabs = at('.bottom-dock .tabbar')
      const top = Math.max(safeTop + 18, hidden ? 0 : foot(at('.topbar')), foot(at('.tasmee-top')), foot(at('.draft-pill')))
      const bottom = safeBottom + (hidden || !tabs ? 18 : 60 + 10 + 12)
      const above = dock && (!hidden || at('.mini-player, .tasmee-bar')) ? dock.offsetHeight - (hidden && tabs?.offsetHeight ? 68 : 0) : 0
      const next = { top, bottom, clear: Math.max(bottom, above + 4) }
      setInsets((was) => (was.top === next.top && was.bottom === next.bottom && was.clear === next.clear ? was : next))
    }
    read()
    const ro = new ResizeObserver(read)
    for (const sel of ['.topbar', '.tasmee-top', '.draft-pill', '.bottom-dock', '.page-safe']) {
      const el = at(sel)
      if (el) ro.observe(el)
    }
    return () => ro.disconnect()
  }, [hidden, key])
  return insets
}

export default function PageReader(
  p: ReaderProps & {
    pages: PrintedPage[]
    screen: Screen
    bookLook: BookLook
    /** The bars are hidden by hand. */
    barless: boolean
    /** Changes whenever a bar appears or goes (player, session, wird strip). */
    bars: string
    /** The explanation stands beside the page: only one page then. */
    beside: boolean
    /** The explanation is a sheet over the page's lower part. */
    sheet: boolean
    /** What lies open: the first and last page shown, and the verse the app should count as "here". */
    onOpen: (at: { first: number; last: number; verse: number }) => void
    /** The reader turned the page by hand. */
    onHandTurn: () => void
  },
) {
  const { edition, pages, screen, scrollTarget, onSectionChange, onOpen } = p
  const rules = useMemo(() => rulesOf(pages), [pages])
  const locals = useMemo(() => localNumbers(edition), [edition])
  const byPage = useMemo(() => new Map(pages.map((x) => [x.page, x])), [pages])
  const index = useMemo(() => new Map(edition.verses.map((v, i) => [v.n, i])), [edition])

  // ---- Which page ----
  const first = scrollTarget?.n ?? p.selected ?? edition.verses[0].n
  /** The page to keep in view, and the verse that brought us to it (null after turning by hand). */
  const [at, setAt] = useState<{ page: number; n: number | null; instant: boolean }>({ page: pageOf(pages, first), n: first, instant: true })
  const target = useRef(scrollTarget)
  useEffect(() => {
    if (!scrollTarget || scrollTarget === target.current) return
    target.current = scrollTarget
    setAt({ page: pageOf(pages, scrollTarget.n), n: scrollTarget.n, instant: scrollTarget.key === 0 })
  }, [scrollTarget, pages])
  // The explanation moved on to another group: open its page.
  const exFrom = p.explain?.from
  const exN = p.explain?.n
  useEffect(() => {
    const n = exN ?? exFrom
    if (n != null) setAt({ page: pageOf(pages, n), n, instant: false })
  }, [exFrom, exN, pages])

  const two = twoPages(screen) && !p.beside
  const open = openPages(openAt(at.page, two, rules), two)
  const here = open.flatMap((x) => byPage.get(x) ?? [])
  const start = here[0].from
  const end = here[here.length - 1].to
  const within = (n: number | null): n is number => n != null && n >= start && n <= end
  const verse = within(at.n) ? at.n : within(p.playing) ? p.playing : start
  useEffect(() => {
    onOpen({ first: here[0].page, last: here[here.length - 1].page, verse })
    onSectionChange(sectionOf(edition, verse) ?? null)
  }, [start, end, verse, edition, onOpen, onSectionChange]) // eslint-disable-line react-hooks/exhaustive-deps

  // ---- Sizes: the text is as large as the page's width allows, as long as the fullest page fits ----
  const inset = useInsets(p.barless, `${p.bars}|${screen.w}|${screen.h}`)
  const upright = !twoPages(screen)
  const calm = p.bookLook === 'calm'
  const areaW = screen.w - (p.beside ? 412 : 0)
  const bookW = Math.min(areaW - (calm ? 24 : 48), two ? 1640 : 940)
  const bookH = screen.h - inset.top - inset.bottom
  const pageW = two ? bookW / 2 : bookW
  const half = p.fits?.width ?? DEFAULT_HALF_EM
  // Upright there is height to spare: the player's place is kept free, so nothing moves when it comes.
  const bodyH = bookH - HEAD - Math.max(inset.clear - inset.bottom, upright ? 72 : 0)
  const size = Math.max(10, Math.min((pageW - 2 * GUTTER - 10) / (2 * half + GAP_EM + NUMBER_EM), bodyH / ROWS / TIGHT, 40))
  const row = Math.min(bodyH / ROWS, size * LOOSE)

  // ---- The explanation sheet covers the lower part: lift the page until its verses show ----
  const [lift, setLift] = useState(0)
  useEffect(() => {
    const sheet = p.sheet && exFrom != null ? document.querySelector<HTMLElement>('.ex-sheet') : null
    if (!sheet) return setLift(0)
    const read = () => {
      const a = document.getElementById(`v-${exN ?? exFrom}`)
      const body = a?.closest<HTMLElement>('.pg')
      if (!a || !body) return
      // Offsets inside the page, so a page still turning or already lifted reads the same.
      const top = inset.top + a.offsetTop
      const floor = screen.h - sheet.offsetHeight - (parseFloat(getComputedStyle(sheet).bottom) || 0)
      setLift(Math.max(0, Math.min(top - inset.top - 4, top + a.offsetHeight + 12 - floor)))
    }
    read()
    const ro = new ResizeObserver(read)
    ro.observe(sheet)
    return () => ro.disconnect()
  }, [p.sheet, exFrom, exN, inset, screen, row])

  return (
    <main
      className={`page-reader${calm ? ' calm' : ''}${upright ? ' upright' : ''}`}
      style={{
        ['--verse-size' as string]: `${size}px`,
        ['--half-w' as string]: `${half}em`,
        ['--row' as string]: `${row}px`,
      }}
      onClickCapture={(e) => wordClick(p, e)}
    >
      <div className="page-safe" aria-hidden="true" />
      <div className="book-area" style={{ top: inset.top, height: bookH, width: areaW, transform: lift ? `translateY(${-lift}px)` : undefined }}>
        <Book
          page={at.page}
          two={two}
          look={p.bookLook}
          rules={rules}
          width={bookW}
          height={bookH}
          instant={at.instant}
          active={p.active && p.drawing == null}
          onTurn={(page) => {
            setAt({ page, n: null, instant: false })
            p.onHandTurn()
          }}
        >
          {(page, side) => {
            const pg = byPage.get(page)
            return pg ? <Leaf p={p} pg={pg} side={side} locals={locals} index={index} fitKey={`${Math.round(size * 100)}|${half}|${p.look}`} /> : <TitleLeaf />
          }}
        </Book>
      </div>
    </main>
  )
}

/** The page facing the first one: the poem's name. */
function TitleLeaf() {
  return (
    <div className="pg pg-title">
      <div>
        <strong>مَتْنُ الشَّاطِبِيَّةِ</strong>
        <span>حِرْزُ الأَمَانِي وَوَجْهُ التَّهَانِي</span>
      </div>
    </div>
  )
}

function Leaf(q: { p: ReaderProps; pg: PrintedPage; side: string; locals: Map<number, number>; index: Map<number, number>; fitKey: string }) {
  const { p, pg, side, locals, index } = q
  const { edition } = p
  const at = index.get(pg.from) ?? 0
  const body = useRef<HTMLDivElement>(null)
  useFitCheck(body, `${q.fitKey}|${p.fits?.a[at] ? 1 : 0}`)
  const verses = edition.verses.slice(at, at + pg.to - pg.from + 1)
  // Chapter titles by the verse they come before, the widest chapter first (as in Reader.tsx).
  const titles = new Map<number, Section[]>()
  for (const s of edition.sections.filter((x) => x.start >= pg.from && x.start <= pg.to).sort((a, b) => b.end - b.start - (a.end - a.start)))
    titles.set(s.start, [...(titles.get(s.start) ?? []), s])
  return (
    <div className={`pg ${side}`}>
      <header className="pg-head">
        <b>{toArabicDigits(pg.page)}</b>
        <span>{sectionOf(edition, pg.from)?.title}</span>
      </header>
      <div ref={body} className="pg-body reader" data-layout="side" data-even="1">
        {verses.map((v, k) => (
          <div key={v.n} className="pg-verse">
            {titles.get(v.n)?.map((s) => (
              <h2 key={s.id} id={`s-${s.id}`} className={`banner ${s.kind}`}>
                <span>
                  {s.title}
                  <small className="banner-count">{plural(s.end - s.start + 1, VERSES)}</small>
                </span>
              </h2>
            ))}
            <PoemVerse p={p} v={v} i={at + k} local={p.bothNumbers ? locals.get(v.n) : undefined} />
          </div>
        ))}
        {edition.sections.some((s) => s.end === pg.to) && (
          <div className="pg-end" aria-hidden="true">
            ❖ ❖ ❖
          </div>
        )}
      </div>
    </div>
  )
}
