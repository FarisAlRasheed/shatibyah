import { lazy, Suspense, useCallback, useEffect, useLayoutEffect, useMemo, useRef, useState } from 'react'
import { BookOpen, ChevronDown, ChevronUp, Ear, EyeOff, GraduationCap, ListTree, LocateFixed, Maximize2, Menu, PanelLeftOpen, Search, Settings as SettingsIcon, Undo2, X } from 'lucide-react'
import { IOS_APP, NATIVE } from './native'
import { audioUrl, loadColors, loadEdition, loadManifest, loadPages, loadReciter, sectionOf, verseRange } from './data'
import { ColorCard, fadeShare, verseOfMark, type OpenMark } from './colors'
import { DEFAULT_EDITION } from './config'
import { toArabicDigits } from './arabic'
import { cumulativeStages, idleState, RepeatPlayer, type PlayerSession, type PlayState } from './player'
import { useFits } from './kashida'
import { DEFAULT_SIZE } from './zoom'
import { useStored, type Bookmarks, type Mastered, type Notes, type RepeatSettings, type Settings, type Weak } from './store'
import type { Edition, EditionColors, Manifest, PrintedPage, Range, Reciter, Section, VerseTiming } from './types'
import Reader, { type ReaderProps } from './Reader'
import PageReader, { fitsPages, twoPages, useScreen } from './PageReader'
import { pageOf } from './book/pages'
import MiniPlayer from './MiniPlayer'
import Memorize from './Memorize'
import './flow.css'
import './chrome.css'
import { CardReportSheet, Drawer, FlagSheet, NoteSheet, plural, RepeatSheet, Sheet, VERSES, VerseSheet } from './sheets'
import CodesSheet from './Codes'
import { IndexScreen, MarkNamesSettings, SettingsScreen } from './screens'
import { usePlan, useToday } from './planHooks'
import './plan.css'
import { todayState } from './plan'
import { FindBar, FindList, useFind, type FindState } from './Find'
import LookPanel from './Look'
import Rail from './Rail'
import VerseBar from './VerseBar'
import { PickBanner, PickBar, pickSpan, pickTap, type PickState } from './RangePick'
import TwinsSheet from './TwinsSheet'
import { buildTwins } from './twins'
import WirdStrip from './WirdStrip'
import SidePanel, { useWide } from './SidePanel'
import type { ExplainTarget } from './Explain'
import Listener, { ListenerCard, ListenerSettings, SlipTypesEditor } from './Listener'
import { DEFAULT_SLIP_TYPES, IDLE_MS, fixSlip, isDraft, keepSame, markedBefore, words, readerMarks, slipVerses, toggleSlip, type SessionKind, type Slip, type SlipLog, type SlipTypesStore, type VerseSlips } from './slips'
import { DraftAsk, DraftPill, SlipCard, TasmeeBar, TasmeeTop, type TasmeeTool } from './Tasmee'
import Quiz, { PracticeGroup, QuizRow } from './Quiz'
import { reviewDue } from './review'
import { DEFAULT_MARK_NAMES, markSlot, type MarkNames } from './marks'
import { SketchEditor, type Sketches } from './Sketch'
import type { HighlightStore } from './highlights'
import './listener.css'
import './explain.css'
import './extras.css'
import './bars.css'
import './lite.css'
import { useLiteMode } from './lite'

// Screens most visits never open are loaded when first needed, so a slow phone reads less script
// at start. They are fetched quietly once the app is idle, so opening them later is still instant.
const loadPlan = () => import('./PlanScreen')
const loadExplain = () => import('./Explain')
const PlanScreen = lazy(loadPlan)
const ExplainPanel = lazy(loadExplain)
function preloadLater() {
  const go = () => void Promise.all([loadPlan(), loadExplain()]).catch(() => {})
  if ('requestIdleCallback' in window) requestIdleCallback(go, { timeout: 4000 })
  else setTimeout(go, 2500)
}

type Tab = 'read' | 'plan' | 'settings'
export type Panel =
  | null
  | { type: 'repeat'; n: number }
  | 'look' // the «أ» appearance panel
  | 'index' // الفهرس, over the reader
  | 'codes' // جدول الرموز, from the ☰ menu
  | { type: 'verse'; n: number }
  | { type: 'note'; n: number }
  | { type: 'flag'; n: number }
  | { type: 'card'; n: number; open: OpenMark; mode: 'place' | 'flag' } // «أرسل الموضع» / a card's flag
  | { type: 'twins'; n: number }

// The tab bar. المظهر, the curtain and the codes legend live in the top bar's ☰ menu.
const TABS: [Tab, string, typeof BookOpen][] = [
  ['read', 'القراءة', BookOpen],
  ['plan', 'الحفظ', GraduationCap],
  ['settings', 'الإعدادات', SettingsIcon],
]

/** The verse at the middle of the screen, looking through anything shown over the reader. */
function verseAtCentre(): number | null {
  for (const dy of [0, -40, 40, -90, 90]) {
    for (const el of document.elementsFromPoint(innerWidth / 2, innerHeight / 2 + dy)) {
      const v = el.closest('main.reader .verse')
      if (v) return +v.id.slice(2)
    }
  }
  return null
}

const FONT_FAMILY: Record<Settings['font'], string> = {
  amiri: "'Amiri', serif",
  scheherazade: "'Scheherazade New', serif",
  naskh: "'Noto Naskh Arabic', serif",
}

const defaultSettings: Settings = {
  editionId: DEFAULT_EDITION,
  reciterId: '',
  fontSize: DEFAULT_SIZE,
  autoScroll: true,
  lastVerse: 0,
  theme: 'auto',
  font: 'amiri',
  hide: 'none',
  colors: true,
  memorizeColors: false,
  lineHeight: 1.95,
  layout: 'auto',
  view: 'scroll',
  bookLook: 'book',
  kashida: true,
  numberStyle: 'circle',
  bothNumbers: true,
  immersive: false,
  calendar: 'hijri',
  rail: true,
  backPill: true,
  curtain: false,
  twins: true,
  wirdStrip: true,
  pageMarks: false,
  sidePanel: true,
  sideHidden: false,
  sketches: true,
  slipMarks: true,
  exFont: 'ui',
  exSize: 16,
  exLine: 1.95,
  commentary: '',
  lite: 'auto',
}
const defaultRepeat: RepeatSettings = {
  scope: 'verse',
  from: 0,
  to: 0,
  sectionId: 0,
  verseTimes: 3,
  rangeTimes: 1,
  pause: 0,
  speed: 1,
  cumulative: false,
  echo: false,
  fade: false,
  recent: [],
}

// The repeat chip's quick counts (0 = endless); the full choice is in the repeat sheet («⋯»).
const REPEAT_STEPS = [1, 3, 5, 10, 0]
const SCOPE_LABEL: Record<RepeatSettings['scope'], string> = { verse: 'تكرار البيت', range: 'تكرار النطاق', section: 'تكرار الباب', all: 'تكرار المتن' }

// A single player for the whole app (module scope, so React dev double-renders can't duplicate it).
const current: { reciter: Reciter | null; onState: (s: PlayState) => void } = { reciter: null, onState: () => {} }
const player = new RepeatPlayer(
  (fileId) => audioUrl(current.reciter!, current.reciter!.files.find((f) => f.id === fileId)!),
  (s) => current.onState(s),
)

function useTheme(theme: Settings['theme']) {
  useEffect(() => {
    const media = matchMedia('(prefers-color-scheme: dark)')
    const apply = () => {
      const resolved = theme === 'auto' ? (media.matches ? 'dark' : 'light') : theme
      document.documentElement.dataset.theme = resolved
      const bg = getComputedStyle(document.documentElement).getPropertyValue('--bg').trim()
      document.querySelector('meta[name="theme-color"]')?.setAttribute('content', bg)
      // In the iOS app the status bar text must follow the app's theme, not the phone's appearance.
      if (NATIVE) {
        import('@capacitor/status-bar').then(({ StatusBar, Style }) =>
          StatusBar.setStyle({ style: resolved === 'dark' ? Style.Dark : Style.Light }).catch(() => {}),
        )
      }
    }
    apply()
    media.addEventListener('change', apply)
    return () => media.removeEventListener('change', apply)
  }, [theme])
}

