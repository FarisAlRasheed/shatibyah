# Performance on low and mid-range phones

Tested 2026-11-30 on the production build (`npm run build` + `vite preview`), in headless Chrome
with a phone screen (390×844, 2× pixels, touch) and the CPU slowed 4×, 6× and 10×.
On this Mac, 4–6× is about a mid-range Android phone and 10× is about a cheap one.
Network was 4G-like, plus one run on slow 3G. The script is kept outside the repo; it can be re-run.

## Results

| Feature | 4× (mid) | 6× | 10× (low) | Verdict |
|---|---|---|---|---|
| First open, verse on screen | 0.75 s | 0.81 s | 0.99 s | good |
| First open on slow 3G | — | 3.3 s | — | acceptable |
| Re-open (cached) | 0.16 s | 0.23 s | 0.40 s | good |
| Half-line fitting finished (first open only) | 1.6 s | 1.3 s | 1.8 s | OK, but redone after every update |
| Scrolling, 6 hard flicks | 60 fps, 0 janky frames | 60 fps, worst 34 ms | p95 33 ms, worst 50 ms | good |
| Tap a verse (verse bar) | 15 ms | 17 ms | 27 ms | excellent |
| Open the explanation | ~25 ms of work | | 37 ms of work | excellent |
| Play from a verse, 10 s of playback | 86 ms script in total at 6× | | 133 ms in total | excellent |
| **Typing in search** (4 letters) | longest freeze 100 ms | 167 ms | **283 ms** | **weak** |
| **Open the index (الفهرس)** | 91 ms | 138 ms | **239 ms** (171 ms layout) | **weak** |
| Switch to الحفظ / الإعدادات | 50 / 38 ms | 67 / 58 ms | 113 / 97 ms | fine |
| Jump to a far chapter | 42 ms | 63 ms | 102 ms | fine |
| Memory (JS heap) | 5–6 MB | | | excellent |
| DOM size while reading | ~800 nodes (only ~24 verses drawn) | | | excellent |

What already works well: the reader draws only the verses near the screen (`virtual.ts`),
scroll handlers are passive and batched per frame, and the half-line fitting runs in small
pieces with pauses, so it never freezes the page.

## What the test could not measure

- **The glass blur on the bars** (`backdrop-filter` in `bars.css` and `styles.css`, 6 places).
  The blur is redrawn on every scroll frame over moving text. Headless Chrome does not show GPU
  cost, and this is the most common cause of scroll jank on cheap Android phones.
- The real Android WebView and iPhone WKWebView. One check on a real cheap Android phone is
  still needed before release.

## Problems and fixes, most useful first

1. **Glass blur on weak phones.** Add a "light mode for weak phones" that turns blur off and uses
   a solid, slightly see-through background instead. Turn it on by itself when the phone looks
   weak (`navigator.hardwareConcurrency <= 4` or `navigator.deviceMemory <= 4`), with a switch in
   الإعدادات. Small change, mostly CSS.
2. **Search freezes while typing** (up to 283 ms per letter on a cheap phone). Each letter searches
   all verses, works out highlight positions for every match, draws up to 100 result rows and
   repaints the reader's highlights at once. Fix: let React finish typing first
   (`useDeferredValue` on the query), draw the first ~30 rows and the rest on scroll, and work out
   highlight positions only for verses that are drawn. Expected: under 50 ms per letter.
3. **App size.** The Android APK is 152 MB, almost all audio (69 MB per reciter, MP3 56 kbps mono).
   Cheap phones are often short on storage. Options: re-encode to AAC/Opus at ~32 kbps mono
   (speech stays clear, about half the size), or ship one reciter and download the second
   inside the app.
4. **Opening the index** draws all 84 chapter rows at once (~970 nodes, 171 ms layout at 10×).
   Fix: `content-visibility: auto` on the rows, or draw the rows below the screen a moment later.
5. **Half-line fitting is redone after every app update.** Its cache key includes the app
   version (`kashida.ts`), so after each update every user pays ~1–2 s of background work on
   first open. Fix: key on the edition text, font and `ALGO` only.
6. **One 454 KB script** (141 KB compressed) is read on every start. Load الحفظ, الإعدادات,
   التسميع, the quiz and the sketch screens only when opened (`React.lazy`). Saves start time on
   slow phones.
7. **Fonts.** Checked on building: nothing to fix. The offline cache already holds only `.woff2`,
   and a browser downloads a font only when text on screen uses it.

## Plan (agreed 2026-11-30)

Rule from the user: a fix that helps every phone is for everyone; a fix that costs strong phones
something (the look, the motion) is only in light mode.

For everyone (no visible change on strong phones):
- Search (2), the index (4), the fitting cache (5), loading screens when opened (6), fonts (7).

Light mode only («الوضع الخفيف»):
- No glass blur: solid bars.
- Shorter or no slide/rise animations for sheets, menus and the verse bar.
- No soft shadows under floating pills.

Detector:
- Setting in الإعدادات with three choices: تلقائي (default), مفعّل, متوقف.
- تلقائي turns light mode on when the phone reports 4 cores or fewer, or 3 GB of memory or less
  (`navigator.deviceMemory`, given by Android). iPhones report neither reliably, so on iPhone
  تلقائي relies on the second check only.
- Second check, every phone: during the first scrolls of the reader, count frames slower than
  50 ms. If many are slow, switch light mode on and say so once in a small note.

Second reciter (3): ship the native apps with one reciter and download the second inside the app
from the Vercel site, where its files are already published. No database needed: they are plain
files. See the open questions in chat before building.

## Done (2026-11-30, not committed yet)

- `src/lite.ts`, `src/lite.css`: light mode, the detector (Android memory/cores; 150 timed scroll
  frames, weak when 20% or more are over 34 ms; verdict kept in `shatibiyyah:liteProbe`), the
  one-time note, and الإعدادات ← الأداء ← الوضع الخفيف (تلقائي / مفعّل / متوقف, «إعادة الفحص»).
- Search (`Find.tsx`): deferred search, highlight positions worked out per drawn verse, list drawn
  25 rows at a time. A typed verse number still reacts at once.
- Index: `content-visibility` on the chapter rows (`.index-list`).
- Fitting cache (`kashida.ts`): keyed on a fingerprint of the text, not the app version; old
  entries are removed.
- `PlanScreen` and `Explain` load when first opened (preloaded when the app is idle); the plan
  hooks moved to `planHooks.ts`.

Measured after, same test:

| | 6× before → after | 10× before → after |
|---|---|---|
| Search: longest freeze while typing | 183 → 67 ms | 283 → 117 ms |
| Search: blocked time over 4 letters | 344 → 50 ms | 565 → 131 ms |
| Index, first open | 133 → 152 ms (noise) | 239 → 214 ms |
| Index, later opens | — | 67 → 50 ms |
| Switch to الحفظ | 65 → 23 ms | 113 → 34 ms |
| Start, scrolling, playback | unchanged | unchanged |

The index's first open stays ~200 ms at 10×: it is the first drawing of the chapter-title font,
once per visit. The detector was checked both ways in headless Chrome (smooth → stays off;
forced slow frames → turns on, blur gone, note shown). Still to do: try on a real cheap Android.
