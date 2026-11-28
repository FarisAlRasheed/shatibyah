// Phase 0 scorer: how well each recognizer + match.ts marks the reciter's baits (RECITE-PLAN.md).
// Run (repo root): node lab/recite/phase0/score.ts
// Prints a markdown table and writes lab/recite/_out/details.md (every bayt, every recognizer).
import { readFileSync, writeFileSync, statSync, existsSync } from 'node:fs'
import { match, normalize, similarity } from '../src/match.ts'

const lab = new URL('../', import.meta.url)
const manifest: { n: number; part: string; wav: string; seconds: number; expected: string }[] =
  JSON.parse(readFileSync(new URL('_samples/manifest.json', lab), 'utf8'))

const RUNS: { id: string; label: string; size: string }[] = [
  { id: 'apple', label: 'Apple on-device dictation (ar_SA)', size: 'built into the OS' },
  { id: 'apple-hints', label: 'Apple dictation + bayt words as hints', size: 'built into the OS' },
  { id: 'tiny', label: 'Whisper tiny', size: mb('_models/ggml-tiny.bin') },
  { id: 'base', label: 'Whisper base', size: mb('_models/ggml-base.bin') },
  { id: 'base-prompt', label: 'Whisper base + bayt as prompt', size: mb('_models/ggml-base.bin') },
  { id: 'small', label: 'Whisper small', size: mb('_models/ggml-small.bin') },
  { id: 'small-prompt', label: 'Whisper small + bayt as prompt', size: mb('_models/ggml-small.bin') },
  { id: 'tarteel', label: "Tarteel Whisper base (Qur'an-tuned)", size: '~148 MB as ggml f16' },
  { id: 'tarteel-prompt', label: 'Tarteel Whisper base + bayt as prompt', size: '~148 MB as ggml f16' },
  { id: 'turbo', label: 'Whisper large-v3-turbo (desktop reference)', size: '~1600 MB, too big for a phone' },
]

// Prompt runs also have <id>-skip / <id>-change transcripts, made with the altered bayt as the prompt.
function alt(id: string, kind: string) {
  const out = new Map<string, { text: string; seconds: number }>()
  const f = new URL(`_out/${id}-${kind}.jsonl`, lab)
  if (id.endsWith('-prompt') && existsSync(f)) {
    for (const line of readFileSync(f, 'utf8').split('\n').filter(Boolean)) { const r = JSON.parse(line); out.set(r.file, r) }
  }
  return out
}

function mb(rel: string) {
  const u = new URL(rel, lab)
  return existsSync(u) ? `${Math.round(statSync(u).size / 1e6)} MB` : '?'
}

// Small seeded random, so every run picks the same test words.
let seed = 7
const rand = () => ((seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648)

// A word from some other bayt that looks nothing like any word in this one.
const pool = manifest.flatMap(m => m.expected.split(' ').map(w => ({ w, n: m.n })))
function foreignWord(m: (typeof manifest)[number]) {
  const own = m.expected.split(' ').map(normalize)
  for (;;) {
    const c = pool[Math.floor(rand() * pool.length)]
    const nc = normalize(c.w)
    if (c.n !== m.n && nc.length >= 4 && own.every(o => similarity(o, nc) < 0.5)) return c.w
  }
}
const tests = manifest.map(m => {
  const ws = m.expected.split(' ')
  return {
    skipAt: 1 + Math.floor(rand() * (ws.length - 1)), skipWord: foreignWord(m),
    changeAt: Math.floor(rand() * ws.length), changeWord: foreignWord(m),
  }
})

writeFileSync(new URL('_samples/tests.json', lab), JSON.stringify(manifest.map((m, k) => {
  const ws = m.expected.split(' '), t = tests[k]
  return {
    wav: m.wav,
    skip: [...ws.slice(0, t.skipAt), t.skipWord, ...ws.slice(t.skipAt)].join(' '),
    change: ws.map((w, i) => (i === t.changeAt ? t.changeWord : w)).join(' '),
  }
}), null, 1))

const table: string[] = [
  '| Recognizer | Size | Words marked right | Baits with no false mark | False marks per bayt | Skipped word caught | Changed word caught | Seconds per bayt (Mac M4) |',
  '|---|---|---|---|---|---|---|---|',
]
const partTable: string[] = ['| Recognizer | Usul words right | Farsh words right |', '|---|---|---|']
const details: string[] = ['# Phase 0 details', '', '✅ said · ❌ wrong · ⚪ skipped', '']
const perBayt: Record<number, string[]> = {}

for (const run of RUNS) {
  const file = new URL(`_out/${run.id}.jsonl`, lab)
  if (!existsSync(file)) continue
  const heard = new Map<string, { text: string; seconds: number }>()
  for (const line of readFileSync(file, 'utf8').split('\n').filter(Boolean)) {
    const r = JSON.parse(line); heard.set(r.file, r)
  }
  let ok = 0, total = 0, clean = 0, falseMarks = 0, skipCaught = 0, changeCaught = 0, secs = 0
  const part = { usul: [0, 0], farsh: [0, 0] } as Record<string, number[]>
  manifest.forEach((m, k) => {
    const h = heard.get(m.wav)!
    secs += h.seconds
    const res = match(m.expected, h.text)
    const good = res.words.filter(w => w.mark === 'ok').length
    ok += good; total += res.words.length
    part[m.part][0] += good; part[m.part][1] += res.words.length
    const bad = res.words.length - good
    falseMarks += bad
    if (bad === 0) clean++
    ;(perBayt[m.n] ??= []).push(`- **${run.id}** (${bad} false): ` +
      res.words.map(w => (w.mark === 'ok' ? '✅' : w.mark === 'wrong' ? '❌' : '⚪')).join('') +
      `  \n  heard: ${h.text}`)

    // Pretend the reciter skipped a word: add a word to the expected text that was never said.
    const t = tests[k]
    const ws = m.expected.split(' ')
    const withSkip = [...ws.slice(0, t.skipAt), t.skipWord, ...ws.slice(t.skipAt)].join(' ')
    const hs = alt(run.id, 'skip').get(m.wav) ?? h
    if (match(withSkip, hs.text).words[t.skipAt].mark !== 'ok') skipCaught++
    // Pretend the reciter said a different word: swap one expected word for a foreign one.
    const withChange = ws.map((w, i) => (i === t.changeAt ? t.changeWord : w)).join(' ')
    const hc = alt(run.id, 'change').get(m.wav) ?? h
    if (match(withChange, hc.text).words[t.changeAt].mark !== 'ok') changeCaught++
  })
  const pct = (a: number, b: number) => `${Math.round((100 * a) / b)}%`
  const N = manifest.length
  table.push(`| ${run.label} | ${run.size} | ${pct(ok, total)} | ${clean}/${N} | ${(falseMarks / N).toFixed(1)} | ` +
    `${skipCaught}/${N} | ${changeCaught}/${N} | ${(secs / N).toFixed(2)} |`)
  partTable.push(`| ${run.label} | ${pct(part.usul[0], part.usul[1])} | ${pct(part.farsh[0], part.farsh[1])} |`)
}

for (const m of manifest) {
  details.push(`## ${m.n} (${m.part})`, '', m.expected, '', ...perBayt[m.n], '')
}
writeFileSync(new URL('_out/details.md', lab), details.join('\n'))
console.log(table.join('\n'))
console.log()
console.log(partTable.join('\n'))
