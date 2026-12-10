// Light mode («الوضع الخفيف») for weak phones: no glass blur, no motion, no soft shadows.
// Only things that cost strong phones some of the look live here; fixes that help every phone
// are made for everyone (see PERF-PLAN.md).
//
// «تلقائي» (the default) decides by itself, in two ways:
// 1. What the phone says about itself. Android's browser reports its memory and cores; a phone
//    with 3 GB or less, or 4 cores or fewer, is taken as weak. iPhones do not report these
//    honestly, so they are left to the second check.
// 2. How scrolling goes. The first few long scrolls of the reader are timed frame by frame; if a
//    good share of frames come late, the phone is weak in practice and light mode comes on (with
//    a note, once). The verdict is kept, so the check runs only until it has decided.
import { useEffect, useState } from 'react'

export type LiteSetting = 'auto' | 'on' | 'off'

const PROBE_KEY = 'shatibiyyah:liteProbe'
const SLOW_FRAME = 34 // ms: two frames or more at 60 Hz
const FRAMES_NEEDED = 150 // scrolling frames to look at before deciding (a few seconds of scrolling)
const SLOW_SHARE = 0.2 // this share of slow frames or more means weak

type Probe = { slow: boolean; at: number }

function readProbe(): Probe | null {
  try {
    return JSON.parse(localStorage.getItem(PROBE_KEY) ?? 'null')
  } catch {
    return null
  }
}

function writeProbe(p: Probe) {
  try {
    localStorage.setItem(PROBE_KEY, JSON.stringify(p))
  } catch {
    /* storage blocked: the check runs again next time */
  }
}

/** What the phone reports about itself says it is weak (Android only; see above). */
export function hardwareWeak(): boolean {
  if (typeof navigator === 'undefined' || !/Android/i.test(navigator.userAgent)) return false
  const memory = (navigator as Navigator & { deviceMemory?: number }).deviceMemory
  const cores = navigator.hardwareConcurrency
  return (memory != null && memory <= 3) || (cores != null && cores > 0 && cores <= 4)
}

/** Why «تلقائي» chose what it chose, for the settings screen. */
export type LiteReason = 'hardware' | 'scrolling' | 'strong' | 'unknown'

function autoReason(): LiteReason {
  if (hardwareWeak()) return 'hardware'
  const p = readProbe()
  return p ? (p.slow ? 'scrolling' : 'strong') : 'unknown'
}

/**
 * Whether light mode is on now, and why. Puts `lite` on <html> for the CSS, and in «تلقائي»
 * times the reader's scrolling until it can decide. `onAutoOn` runs once, when the scrolling
 * check turns light mode on by itself.
 */
export function useLiteMode(setting: LiteSetting, onAutoOn: () => void) {
  const [reason, setReason] = useState<LiteReason>(autoReason)
  const on = setting === 'on' || (setting === 'auto' && (reason === 'hardware' || reason === 'scrolling'))

  useEffect(() => {
    document.documentElement.classList.toggle('lite', on)
  }, [on])

  useEffect(() => {
    if (setting !== 'auto' || reason !== 'unknown') return
    let frames = 0
    let slow = 0
    let last = 0
    let raf = 0
    let quiet = 0
    let done = false
    const tick = (t: number) => {
      if (last) {
        const dt = t - last
        // A gap far longer than a slow frame is the page being hidden or idle, not jank.
        if (dt < 500) {
          frames++
          if (dt > SLOW_FRAME) slow++
        }
      }
      last = t
      if (frames >= FRAMES_NEEDED) return decide()
      raf = requestAnimationFrame(tick)
    }
    const decide = () => {
      done = true
      const isSlow = slow / frames >= SLOW_SHARE
      writeProbe({ slow: isSlow, at: Date.now() })
      setReason(isSlow ? 'scrolling' : 'strong')
      if (isSlow) onAutoOn()
    }
    // Time frames only while the page is being scrolled, and stop shortly after it rests.
    const onScroll = () => {
      if (done) return
      if (!raf) {
        last = 0
        raf = requestAnimationFrame(tick)
      }
      clearTimeout(quiet)
      quiet = window.setTimeout(() => {
        cancelAnimationFrame(raf)
        raf = 0
      }, 150)
    }
    window.addEventListener('scroll', onScroll, { passive: true })
    return () => {
      window.removeEventListener('scroll', onScroll)
      cancelAnimationFrame(raf)
      clearTimeout(quiet)
    }
  }, [setting, reason]) // eslint-disable-line react-hooks/exhaustive-deps

  /** Forget the scrolling verdict and check again (from the settings screen). */
  const recheck = () => {
    try {
      localStorage.removeItem(PROBE_KEY)
    } catch {
      /* nothing kept */
    }
    setReason(autoReason())
  }

  return { on, reason, recheck }
}