export default function App() {
  const [manifest, setManifest] = useState<Manifest | null>(null)
  const [edition, setEdition] = useState<Edition | null>(null)
  // undefined while loading, null when the edition has no colours file
  const [colors, setColors] = useState<EditionColors | null | undefined>(undefined)
  // Where the printed pages begin; undefined while loading, null when the edition has no page data.
  const [pages, setPages] = useState<PrintedPage[] | null | undefined>(undefined)
  const [openMark, setOpenMark] = useState<OpenMark | null>(null)
  const [reciter, setReciter] = useState<Reciter | null>(null)
  const [error, setError] = useState('')
  const [settings, setSettings] = useStored<Settings>('settings', defaultSettings)
  const [repeat, setRepeat] = useStored<RepeatSettings>('repeat', defaultRepeat)
  const [notes, setNotes] = useStored<Notes>('notes', {})
  const [bookmarks, setBookmarks] = useStored<Bookmarks>('bookmarks', {})
  const [mastered, setMastered] = useStored<Mastered>('mastered', {})
  const [weak, setWeak] = useStored<Weak>('weak', {})
  const [slipTypes, setSlipTypes] = useStored<SlipTypesStore>('slipTypes', { list: DEFAULT_SLIP_TYPES })
  const [slipLog, setSlipLog] = useStored<SlipLog>('slipLog', { sessions: [] })
  // The التسميع sheet (setup, drafts, reports), and what it opens on.
  const [listening, setListening] = useState<false | { report?: number; range?: Range; kind?: SessionKind }>(false)
  // The recitation session running in the reader (TASMEE-PLAN.md); it lives in slipLog, saved on every mark.
  const [liveId, setLiveId] = useState<number | null>(null)
  const [slipType, setSlipType] = useState('')
  const [undo, setUndo] = useState<Slip[][]>([])
  // What a tap on a word does in the session (mark, erase, or browse the verse as usual).
  const [tool, setTool] = useState<TasmeeTool>('mark')
  // «تعديل أنواع الأخطاء» from the session bar.
  const [typesOpen, setTypesOpen] = useState(false)
  // A new session asked for while a draft waits: the draft is settled first.
  const [draftAsk, setDraftAsk] = useState<{ draft: number; range: Range; kind: SessionKind } | null>(null)
  // The slipped word whose card is open (outside a session).
  const [openSlip, setOpenSlip] = useState<{ n: number; h: 'a' | 'b'; w: number; rect: DOMRect } | null>(null)
  // The draft pill is dismissed for this visit.
  const [draftHidden, setDraftHidden] = useState(false)
  // A range picked in the text is for a recitation session of this kind (not for التكرار).
  const [pickFor, setPickFor] = useState<SessionKind | null>(null)
  const [markNames, setMarkNames] = useStored<MarkNames>('markNames', { list: DEFAULT_MARK_NAMES })
  const [sketches, setSketches] = useStored<Sketches>('sketches', {})
  const [highlights, setHighlights] = useStored<HighlightStore>('highlights', { list: [] })
  /** The verse being drawn on (sketch note). */
  const [drawing, setDrawing] = useState<number | null>(null)
  const [quizzing, setQuizzing] = useState(false)
  const [find, setFind] = useState<FindState | null>(null)
  // Where the reader was before a jump, for the «رجوع» pill.
  const [back, setBack] = useState<number | null>(null)
  const [immersed, setImmersed] = useState(false)
  const [tab, setTab] = useState<Tab>('read')
  const [panel, setPanel] = useState<Panel>(null)
  const [memorize, setMemorize] = useState(false)
  const [topSection, setTopSection] = useState<Section | null>(null)
  const [selected, setSelected] = useState<number | null>(settings.lastVerse || null)
  const [play, setPlay] = useState<PlayState>(idleState)
  const [scrollTarget, setScrollTarget] = useState<{ n: number; key: number } | null>(
    settings.lastVerse ? { n: settings.lastVerse, key: 0 } : null,
  )
  // Follow the recited verse until the user scrolls or jumps away; a pill brings them back.
  const [following, setFollowing] = useState(true)
  // The verse whose small action bar is showing.
  const [bar, setBar] = useState<number | null>(null)
  // Choosing a range to repeat by tapping verses.
  const [pick, setPick] = useState<PickState | null>(null)
  // The range the running repeat walks, for its end markers.
  const [run, setRun] = useState<{ from: number; to: number } | null>(null)
  // The top bar's ☰ menu.
  const [menuOpen, setMenuOpen] = useState(false)
  const [revealed, setRevealed] = useState<Set<number>>(() => new Set())
  const [plan, setPlan] = usePlan()
  const today = useToday()
  const [wirdHidden, setWirdHidden] = useStored<{ day: string }>('wirdStrip', { day: '' })
  const wide = useWide()
  // «صفحات»: the printed pages instead of scrolling (PageReader.tsx). Offered only where there is
  // page data for the edition and room for a page on the screen.
  const screen = useScreen()
  const canPage = !!pages?.length && fitsPages(screen)
  const paged = canPage && settings.view === 'pages'
  // What lies open in the pages, and the verse that counts as "here" (for «رجوع» and changing views).
  const [openAt, setOpenAt] = useState<{ first: number; last: number; verse: number } | null>(null)
  const openRef = useRef(openAt)
  const onOpen = useCallback((at: { first: number; last: number; verse: number }) => {
    openRef.current = at
    setOpenAt((was) => (was && was.first === at.first && was.last === at.last && was.verse === at.verse ? was : at))
  }, [])
  // Changing between the two views (by hand, or a window made narrow) keeps the reader's place: it
  // is read here, while the old view is still on screen, and the new view opens on it.
  const lastPaged = useRef(paged)
  const carried = useRef<{ after: unknown; to: { n: number; key: number } } | null>(null)
  if (lastPaged.current !== paged) {
    const n = lastPaged.current ? openRef.current?.verse : verseAtCentre()
    if (n) carried.current = { after: scrollTarget, to: { n, key: 0 } }
    lastPaged.current = paged
    openRef.current = null
  }
  const readerTarget = carried.current && carried.current.after === scrollTarget ? carried.current.to : scrollTarget
  // The explanation panel: the verse it shows, and the group it found there (tinted in the reader).
  const [explain, setExplain] = useState<ExplainTarget | null>(null)
  const [explainGroup, setExplainGroup] = useState<Range | null>(null)
  const closeExplain = useCallback(() => {
    setExplain(null)
    setExplainGroup(null)
  }, [])

  useTheme(settings.theme)
  useEffect(preloadLater, [])
  // Light mode for weak phones (lite.ts). The note says once that «تلقائي» switched it on.
  const [liteNote, setLiteNote] = useState(false)
  const lite = useLiteMode(settings.lite ?? 'auto', () => setLiteNote(true))

  useEffect(() => {
    loadManifest().then(setManifest, (e) => setError(String(e)))
  }, [])

  const editionId = manifest?.editions.some((e) => e.id === settings.editionId)
    ? settings.editionId
    : manifest?.editions[0]?.id
  const reciters = useMemo(
    () => manifest?.reciters.filter((r) => r.editionId === editionId) ?? [],
    [manifest, editionId],
  )
  const reciterId = reciters.some((r) => r.id === settings.reciterId) ? settings.reciterId : reciters[0]?.id
  const books = useMemo(() => manifest?.commentaries?.filter((c) => c.editionId === editionId) ?? [], [manifest, editionId])
  const bookId = books.some((b) => b.id === settings.commentary) ? settings.commentary : books[0]?.id

  useEffect(() => {
    if (!editionId) return
    closeExplain()
    setEdition(null)
    setColors(undefined)
    loadEdition(editionId).then(setEdition, (e) => setError(String(e)))
    loadColors(editionId).then(setColors)
    setPages(undefined)
    loadPages(editionId).then(setPages)
  }, [editionId, closeExplain])

  useEffect(() => {
    setReciter(null)
    if (!reciterId) return
    loadReciter(reciterId).then(setReciter, (e) => setError(String(e)))
  }, [reciterId])

  useEffect(() => {
    current.reciter = reciter
    current.onState = setPlay
    player.stop()
  }, [reciter])

  // Lock-screen details: reciter and chapter of the verse playing.
  useEffect(() => {
    if (reciter && edition) player.setMeta((n) => ({ artist: reciter.name, album: sectionOf(edition, n)?.title ?? '' }))
  }, [reciter, edition])

  const fits = useFits(settings.kashida || paged ? edition : null, colors, settings.font, FONT_FAMILY[settings.font], settings.kashida, settings.lastVerse)

  const timings = useMemo(() => new Map<number, VerseTiming>(reciter?.verses.map((v) => [v.n, v]) ?? []), [reciter])
  const twins = useMemo(() => (edition ? buildTwins(edition) : new Map<number, number[]>()), [edition])
  const pageStarts = useMemo(() => (pages ? new Map(pages.map((x) => [x.from, x.page])) : null), [pages])
  useEffect(() => player.setTimings(reciter?.verses ?? []), [reciter])

  const startQueue = useCallback(
    (from: number, to: number, startAt: number, opts: Pick<RepeatSettings, 'verseTimes' | 'rangeTimes'>, cumulative = false, marked = false) => {
      const queue: VerseTiming[] = []
      for (let n = from; n <= to; n++) {
        const t = timings.get(n)
        if (t) queue.push(t)
      }
      const startIndex = Math.max(0, queue.findIndex((t) => t.n >= startAt))
      setFollowing(true)
      setRun(marked && from < to ? { from, to } : null)
      const stages =
        cumulative && queue.length > 1 ? cumulativeStages(queue.length, Math.max(1, opts.verseTimes), Math.max(1, opts.rangeTimes)) : undefined
      player.start(queue, { ...opts, pause: repeat.pause, speed: repeat.speed, echo: repeat.echo }, startIndex, stages)
    },
    [timings, repeat.pause, repeat.speed, repeat.echo],
  )

  /** Start the configured repeat. */
  /** Start the configured repeat; `at` is the verse a single-verse repeat uses. */
  const startRepeat = useCallback(
    (r: RepeatSettings = repeat, at?: number) => {
      if (!edition) return
      const all = verseRange(edition)
      const anchor = at ?? selected ?? all.from
      let from = all.from
      let to = all.to
      if (r.scope === 'verse') from = to = anchor
      if (r.scope === 'range') [from, to] = [Math.min(r.from, r.to), Math.max(r.from, r.to)]
      if (r.scope === 'section') {
        const s = edition.sections.find((x) => x.id === r.sectionId) ?? sectionOf(edition, anchor)
        if (s) [from, to] = [s.start, s.end]
      }
      // A single verse has no range to repeat; its rounds count is hidden in the repeat sheet.
      startQueue(from, to, from, r.scope === 'verse' ? { ...r, rangeTimes: 1 } : r, r.cumulative && r.scope !== 'verse', r.scope !== 'verse')
      // Remember the last few ranges, for the repeat sheet's shortcuts.
      if (r.scope === 'range')
        setRepeat((x) => ({ ...x, recent: [[from, to] as [number, number], ...(x.recent ?? []).filter(([a, b]) => a !== from || b !== to)].slice(0, 3) }))
    },
    [edition, repeat, selected, startQueue, setRepeat],
  )

  /** Play continuously from verse n to the end. */
  const playFrom = useCallback(
    (n: number) => {
      if (!edition) return
      setSelected(n)
      startQueue(n, verseRange(edition).to, n, { verseTimes: 1, rangeTimes: 1 })
    },
    [edition, startQueue],
  )

  useEffect(() => player.update({ pause: repeat.pause, speed: repeat.speed, echo: repeat.echo }), [repeat.pause, repeat.speed, repeat.echo])

  useEffect(() => {
    if (selected) setSettings((s) => ({ ...s, lastVerse: selected }))
  }, [selected, setSettings])

  // The other tabs open as pages over the reader, which stays laid out and scrolled where it was
  // underneath: hiding it (display: none) made the phone lay out every verse again on the way back.
  const goTab = setTab

  const place = useRef({ tab, selected })
  place.current = { tab, selected }
  /** Go to verse n. `keepBack` leaves an existing «رجوع» place alone (stepping through search matches). */
  const jumpTo = useCallback((n: number, keepBack = false) => {
    const here = place.current.tab === 'read' ? (openRef.current?.verse ?? verseAtCentre()) : place.current.selected
    if (here && Math.abs(here - n) > 6) setBack((b) => (keepBack && b != null ? b : here))
    setFollowing(false)
    setSelected(n)
    setBar(null)
    setTab('read')
    setScrollTarget({ n, key: Date.now() })
    setPanel(null)
  }, [])

  // The «رجوع» place is dropped once the reader has moved well away from where the jump landed.
  useEffect(() => {
    if (back == null || paged) return
    let base: number | null = null
    const settle = window.setTimeout(() => (base = scrollY), 1500)
    const onScroll = () => base != null && Math.abs(scrollY - base) > 3 * innerHeight && setBack(null)
    window.addEventListener('scroll', onScroll, { passive: true })
    return () => {
      window.clearTimeout(settle)
      window.removeEventListener('scroll', onScroll)
    }
  }, [back, paged])
  // A book opens again where it was left, also when pages were only turned and no verse was touched.
  const openVerse = paged ? openAt?.verse : undefined
  useEffect(() => {
    if (openVerse) setSettings((s) => (s.lastVerse === openVerse ? s : { ...s, lastVerse: openVerse }))
  }, [openVerse, setSettings])
  // In the pages: a few turns away from the page the jump opened.
  const landed = paged && back != null && pages && scrollTarget ? pageOf(pages, scrollTarget.n) : null
  useEffect(() => {
    if (landed != null && openAt && Math.min(Math.abs(openAt.first - landed), Math.abs(openAt.last - landed)) > 5) setBack(null)
  }, [openAt]) // eslint-disable-line react-hooks/exhaustive-deps

  // The bars are hidden and shown by hand only (☰ menu → «إخفاء الأشرطة», and the small button that
  // brings them back). Leaving the reader shows them again.
  useEffect(() => {
    if (tab !== 'read') setImmersed(false)
  }, [tab])

  const results = useFind(edition, find?.q ?? '')

  // Keyboard shortcuts (a Mac or any keyboard). By key position, so they work on an Arabic layout.
  const keys = useRef({ play: () => {}, step: (_d: 1 | -1) => {}, find: () => {}, repeat: () => {}, closeFind: () => {}, busy: true })
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      const k = keys.current
      const el = e.target as HTMLElement
      if ((e.metaKey || e.ctrlKey) && e.code === 'KeyF') {
        e.preventDefault()
        return k.find()
      }
      if (e.metaKey || e.ctrlKey || e.altKey || k.busy || el.closest?.('input, textarea, select')) return
      if (e.code === 'Space' && !el.closest?.('button, a')) (e.preventDefault(), k.play())
      else if (e.key === 'ArrowDown') (e.preventDefault(), k.step(1))
      else if (e.key === 'ArrowUp') (e.preventDefault(), k.step(-1))
      else if (e.code === 'Slash') (e.preventDefault(), k.find())
      else if (e.code === 'KeyR') k.repeat()
      else if (e.key === 'Escape') k.closeFind()
    }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [])

  // Follow the verse being recited.
  useEffect(() => {
    if (play.verse && settings.autoScroll && following && tab === 'read') setScrollTarget({ n: play.verse, key: Date.now() })
  }, [play.verse, settings.autoScroll, following]) // eslint-disable-line react-hooks/exhaustive-deps

  // A new playback follows again; stopping clears the pill.
  const playing = play.status !== 'idle'
  useEffect(() => setFollowing(true), [playing])

  // Manual scrolling (touch, wheel, keys) pauses following. Programmatic scrolls don't fire these.
  useEffect(() => {
    if (!playing || !following || tab !== 'read' || paged) return // turning a page by hand does it there
    const stop = () => setFollowing(false)
    const onKey = (e: KeyboardEvent) => ['ArrowUp', 'ArrowDown', 'PageUp', 'PageDown', 'Home', 'End', ' '].includes(e.key) && stop()
    window.addEventListener('touchmove', stop, { passive: true })
    window.addEventListener('wheel', stop, { passive: true })
    window.addEventListener('keydown', onKey)
    return () => {
      window.removeEventListener('touchmove', stop)
      window.removeEventListener('wheel', stop)
      window.removeEventListener('keydown', onKey)
    }
  }, [playing, following, tab, paged])
  const onHandTurn = useCallback(() => {
    setFollowing(false)
    setBar(null)
  }, [])

  // Kept stable, so a tap handler that changes doesn't redraw every verse row.
  const tap = useRef((_n: number) => {})
  const onTap = useCallback((n: number) => tap.current(n), [])

  // The live recitation session, if any (a draft that is being carried on).
  const live = (liveId != null && slipLog.sessions.find((s) => s.id === liveId && isDraft(s))) || null
  const liveKind = live?.kind ?? 'listener'
  const lastMarks = useRef<Map<number, VerseSlips> | null>(null)
  // The slips drawn on the reader's words: earlier sessions (faded while a session runs) and the live one.
  const slipMarks = useMemo(() => {
    if (!edition || (!settings.slipMarks && !live)) return (lastMarks.current = null)
    return (lastMarks.current = keepSame(lastMarks.current, readerMarks(slipLog.sessions, slipTypes.list, edition.id, live)))
  }, [settings.slipMarks, slipLog, slipTypes, edition, live])
  useEffect(() => {
    if (pick == null) setPickFor(null)
  }, [pick])
  // A tap on a word in a session (kept stable: the handler changes on every render).
  const onWord = useRef((_n: number, _h: 'a' | 'b', _w: number) => {})
  const tapWord = useCallback((n: number, h: 'a' | 'b', w: number) => onWord.current(n, h, w), [])
  // A session left alone too long (or the app put away and opened again much later) waits as a draft.
  useEffect(() => {
    if (!live) return
    const check = () => {
      if (document.visibilityState === 'visible' && Date.now() - (live.touched ?? live.id) > IDLE_MS) setLiveId(null)
    }
    const t = setInterval(check, 60_000)
    document.addEventListener('visibilitychange', check)
    return () => {
      clearInterval(t)
      document.removeEventListener('visibilitychange', check)
    }
  }, [live])

  /** Change reciter from the player: the same session carries on from the same verse with the new voice. */
  const [switching, setSwitching] = useState<{ at: number; session: PlayerSession } | null>(null)
  useEffect(() => {
    if (!switching || !reciter || reciter.id !== reciterId) return
    setSwitching(null)
    const { verses, opts, index, stages } = switching.session
    const queue = verses.map((n) => timings.get(n)).filter((t): t is VerseTiming => !!t)
    if (queue.length !== verses.length) return void playFrom(switching.at) // the new reciter lacks some verses
    player.start(queue, opts, index, stages)
  }, [reciter]) // eslint-disable-line react-hooks/exhaustive-deps

  if (error) return <div className="center-msg">تعذّر تحميل البيانات: {error}</div>
  // Opening in the pages waits for them, rather than showing the scrolling view for a moment.
  const waiting = pages === undefined && settings.view === 'pages' && fitsPages(screen)
  if (!manifest || !edition || waiting) return <div className="center-msg">جارٍ التحميل…</div>

  const all = verseRange(edition)
  const focusVerse = play.verse ?? selected ?? all.from
  const active = play.status !== 'idle'
  const hasAudio = !!reciter

  const togglePlay = () => (active ? player.toggle() : startRepeat())
  const chooseReciter = (id: string) => {
    if (id === reciterId) return
    const session = player.session()
    if (session && play.verse != null) setSwitching({ at: play.verse, session })
    setSettings((x) => ({ ...x, reciterId: id }))
  }


  /** «أتقنته» / «لم أتقنه» for a verse, from memorization mode or a test. */
  const grade = (n: number, yes: boolean) => {
    setMastered((m) => {
      const next = { ...m }
      if (yes) next[n] = Date.now()
      else delete next[n]
      return next
    })
    // «لم أتقنه» marks the verse as weak, for the memorization map and the review list.
    if (!yes) setWeak((w) => ({ ...w, [n]: { count: (w[n]?.count ?? 0) + 1, at: Date.now() } }))
  }
  const span0 = verseRange(edition)
  const dueCount = reviewDue(weak, mastered, (n) => n >= span0.from && n <= span0.to).length
  // Listener mode: repeating only the slipped verses.
  const markedSessions = edition ? slipLog.sessions.filter((s) => s.shown && s.editionId === edition.id && s.slips.length > 0).length : 0
  const repeatVerses = (verses: number[]) => {
    const queue = verses.map((n) => timings.get(n)).filter((t): t is VerseTiming => !!t)
    if (!queue.length) return
    setListening(false)
    goTab('read')
    setSelected(queue[0].n)
    setFollowing(true)
    setRun(null)
    player.start(queue, { verseTimes: Math.max(1, repeat.verseTimes), rangeTimes: 1, pause: repeat.pause, speed: repeat.speed, echo: repeat.echo }, 0)
  }
  /** Mark verse n with a colour slot, or clear its mark; the mark's title is kept when only the colour changes. */
  const setMark = (n: number, slot: number | null) =>
    setBookmarks((b) => {
      const next = { ...b }
      if (slot == null) delete next[n]
      else next[n] = { label: next[n]?.label ?? '', at: next[n]?.at ?? Date.now(), color: slot }
      return next
    })
  const toggleBookmark = (n: number) =>
    setBookmarks((b) => {
      const next = { ...b }
      if (next[n]) delete next[n]
      else next[n] = { label: '', at: Date.now() }
      return next
    })

  tap.current = (n) => {
    if (pick) return setPick(pickTap(pick, n))
    // In a session a tap on a verse only shows a hidden one (self recitation); words are taken by onWord.
    if (live && tool !== 'browse') return void (liveKind === 'self' && setRevealed((r) => (r.has(n) ? r : new Set(r).add(n))))
    setSelected(n)
    setBar((b) => (b === n ? null : n))
  }
  const span = pickSpan(pick)

  // ---- Recitation session ----
  const types = slipTypes.list
  const activeType = types.some((t) => t.id === slipType) ? slipType : (types[0]?.id ?? '')
  const startTasmee = (r: Range, kind: SessionKind, settled = false) => {
    // Only one draft at a time: one waiting is resumed, finished or deleted before a new session.
    const waiting = settled ? undefined : slipLog.sessions.filter((s) => isDraft(s) && s.editionId === edition.id && s.id !== liveId).sort((x, y) => (y.touched ?? y.id) - (x.touched ?? x.id))[0]
    if (waiting) {
      setDraftAsk({ draft: waiting.id, range: r, kind })
      return
    }
    if (active) player.stop()
    setTool('mark')
    const now = Date.now()
    setSlipLog((l) => ({ sessions: [...l.sessions, { id: now, editionId: edition.id, from: r.from, to: r.to, slips: [], shown: true, kind, status: 'draft', touched: now }] }))
    setLiveId(now)
    setUndo([])
    setRevealed(new Set())
    setPick(null)
    setListening(false)
    setDraftHidden(false)
    jumpTo(r.from)
  }
  const resumeTasmee = (id: number) => {
    const s = slipLog.sessions.find((x) => x.id === id)
    if (!s) return
    if (active) player.stop()
    setTool('mark')
    setSlipLog((l) => ({ sessions: l.sessions.map((x) => (x.id === id ? { ...x, touched: Date.now() } : x)) }))
    setLiveId(id)
    setUndo([])
    // Self recitation: the verses already marked stay shown.
    setRevealed(new Set(slipVerses(s)))
    setPick(null)
    setListening(false)
    const marked = slipVerses(s)
    jumpTo(marked.length ? marked[marked.length - 1] : s.from)
  }
  const setLiveSlips = (id: number, slips: Slip[]) =>
    setSlipLog((l) => ({ sessions: l.sessions.map((x) => (x.id === id ? { ...x, slips, touched: Date.now() } : x)) }))
  onWord.current = (n, h, w) => {
    if (!live || n < live.from || n > live.to) return
    if (tool === 'erase') {
      const rest = live.slips.filter((s) => !(s.n === n && s.h === h && s.w === w))
      if (rest.length === live.slips.length) return
      setUndo((u) => [...u.slice(-49), live.slips])
      return setLiveSlips(live.id, rest)
    }
    if (!activeType) return
    const again = markedBefore(slipLog.sessions, edition.id, live.id, { n, h, w })
    setUndo((u) => [...u.slice(-49), live.slips])
    setLiveSlips(live.id, toggleSlip(live.slips, { n, h, w }, activeType, again))
  }
  const undoTasmee = () => {
    if (!live || !undo.length) return
    setLiveSlips(live.id, undo[undo.length - 1])
    setUndo((u) => u.slice(0, -1))
  }
  const finishTasmee = (id: number, report = true) => {
    const s = slipLog.sessions.find((x) => x.id === id)
    if (!s) return
    setSlipLog((l) => ({ sessions: l.sessions.map((x) => (x.id === id ? { ...x, status: 'done', touched: Date.now() } : x)) }))
    // The slipped verses go to the weak list.
    const verses = slipVerses(s)
    if (verses.length)
      setWeak((w) => {
        const next = { ...w }
        for (const n of verses) next[n] = { count: (next[n]?.count ?? 0) + 1, at: Date.now() }
        return next
      })
    setLiveId(null)
    setUndo([])
    setRevealed(new Set())
    if (report) setListening({ report: id })
  }
  const draft = edition && !live && !draftHidden ? slipLog.sessions.filter((s) => isDraft(s) && s.editionId === edition.id).sort((x, y) => (y.touched ?? y.id) - (x.touched ?? x.id))[0] : undefined
  const chooseTasmee = (kind: SessionKind) => {
    setMenuOpen(false)
    setBar(null)
    setPick({ anchor: null, end: null })
    setPickFor(kind)
  }
  const pickRepeat = (): RepeatSettings => ({ ...repeat, scope: 'range', from: span!.from, to: span!.to })

  // Today's wird of the memorization plan: for the strip (when due) and the repeat sheet's shortcut.
  const wirdNow = plan ? todayState(plan, today) : null
  const wird = wirdNow && wirdNow.kind !== 'finished' ? wirdNow.wird : null
  const wirdDue = wirdNow?.kind === 'wird' && !wirdNow.offDay && !wirdNow.notStarted ? wirdNow.wird : null
  // Not during a recitation session: its own line takes that place under the top bar.
  const showStrip = settings.wirdStrip && !!wirdDue && wirdHidden.day !== today && tab === 'read' && !find && !memorize && !live
  const explaining = !!explain && !!bookId && tab === 'read' && !memorize
  // On a wide screen the explanation takes the side panel's place (shown even when that extra is off).
  const sideRoom = wide && tab === 'read' && !memorize && panel !== 'look'
  const showSide = ((settings.sidePanel && !settings.sideHidden && !paged) || explaining) && sideRoom
  // Panel tucked away by hand: a small tab brings it back, and the verses take the whole width.
  const sideTucked = settings.sidePanel && settings.sideHidden && !explaining && !paged && sideRoom
  const explainSheet = explaining && !wide

  const step = (d: 1 | -1) => {
    if (active && play.total > 1) return player.step(d)
    if (active) player.stop()
    const n = Math.min(all.to, Math.max(all.from, focusVerse + d))
    setSelected(n)
    setBar(null)
    setScrollTarget({ n, key: Date.now() })
  }
  const repeatVerse = (n: number, times: number) => {
    const r = { ...repeat, scope: 'verse' as const, verseTimes: times }
    setRepeat(r)
    setSelected(n)
    startQueue(n, n, n, { ...r, rangeTimes: 1 })
  }
  /** The player's ‹ › buttons: move through the queue, or, for a single verse, on to its neighbour with the same count. */
  const playerStep = (d: 1 | -1) => {
    if (!active) return
    if (play.total > 1 || play.stages > 1) return player.step(d)
    const n = Math.min(all.to, Math.max(all.from, (play.verse ?? focusVerse) + d))
    if (n === play.verse || !timings.has(n)) return
    setSelected(n)
    startQueue(n, n, n, { verseTimes: play.verseTimes, rangeTimes: play.rangeTimes })
  }
  /** The player's repeat chip: each tap moves each verse's count on (×١ → ×٣ → ×٥ → ×١٠ → ∞), live. */
  const cycleRepeat = () => {
    const now = active ? play.verseTimes : repeat.verseTimes
    const next = REPEAT_STEPS[(REPEAT_STEPS.indexOf(now) + 1) % REPEAT_STEPS.length]
    setRepeat((r) => ({ ...r, verseTimes: next }))
    player.setVerseTimes(next)
  }
  /** Memorization session on a range (e.g. today's wird): repeat that range and open memorization mode. */
  const startSession = (from: number, to: number) => {
    const r = { ...repeat, scope: 'range' as const, from, to }
    setRepeat(r)
    setSelected(from)
    setMemorize(true)
    if (hasAudio) startRepeat(r)
  }
  const openFind = () => {
    goTab('read')
    setPanel(null)
    setFind((f) => (f ? { ...f, list: true } : { q: '', list: true, at: -1 }))
  }
  const findJump = (n: number, at: number) => {
    ;(document.activeElement as HTMLElement | null)?.blur?.()
    setFind((f) => f && { ...f, list: false, at })
    jumpTo(n, true)
  }
  const findStep = (d: 1 | -1) => {
    const count = results.verses.length
    if (!find || !count) return
    const at = find.at < 0 ? (d > 0 ? 0 : count - 1) : (find.at + d + count) % count
    findJump(results.verses[at], at)
  }
  const openLook = () => {
    goTab('read')
    setPanel((x) => (x === 'look' ? null : 'look'))
  }
  keys.current = {
    play: () => hasAudio && togglePlay(),
    step,
    find: openFind,
    repeat: () => hasAudio && setPanel({ type: 'repeat', n: focusVerse }),
    closeFind: () => (menuOpen ? setMenuOpen(false) : pick ? setPick(null) : setFind(null)),
    busy: tab !== 'read' || !!panel || memorize,
  }
  const times = (n: number) => (n === 0 ? '∞' : toArabicDigits(n))
  // What the mini-player says: the running playback if any, else what ▶ would start.
  const summary = !active
    ? repeat.verseTimes === 1 && (repeat.scope === 'verse' || repeat.rangeTimes === 1)
      ? { verse: 'قراءة البيت', range: 'قراءة النطاق', section: 'قراءة الباب', all: 'قراءة المتن' }[repeat.scope]
      : `${SCOPE_LABEL[repeat.scope]} ×${times(repeat.verseTimes)}`
    : play.stages > 1
      ? `تكرار تراكمي · المرحلة ${toArabicDigits(play.stage + 1)} من ${toArabicDigits(play.stages)}`
      : play.total === 1
      ? play.verseTimes === 1 && play.rangeTimes === 1
        ? 'قراءة البيت'
        : `تكرار البيت ×${times(play.verseTimes)}`
      : play.verseTimes === 1 && play.rangeTimes === 1
        ? 'قراءة متصلة'
        : `${plural(play.total, VERSES)} · كل بيت ×${times(play.verseTimes)}${play.rangeTimes !== 1 ? ` · الدورة ×${times(play.rangeTimes)}` : ''}`

  const panelEl = (() => {
    const close = () => setPanel(null)
    if (panel === 'look')
      return <LookPanel settings={settings} setSettings={setSettings} edition={edition} colors={colors ?? null} fits={fits} verse={focusVerse} canPage={canPage} onClose={close} />
    if (panel === 'index')
      return (
        <Drawer label="الفهرس" onClose={close}>
          <IndexScreen
            edition={edition}
            current={focusVerse}
            notes={notes}
            bookmarks={bookmarks}
            mastered={mastered}
            setBookmarks={setBookmarks}
            markNames={markNames.list}
            sketched={Object.keys(sketches).map(Number)}
            highlights={highlights.list}
            bookNames={books}
            onHighlight={(h) => {
              setSettings((s) => ({ ...s, commentary: h.book }))
              jumpTo(h.n)
              setExplain({ n: h.n, opened: null, key: Date.now() })
            }}
            onJump={jumpTo}
            pages={settings.pageMarks || paged ? (pages ?? null) : null}
          />
        </Drawer>
      )
    if (panel === 'codes') return <CodesSheet onClose={close} />
    if (panel?.type === 'repeat')
      return (
        <RepeatSheet
          edition={edition}
          repeat={repeat}
          setRepeat={setRepeat}
          selected={panel.n}
          timings={timings}
          wird={wird}
          onPickFromText={() => {
            close()
            setMemorize(false)
            setTab('read')
            setPick({ anchor: null, end: null })
          }}
          onStart={(r) => {
            setSelected(panel.n)
            startRepeat(r, panel.n)
            close()
          }}
          onClose={close}
        />
      )
    if (panel?.type === 'verse')
      return (
        <VerseSheet
          n={panel.n}
          edition={edition}
          canPlay={hasAudio && timings.has(panel.n)}
          bookmarked={!!bookmarks[panel.n]}
          onPlayFrom={() => {
            playFrom(panel.n)
            close()
          }}
          onRepeatTimes={(t) => {
            repeatVerse(panel.n, t)
            close()
          }}
          onRepeatSettings={() => {
            setRepeat((r) => ({ ...r, scope: 'verse' }))
            setPanel({ type: 'repeat', n: panel.n })
          }}
          onToggleBookmark={() => toggleBookmark(panel.n)}
          onNote={() => setPanel({ type: 'note', n: panel.n })}
          onMemorize={() => {
            close()
            setMemorize(true)
          }}
          onFlag={() => setPanel({ type: 'flag', n: panel.n })}
          onClose={close}
        />
      )
    if (panel?.type === 'note') return <NoteSheet n={panel.n} edition={edition} notes={notes} setNotes={setNotes} onClose={close} />
    if (panel?.type === 'card' && colors) return <CardReportSheet n={panel.n} open={panel.open} colors={colors} edition={edition} mode={panel.mode} onClose={close} />
    if (panel?.type === 'flag') return <FlagSheet n={panel.n} edition={edition} reciter={reciter} playState={play} onClose={close} />
    if (panel?.type === 'twins') return <TwinsSheet n={panel.n} edition={edition} twins={twins.get(panel.n) ?? []} onJump={jumpTo} onClose={close} />
    return null
  })()

  // Sketch note: the drawing tools sit under the verse, where the action bar was.
  const sketchEl =
    drawing != null && tab === 'read' && !panel && !memorize ? (
      <SketchEditor
        key={drawing}
        sketch={sketches[drawing]}
        onCancel={() => setDrawing(null)}
        onSave={(strokes) => {
          setSketches((all) => {
            const next = { ...all }
            if (strokes.length) next[drawing] = { strokes, at: Date.now() }
            else delete next[drawing]
            return next
          })
          setDrawing(null)
        }}
      />
    ) : null

  const barEl =
    bar != null && tab === 'read' && !panel && !pick && !memorize ? (
      <VerseBar
        key={bar}
        n={bar}
        canPlay={hasAudio && timings.has(bar)}
        mark={bookmarks[bar] ? markSlot(bookmarks[bar].color) : null}
        markNames={markNames.list}
        hasSketch={!!sketches[bar]}
        twins={settings.twins ? (twins.get(bar)?.length ?? 0) : 0}
        onPlayFrom={() => {
          setBar(null)
          playFrom(bar)
        }}
        onRepeatFrom={() => {
          setBar(null)
          setPick({ anchor: bar, end: null })
        }}
        onMark={(slot) => setMark(bar, slot)}
        onSketch={() => {
          setBar(null)
          setDrawing(bar)
        }}
        onNote={() => {
          setBar(null)
          setPanel({ type: 'note', n: bar })
        }}
        onTwins={() => {
          setBar(null)
          setPanel({ type: 'twins', n: bar })
        }}
        onMore={() => {
          setBar(null)
          setPanel({ type: 'verse', n: bar })
        }}
        onExplain={
          bookId
            ? () => {
                setBar(null)
                setExplain({ n: bar, opened: bar, key: Date.now() })
              }
            : undefined
        }
        onClose={() => setBar(null)}
      />
    ) : null

  // The bars stay while the explanation sheet sits on them.
  const hideBars = immersed && tab === 'read' && !panel && !find && !memorize && !pick && !explainSheet
  const sectionTitle = topSection?.title ?? sectionOf(edition, focusVerse)?.title ?? ''
  const titleSection = topSection ?? sectionOf(edition, focusVerse)
  // Everything the reader shows, for either view of the poem.
  const readerProps: ReaderProps = {
    edition,
    selected,
    playing: active ? play.verse : null,
    notes,
    bookmarks,
    sketches,
    showSketches: settings.sketches,
    drawing,
    mastered,
    scrollTarget: readerTarget,
    colors: settings.colors ? (colors ?? null) : null,
    fits,
    fontSize: settings.fontSize,
    layout: settings.layout,
    look: `${settings.lineHeight}|${settings.font}|${settings.numberStyle}|${settings.bothNumbers}|${settings.colors}|${settings.pageMarks}`,
    bothNumbers: settings.bothNumbers,
    hits: find ? results.hits : null,
    veil: repeat.fade && active && play.verse != null ? { n: play.verse, share: fadeShare(play) } : null,
    slips: slipMarks,
    bar: sketchEl ? { n: drawing!, el: sketchEl } : barEl ? { n: bar!, el: barEl } : null,
    pick: span,
    run: active ? run : null,
    count: active && play.verse != null && play.verseTimes !== 1 ? { n: play.verse, round: play.verseRound, times: play.verseTimes } : null,
    curtain: live && liveKind === 'self' ? { from: live.from, to: live.to, revealed } : null,
    tasmee: live ? { from: live.from, to: live.to } : null,
    onWord: live && tool === 'browse' ? undefined : tapWord,
    onSlip: (n, h, w, rect) => setOpenSlip({ n, h, w, rect }),
    pageStarts: settings.pageMarks ? pageStarts : null,
    explain: explain && explainGroup ? { ...explainGroup, n: explain.opened } : null,
    active: tab === 'read' && !panel && !memorize && !find?.list,
    onFontSize: (fontSize) => setSettings((x) => ({ ...x, fontSize })),
    onTap,
    onMark: setOpenMark,
    onSectionChange: setTopSection,
  }

  return (
    <div
      className={`app${active ? ' has-player' : ''}${live && tab === 'read' ? ' has-tasmee' : ''}${settings.numberStyle === 'plain' ? ' plain-numbers' : ''}${hideBars ? ' immersed' : ''}${find && tab === 'read' ? ' searching' : ''}${panel === 'look' ? ' look-open' : ''}${showStrip ? ' has-strip' : ''}${showSide ? ' side-open' : ''}${sideTucked ? ' side-hidden' : ''}${explainSheet ? ' explain-sheet' : ''}${explaining && showSide ? ' explain-side' : ''}${paged ? ' paged' : ''}${paged && twoPages(screen) ? ' flat' : ''}`}
      style={{
        ['--verse-size' as string]: `${settings.fontSize}px`,
        ['--verse-font' as string]: FONT_FAMILY[settings.font],
        ['--verse-lh' as string]: settings.lineHeight,
      }}
    >
      {tab === 'read' && (
        <header className="topbar">
          {find ? (
            <FindBar
              find={find}
              results={results}
              onChange={(q) => setFind({ q, list: true, at: -1 })}
              onStep={findStep}
              onEnter={() => (results.verse != null ? findJump(results.verse, -1) : findStep(1))}
              onFocus={() => setFind((f) => f && { ...f, list: true })}
              onClose={() => setFind(null)}
            />
          ) : (
            <>
              <button className="icon-btn" onClick={openFind} aria-label="البحث">
                <Search size={21} />
              </button>
              <button className="topbar-title" onClick={() => setPanel('index')} aria-label={`الفهرس — ${sectionTitle}`}>
                <span className="tt-name">
                  <strong>{sectionTitle}</strong>
                  <ChevronDown size={16} className="tt-arrow" aria-hidden="true" />
                </span>
                {titleSection && (
                  <small>
                    {paged && openAt && `${openAt.first === openAt.last ? 'صفحة' : 'صفحتا'} ${toArabicDigits(openAt.first)}${openAt.first === openAt.last ? '' : `–${toArabicDigits(openAt.last)}`} · `}
                    {toArabicDigits(titleSection.start)}–{toArabicDigits(titleSection.end)} · {plural(titleSection.end - titleSection.start + 1, VERSES)}
                  </small>
                )}
              </button>
              <button className="icon-btn" onClick={() => setImmersed(true)} aria-label="إخفاء الأشرطة" title="إخفاء الأشرطة">
                <Maximize2 size={20} />
              </button>
              <button className={`icon-btn${menuOpen ? ' on' : ''}`} onClick={() => setMenuOpen((x) => !x)} aria-expanded={menuOpen} aria-label="القائمة">
                <Menu size={22} />
              </button>
            </>
          )}
          {showStrip && (
            <WirdStrip wird={wirdDue!} onStart={() => startSession(wirdDue!.from, wirdDue!.to)} onHide={() => setWirdHidden({ day: today })} />
          )}
        </header>
      )}
      {tab === 'read' && menuOpen && (
        <div className="menu-layer" onClick={() => setMenuOpen(false)}>
          <div className="top-menu" role="menu" aria-label="القائمة" onClick={(e) => e.stopPropagation()}>
            <button
              role="menuitem"
              onClick={() => {
                setMenuOpen(false)
                openLook()
              }}
            >
              <span className="menu-glyph" aria-hidden="true">
                أ
              </span>
              المظهر
            </button>
            <button role="menuitem" onClick={() => chooseTasmee('listener')}>
              <Ear size={20} />
              <span className="grow">التسميع على مستمع</span>
            </button>
            <button role="menuitem" onClick={() => chooseTasmee('self')}>
              <EyeOff size={20} />
              <span className="grow">التسميع الذاتي</span>
            </button>
            <button
              role="menuitem"
              onClick={() => {
                setMenuOpen(false)
                setPanel('codes')
              }}
            >
              <ListTree size={20} />
              جدول الرموز
            </button>
          </div>
        </div>
      )}
      {tab === 'read' && find?.list && (
        <FindList
          edition={edition}
          find={find}
          results={results}
          onJump={findJump}
          onDismiss={() => setFind((f) => (f?.q.trim() ? { ...f, list: false } : null))}
        />
      )}
      {tab === 'read' && settings.rail && !IOS_APP && !paged && !panel && !memorize && <Rail edition={edition} />}
      {tab === 'read' && pick && pick.end == null && (
        <PickBanner
          pick={pick}
          what={pickFor ? (pickFor === 'self' ? 'التسميع الذاتي' : 'التسميع') : undefined}
          onOther={pickFor ? () => setListening({ kind: pickFor, range: span ?? undefined }) : undefined}
          onCancel={() => setPick(null)}
        />
      )}
      {tab === 'read' && pick && pick.end != null && span && pickFor && (
        <PickBar
          from={span.from}
          to={span.to}
          canPlay
          onStart={() => startTasmee(span, pickFor)}
          onEdit={() => {
            setListening({ kind: pickFor, range: span })
            setPick(null)
          }}
          onCancel={() => setPick(null)}
        />
      )}
      {tab === 'read' && live && !pick && <TasmeeTop
          session={live}
          onLeave={() => setLiveId(null)}
          onCancel={() => {
            setSlipLog((l) => ({ sessions: l.sessions.filter((x) => x.id !== live.id) }))
            setLiveId(null)
            setUndo([])
            setRevealed(new Set())
          }}
        />}
      {tab === 'read' && draft && !pick && !find && (
        <DraftPill session={draft} onResume={() => resumeTasmee(draft.id)} onFinish={() => finishTasmee(draft.id)} onHide={() => setDraftHidden(true)} />
      )}
      {tab === 'read' && pick && pick.end != null && span && !pickFor && (
        <PickBar
          from={span.from}
          to={span.to}
          canPlay={hasAudio}
          onStart={() => {
            const r = pickRepeat()
            setRepeat(r)
            setSelected(r.from)
            startRepeat(r, r.from)
            setPick(null)
          }}
          onEdit={() => {
            setRepeat(pickRepeat())
            setPanel({ type: 'repeat', n: span.from })
            setPick(null)
          }}
          onCancel={() => setPick(null)}
        />
      )}
      {tab === 'read' && settings.backPill && back != null && !find?.list && !pick && (
        <span className="back-pill">
          <button
            className="back-go"
            onClick={() => {
              setFollowing(false)
              setScrollTarget({ n: back, key: Date.now() })
              setBack(null)
            }}
          >
            <Undo2 size={15} /> رجوع إلى البيت {toArabicDigits(back)}
          </button>
          <button className="x" onClick={() => setBack(null)} aria-label="إخفاء">
            <X size={15} />
          </button>
        </span>
      )}

      {tab === 'read' && liteNote && back == null && !find?.list && !pick && (
        <span className="back-pill lite-note" role="status">
          <button className="back-go" onClick={() => { setLiteNote(false); setTab('settings') }}>
            فُعّل الوضع الخفيف ليكون التمرير أسلس
          </button>
          <button className="x" onClick={() => setLiteNote(false)} aria-label="إخفاء">
            <X size={15} />
          </button>
        </span>
      )}

      <div inert={tab !== 'read'}>
        {paged ? (
          <PageReader
            {...readerProps}
            pages={pages!}
            screen={screen}
            bookLook={settings.bookLook}
            barless={hideBars}
            bars={`${active}|${!!live}|${showStrip}|${!!find}|${!!draft && !pick}`}
            beside={explaining && showSide}
            sheet={explainSheet}
            onOpen={onOpen}
            onHandTurn={onHandTurn}
          />
        ) : (
          <Reader {...readerProps} />
        )}
      </div>
      {tab === 'plan' && (
        <div className="tab-page">
        <Suspense fallback={null}>
        <PlanScreen
          edition={edition}
          mastered={mastered}
          weak={weak}
          plan={plan}
          setPlan={setPlan}
          onStartSession={startSession}
          onFreeSession={() => setMemorize(true)}
          onJump={jumpTo}
          calendar={settings.calendar ?? 'hijri'}
          extra={
            <PracticeGroup>
              <QuizRow due={dueCount} onOpen={() => { if (active) player.stop(); setQuizzing(true) }} />
              <ListenerCard
                sessions={slipLog.sessions.filter((s) => s.editionId === edition.id && !isDraft(s)).length}
                drafts={slipLog.sessions.filter((s) => s.editionId === edition.id && isDraft(s)).length}
                onOpen={() => { if (active) player.stop(); setListening({}) }}
              />
            </PracticeGroup>
          }
        />
        </Suspense>
        </div>
      )}
      {tab === 'settings' && (
        <div className="tab-page">
        <SettingsScreen
          hasColors={!!colors}
          onLook={openLook}
          settings={settings}
          setSettings={setSettings}
          manifest={manifest}
          editionId={editionId}
          reciterId={reciterId}
          reciters={reciters}
          edition={edition}
          reciter={reciter}
          lite={lite}
          listener={
            <>
            <MarkNamesSettings names={markNames.list} setNames={(list) => setMarkNames({ list })} />
            <ListenerSettings
              types={slipTypes.list}
              setTypes={(list) => setSlipTypes({ list })}
              showMarks={settings.slipMarks}
              setShowMarks={(slipMarks) => setSettings((x) => ({ ...x, slipMarks }))}
              marked={markedSessions}
              onClearMarks={() => setSlipLog((l) => ({ sessions: l.sessions.map((s) => ({ ...s, shown: false })) }))}
            />
            </>
          }
        />
        </div>
      )}

      {explaining && (wide ? showSide : true) && (
        <Suspense fallback={null}>
        <ExplainPanel
          edition={edition}
          books={books}
          bookId={bookId!}
          onBook={(commentary) => setSettings((s) => ({ ...s, commentary }))}
          target={explain!}
          side={wide}
          onGroup={setExplainGroup}
          onGo={(n) => setExplain({ n, opened: null, key: Date.now() })}
          onClose={closeExplain}
          look={{ font: settings.exFont, size: settings.exSize, line: settings.exLine }}
          onLook={(l) => setSettings((s) => ({ ...s, exFont: l.font ?? s.exFont, exSize: l.size ?? s.exSize, exLine: l.line ?? s.exLine }))}
          highlights={highlights.list}
          setHighlights={setHighlights}
        />
        </Suspense>
      )}
      {showSide && !explaining && (
        <SidePanel
          n={selected ?? focusVerse}
          edition={edition}
          colors={colors ?? null}
          note={notes[selected ?? focusVerse] ?? ''}
          twins={settings.twins ? (twins.get(selected ?? focusVerse) ?? []) : null}
          onNote={() => setPanel({ type: 'note', n: selected ?? focusVerse })}
          onJump={jumpTo}
          onHide={() => setSettings((s) => ({ ...s, sideHidden: true }))}
        />
      )}
      {sideTucked && (
        <button
          className="side-tab"
          aria-label="إظهار تفاصيل البيت"
          title="إظهار تفاصيل البيت"
          onClick={() => setSettings((s) => ({ ...s, sideHidden: false }))}
        >
          <PanelLeftOpen size={20} />
        </button>
      )}

      {tab === 'read' && active && !following && settings.autoScroll && play.verse != null && !pick && (
        <button
          className="follow-pill"
          onClick={() => {
            setFollowing(true)
            setScrollTarget({ n: play.verse!, key: Date.now() })
          }}
        >
          <LocateFixed size={16} /> العودة إلى البيت المقروء
        </button>
      )}

      {hideBars && (
        <button className="bars-show" onClick={() => setImmersed(false)} aria-label="إظهار الأشرطة">
          <ChevronUp size={22} />
        </button>
      )}
      <div className="bottom-dock">
        {tab === 'read' && live && (
          <TasmeeBar
            types={types}
            active={activeType}
            onActive={setSlipType}
            tool={tool}
            onTool={(t) => {
              setTool(t)
              if (t !== 'browse') setBar(null)
            }}
            onEditTypes={() => setTypesOpen(true)}
            canUndo={undo.length > 0}
            onUndo={undoTasmee}
            onFinish={() => finishTasmee(live.id)}
          />
        )}
        {(active || switching) && (
          <MiniPlayer
            state={switching ? { ...play, status: 'loading' } : play}
            verse={play.verse ?? switching?.at ?? null}
            reciterName={reciters.find((r) => r.id === reciterId)?.name ?? ''}
            reciters={reciters}
            reciterId={reciterId ?? ''}
            onReciter={chooseReciter}
            summary={summary}
            repeatTimes={play.verseTimes}
            onOpen={() => setMemorize(true)}
            onPlay={togglePlay}
            onStep={playerStep}
            onCycleRepeat={cycleRepeat}
            onRepeatMore={() => setPanel({ type: 'repeat', n: focusVerse })}
            onStop={() => player.stop()}
          />
        )}
        <nav className="tabbar" style={{ ['--tab-i' as string]: Math.max(0, TABS.findIndex(([id]) => id === tab)) }}>
          <span className="tab-oval" aria-hidden="true" />
          {TABS.map(([id, label, Icon]) => (
            <button key={id} className={tab === id ? 'on' : ''} onClick={() => goTab(id)} aria-current={tab === id ? 'page' : undefined}>
              <Icon size={23} strokeWidth={tab === id ? 2.2 : 1.7} />
              <span>{label}</span>
            </button>
          ))}
        </nav>
      </div>

      {memorize && (
        <Memorize
          edition={edition}
          state={play}
          verse={focusVerse}
          repeat={repeat}
          hide={settings.hide}
          mastered={mastered}
          colors={settings.memorizeColors ? (colors ?? null) : null}
          onMark={setOpenMark}
          canPlay={hasAudio}
          peek={liveKind === 'self' && !!live}
          onHide={(hide) => setSettings((s) => ({ ...s, hide }))}
          onClose={() => setMemorize(false)}
          onPlay={togglePlay}
          onStep={step}
          onStop={() => (active ? player.stop() : setMemorize(false))}
          onReplay={() => (active ? player.replay() : hasAudio && startQueue(focusVerse, focusVerse, focusVerse, { verseTimes: 1, rangeTimes: 1 }))}
          onOpenRepeat={() => setPanel({ type: 'repeat', n: focusVerse })}
          onSpeed={(speed) => setRepeat((r) => ({ ...r, speed }))}
          onFade={() => setRepeat((r) => ({ ...r, fade: !r.fade }))}
          onMastered={(n, yes) => {
            grade(n, yes)
            if (yes) step(1)
          }}
        />
      )}

      {quizzing && (
        <Quiz
          edition={edition}
          mastered={mastered}
          weak={weak}
          twins={twins}
          at={selected ?? verseRange(edition).from}
          wird={wirdDue}
          onGrade={grade}
          onJump={jumpTo}
          onClose={() => setQuizzing(false)}
        />
      )}

      {typesOpen && (
        <Sheet title="أنواع الأخطاء" onClose={() => setTypesOpen(false)}>
          <SlipTypesEditor types={slipTypes.list} setTypes={(list) => setSlipTypes({ list })} />
        </Sheet>
      )}
      {draftAsk && (() => {
        const d = slipLog.sessions.find((x) => x.id === draftAsk.draft)
        if (!d) return null
        const { range, kind } = draftAsk
        return (
          <DraftAsk
            session={d}
            onResume={() => {
              setDraftAsk(null)
              resumeTasmee(d.id)
            }}
            onFinish={() => {
              setDraftAsk(null)
              finishTasmee(d.id, false)
              startTasmee(range, kind, true)
            }}
            onDelete={() => {
              setDraftAsk(null)
              setSlipLog((l) => ({ sessions: l.sessions.filter((x) => x.id !== d.id) }))
              startTasmee(range, kind, true)
            }}
            onBack={() => setDraftAsk(null)}
          />
        )
      })()}
      {listening && (
        <Listener
          key={listening.report ?? 'setup'}
          edition={edition}
          types={slipTypes.list}
          log={slipLog}
          setLog={setSlipLog}
          at={selected ?? verseRange(edition).from}
          wird={wirdDue}
          hasAudio={hasAudio}
          report={listening.report}
          range={listening.range}
          kind={listening.kind}
          onStart={startTasmee}
          onPickText={(kind) => {
            setListening(false)
            goTab('read')
            chooseTasmee(kind)
          }}
          onResume={resumeTasmee}
          onRepeat={repeatVerses}
          onClose={() => setListening(false)}
        />
      )}

      {panelEl}
      {openMark && colors && (
        <ColorCard
          open={openMark}
          colors={colors}
          onClose={() => setOpenMark(null)}
          onReport={(mode) => {
            setPanel({ type: 'card', n: verseOfMark(colors, openMark.mark), open: openMark, mode })
            setOpenMark(null)
          }}
        />
      )}
      {openSlip && (() => {
        const look = slipMarks?.get(openSlip.n)?.[openSlip.h]?.get(openSlip.w)
        const v = edition.verses.find((x) => x.n === openSlip.n)
        if (!look || !v) return null
        return (
          <SlipCard
            word={words(v[openSlip.h])[openSlip.w] ?? ''}
            look={look}
            session={slipLog.sessions.find((x) => x.id === look.sid)}
            rect={openSlip.rect}
            onFixed={() => setSlipLog((l) => fixSlip(l, look.sid, openSlip))}
            onClose={() => setOpenSlip(null)}
          />
        )
      })()}
    </div>
  )
}
