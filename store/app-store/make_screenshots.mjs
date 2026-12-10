// Frames the raw simulator screenshots in raw/ with an Arabic caption, at App Store sizes.
// Run from the repo root:  node store/app-store/make_screenshots.mjs
// Needs Playwright's Chromium (any `npx playwright` install). Output: store/app-store/screenshots/<set>/NN.png
import { createRequire } from 'node:module'
import { readFileSync, mkdirSync, readdirSync } from 'node:fs'
import { join, dirname } from 'node:path'
import { fileURLToPath } from 'node:url'
import { homedir } from 'node:os'

const here = dirname(fileURLToPath(import.meta.url))
const root = join(here, '../..')

// Find playwright: local node_modules first, then the npx cache.
function loadPlaywright() {
  const tries = [join(root, 'node_modules')]
  const npx = join(homedir(), '.npm/_npx')
  try { for (const d of readdirSync(npx)) tries.push(join(npx, d, 'node_modules')) } catch {}
  for (const dir of tries) {
    try { return createRequire(join(dir, 'x.js'))('playwright') } catch {}
  }
  throw new Error('Playwright not found. Run: npx playwright install chromium')
}
const { chromium } = loadPlaywright()

const font = (pkg, file) => `data:font/woff2;base64,${readFileSync(join(root, 'node_modules/@fontsource', pkg, 'files', file)).toString('base64')}`
const SANS = font('ibm-plex-sans-arabic', 'ibm-plex-sans-arabic-arabic-600-normal.woff2')
const SANS_BOLD = font('ibm-plex-sans-arabic', 'ibm-plex-sans-arabic-arabic-700-normal.woff2')
const AMIRI = font('amiri', 'amiri-arabic-700-normal.woff2')

// Order = order on the store. [raw file, headline, sub line, dark frame?]
const PHONE = [
  ['p69-03-colors', 'متن الشاطبية كما في المطبوع', 'رموز القرّاء بالأحمر، وكلمات القرآن بالأخضر'],
  ['p69-06-player', 'استمع بصوتين كاملين', 'داخل التطبيق، دون اتصال، والشاشة مقفلة'],
  ['p69-05-repeat', 'تكرار مفصّل', 'بيت أو نطاق أو باب، بالعدد والمهلة'],
  ['p69-08-plan', 'خطة حفظ بورد يومي', 'مع الاختبار والتسميع والمراجعة'],
  ['p69-04-word', 'المس الكلمة لتعرفها', 'السورة والآية لكل كلمة قرآنية'],
  ['p69-07-wafi', 'شرح «الوافي» لكل بيت', 'يُفتح دون أن يحجب القراءة'],
  ['p69-02-index', 'فهرس الأبواب', 'وتابع من حيث توقفت'],
  ['p69-09-dark', 'مظهر داكن مريح للعين', 'وفاتح وورقي', true],
]
const PAD = [
  ['ipad-01-reader', 'متن الشاطبية على الآيباد', 'الشطران متقابلان، والرموز ملوّنة'],
  ['ipad-02-wafi', 'شرح «الوافي» بجانب المتن', 'الأبيات المشروحة معًا تُظلَّل معًا'],
  ['ipad-03-dark', 'مظهر داكن مريح للعين', 'وفاتح وورقي', true],
]

const SETS = [
  { name: 'iphone-6.9', w: 1320, h: 2868, items: PHONE },
  { name: 'iphone-6.3', w: 1206, h: 2622, items: PHONE },
  { name: 'ipad-13', w: 2064, h: 2752, items: PAD },
]

function page(set, [raw, title, sub, dark]) {
  const img = `data:image/png;base64,${readFileSync(join(here, 'raw', raw + '.png')).toString('base64')}`
  const ipad = set.name.startsWith('ipad')
  const u = set.w / 100 // 1% of width
  const shotW = ipad ? set.w * 0.84 : set.w * 0.8
  const bg = dark ? 'linear-gradient(180deg,#1b2a22 0%,#0f1813 100%)' : 'linear-gradient(180deg,#fbf6ea 0%,#efe3c8 100%)'
  const ink = dark ? '#f1e6c8' : '#2a2418'
  const accent = dark ? '#d8b56a' : '#8a6d3b'
  return `<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>
@font-face{font-family:Sans;src:url(${SANS});font-weight:600}
@font-face{font-family:Sans;src:url(${SANS_BOLD});font-weight:700}
@font-face{font-family:Amiri;src:url(${AMIRI});font-weight:700}
*{margin:0;box-sizing:border-box}
html,body{width:${set.w}px;height:${set.h}px;overflow:hidden}
body{background:${bg};display:flex;flex-direction:column;align-items:center;font-family:Sans}
.top{padding-top:${(ipad ? 5 : 9) * u}px;text-align:center}
h1{font-family:Amiri;font-weight:700;color:${accent};font-size:${(ipad ? 5.6 : 8.4) * u}px;line-height:1.35}
p{color:${ink};opacity:.82;font-weight:600;font-size:${(ipad ? 2.6 : 4.3) * u}px;margin-top:${u}px}
.shot{margin-top:${(ipad ? 4 : 6) * u}px;width:${shotW}px;border-radius:${(ipad ? 2.6 : 6.5) * u}px;overflow:hidden;
  box-shadow:0 ${2 * u}px ${6 * u}px rgba(0,0,0,${dark ? 0.55 : 0.18}),0 0 0 ${0.35 * u}px ${dark ? '#3a4a40' : '#d9c9a5'}}
.shot img{display:block;width:100%}
</style></head><body><div class="top"><h1>${title}</h1><p>${sub}</p></div><div class="shot"><img src="${img}"></div></body></html>`
}

// Uses installed Google Chrome if Playwright's own browser is missing.
const browser = await chromium.launch().catch(() => chromium.launch({ channel: 'chrome' }))
for (const set of SETS) {
  const out = join(here, 'screenshots', set.name)
  mkdirSync(out, { recursive: true })
  const ctx = await browser.newContext({ viewport: { width: set.w, height: set.h }, deviceScaleFactor: 1 })
  const tab = await ctx.newPage()
  for (const [i, item] of set.items.entries()) {
    await tab.setContent(page(set, item), { waitUntil: 'load' })
    await tab.evaluate(() => document.fonts.ready)
    const file = join(out, `${String(i + 1).padStart(2, '0')}-${item[0].replace(/^(p69|ipad)-\d+-/, '')}.png`)
    // JPEG-free PNG with no alpha: Apple rejects transparency, so screenshot with omitBackground false.
    await tab.screenshot({ path: file, omitBackground: false })
    console.log(file)
  }
  await ctx.close()
}
await browser.close()
