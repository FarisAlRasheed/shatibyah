// Score tools/timing/check_clips.py output: does each verse clip hold its own first and last words, and
// nothing of its neighbours? Run: node tools/timing/check_clips_score.ts <reciter_dir> <check.jsonl>
// Uses the letter-by-letter matcher from the recitation lab (lab/recite/src/match.ts).
import { readFileSync } from 'node:fs'
import { match, words, similarity } from '../../lab/recite/src/match.ts'

const [dir, file] = process.argv.slice(2)
const edition = JSON.parse(readFileSync(new URL('../../data/editions/qasim/edition.json', import.meta.url), 'utf8'))
const text = new Map<number, string>(edition.verses.map((v: any) => [v.n, `${v.a} ${v.b}`]))
const rec = JSON.parse(readFileSync(`${dir}/reciter.json`, 'utf8'))
const conf = new Map<number, number>(rec.verses.map((v: any) => [v.n, v.confidence]))
const heard = new Map<number, string>(readFileSync(file, 'utf8').split('\n').filter(Boolean).map(l => {
  const r = JSON.parse(l); return [r.n, r.text]
}))

const close = (a?: string, b?: string) => !!a && !!b && similarity(a, b) >= 0.75
const problems: string[] = []
let ok = 0, startLate = 0, endEarly = 0, prevBleed = 0, nextBleed = 0
for (const [n, h] of heard) {
  const exp = text.get(n)!
  const r = match(exp, h)
  const ew = words(exp), hw = words(h)
  const first = r.words.slice(0, 2), last = r.words.slice(-1)
  const issues: string[] = []
  if (first.every(w => w.mark !== 'ok')) { startLate++; issues.push('first words missing') }
  if (last.every(w => w.mark !== 'ok')) { endEarly++; issues.push('last word missing') }
  const prev = text.get(n - 1), next = text.get(n + 1)
  if (prev && close(hw[0], words(prev).at(-1)) && !close(hw[0], ew[0])) { prevBleed++; issues.push(`starts with previous verse's «${hw[0]}»`) }
  if (next && close(hw.at(-1), words(next)[0]) && !close(hw.at(-1), ew.at(-1))) { nextBleed++; issues.push(`ends with next verse's «${hw.at(-1)}»`) }
  if (issues.length) problems.push(`| ${n} | ${conf.get(n)} | ${issues.join('; ')} | ${h.slice(0, 70)} |`)
  else ok++
}
console.log(`${dir}: ${heard.size} clips; clean ${ok}; first words missing ${startLate}; last word missing ${endEarly}; ` +
  `previous verse bleeding in ${prevBleed}; next verse bleeding in ${nextBleed}`)
console.log('| verse | confidence | issue | heard |\n|---|---|---|---|')
console.log(problems.join('\n'))
