// An open book: one page, or two side by side, with turning. It is given the page to show and a way
// to draw any page; what is on the pages is none of its business (see pages.ts).
//
// Every page is its own absolutely placed box, keyed by its number, and a turn only changes classes:
// a page never leaves the document while it turns, so nothing on it is drawn again or blinks.
// The pages before and after are kept ready, hidden, so a turn starts at once.
import { useEffect, useRef, useState, type ReactNode } from 'react'
import { ChevronLeft, ChevronRight } from 'lucide-react'
import { isRight, openAt, openPages, turned, type BookRules } from './pages'
import './book.css'

export type BookLook = 'book' | 'calm'

const TURN_MS = 1000 // longest a turn may take before it is ended by hand (book.css: 0.7s)
const SWIPE = 40 // px a finger moves sideways before the page turns
const still = () => matchMedia('(prefers-reduced-motion: reduce)').matches

export default function Book(p: {
  /** The page to show; a change turns to it. */
  page: number
  two: boolean
  look: BookLook
  rules: BookRules
  width: number
  height: number
  /** Show the page at once, without turning. */
  instant?: boolean
  /** Swipes, keys and page edges work. */
  active: boolean
  /** The reader turned the page by hand. */
  onTurn: (page: number) => void
  children: (page: number, side: 'right' | 'left' | 'single') => ReactNode
}) {
  const { two, rules } = p
  const open = openAt(p.page, two, rules)
  const [shown, setShown] = useState({ open, two })
  const [turn, setTurn] = useState<{ from: number; to: number } | null>(null)
  const [warm, setWarm] = useState(false) // the neighbours are drawn once the open pages rest
  if (shown.two !== two || shown.open !== open) {
    // A turn asked for during another one starts from where that one was going.
    setTurn(shown.two !== two || p.instant || still() ? null : { from: shown.open, to: open })
    setShown({ open, two })
  }

  useEffect(() => {
    if (!turn) return
    const t = setTimeout(() => setTurn(null), TURN_MS)
    return () => clearTimeout(t)
  }, [turn])
  useEffect(() => {
    if (turn) return
    const t = setTimeout(() => setWarm(true), 200)
    return () => clearTimeout(t)
  }, [turn])

  const go = (d: 1 | -1) => {
    const to = turned(open, d, two, rules)
    if (to != null) p.onTurn(Math.max(to, rules.first))
  }
  const live = useRef({ go, active: p.active })
  live.current = { go, active: p.active }
  const root = useRef<HTMLDivElement>(null)

  // Turning by hand. The book reads right to left: a finger moving right brings the next page.
  useEffect(() => {
    const el = root.current!.parentElement!
    let at: { x: number; y: number; id: number } | null = null
    const down = (e: PointerEvent) => {
      at = live.current.active && e.pointerType !== 'mouse' && e.isPrimary ? { x: e.clientX, y: e.clientY, id: e.pointerId } : null
    }
    const move = (e: PointerEvent) => {
      if (!at || e.pointerId !== at.id) return
      const dx = e.clientX - at.x
      const dy = e.clientY - at.y
      if (Math.abs(dy) > SWIPE && Math.abs(dy) > Math.abs(dx)) at = null
      else if (Math.abs(dx) > SWIPE && Math.abs(dx) > 1.5 * Math.abs(dy)) {
        at = null
        live.current.go(dx > 0 ? 1 : -1)
      }
    }
    const end = () => (at = null)
    // Two fingers sideways on a trackpad: one turn for each swipe, whose glide goes on after it.
    let sum = 0
    let rest = 0
    let used = false
    const wheel = (e: WheelEvent) => {
      if (Math.abs(e.deltaX) <= Math.abs(e.deltaY) || e.ctrlKey) return
      e.preventDefault() // the browser would go back in history
      clearTimeout(rest)
      rest = window.setTimeout(() => ((sum = 0), (used = false)), 140)
      sum += e.deltaX
      if (used || !live.current.active || Math.abs(sum) < 50) return
      used = true
      live.current.go(sum < 0 ? 1 : -1)
    }
    const key = (e: KeyboardEvent) => {
      if (!live.current.active || e.metaKey || e.ctrlKey || e.altKey || (e.target as HTMLElement).closest?.('input, textarea, select')) return
      const d = e.key === 'ArrowLeft' || e.key === 'PageDown' ? 1 : e.key === 'ArrowRight' || e.key === 'PageUp' ? -1 : 0
      if (!d) return
      e.preventDefault()
      live.current.go(d)
    }
    el.addEventListener('pointerdown', down)
    el.addEventListener('pointermove', move)
    el.addEventListener('pointerup', end)
    el.addEventListener('pointercancel', end)
    el.addEventListener('wheel', wheel, { passive: false })
    addEventListener('keydown', key)
    return () => {
      clearTimeout(rest)
      el.removeEventListener('pointerdown', down)
      el.removeEventListener('pointermove', move)
      el.removeEventListener('pointerup', end)
      el.removeEventListener('pointercancel', end)
      el.removeEventListener('wheel', wheel)
      removeEventListener('keydown', key)
    }
  }, [])

  const now = openPages(open, two)
  const was = turn ? openPages(turn.from, two) : []
  const next = turned(open, 1, two, rules)
  const prev = turned(open, -1, two, rules)
  const spare = warm ? [prev, next].flatMap((x) => (x == null ? [] : openPages(x, two))) : []
  const drawn = [...new Set([...now, ...was, ...spare])].sort((a, b) => a - b)

  /** What a page is doing: lying open, turning, or waiting out of sight. */
  const role = (page: number) => {
    const here = now.includes(page)
    if (!turn) return here ? 'flat' : 'spare'
    const before = was.includes(page)
    if (!here && !before) return 'spare'
    const fwd = turn.to > turn.from
    if (!two || p.look === 'calm') return `${here ? 'in' : 'out'}-${fwd === here ? 'left' : 'right'}`
    // The leaf that turns has the old page on its front and the new one on its back; the other old
    // page lies under it until it lands, and the other new one is uncovered as it lifts.
    const right = isRight(page, rules)
    if (fwd) return here ? (right ? 'leaf-to-right' : 'flat') : right ? 'flat' : 'leaf-from-left'
    return here ? (right ? 'flat' : 'leaf-to-left') : right ? 'leaf-from-right' : 'flat'
  }

  return (
    <>
      <button className="book-edge next" aria-label="الصفحة التالية" disabled={next == null} onClick={() => go(1)}>
        <ChevronLeft size={26} />
      </button>
      <div
        ref={root}
        className={`book${p.look === 'calm' ? ' calm' : ''} ${two ? 'two' : 'one'}`}
        style={{ width: p.width, height: p.height, ['--book-w' as string]: `${p.width}px` }}
        onAnimationEnd={(e) => (e.target as HTMLElement).parentElement === e.currentTarget && setTurn(null)}
      >
        {drawn.map((page) => {
          const r = role(page)
          const side = two ? (isRight(page, rules) ? 'right' : 'left') : 'single'
          return (
            <section key={page} className={`book-page ${side} ${r}`} data-page={page} inert={r === 'spare'} aria-hidden={!now.includes(page) || undefined}>
              {p.children(page, side)}
            </section>
          )
        })}
      </div>
      <button className="book-edge prev" aria-label="الصفحة السابقة" disabled={prev == null} onClick={() => go(-1)}>
        <ChevronRight size={26} />
      </button>
    </>
  )
}
