// Recitation check: line up what the recognizer heard against the known bayt (RECITE-PLAN.md).
// Used by the phase 0 scorer on the Mac, the Mac test page, and later the lab app on the phones.
//
// The line-up is done letter by letter, not word by word: the recognizer often joins words that are
// joined in recitation (wasl), e.g. «الاخرى في اختلافهما» → «لخرافختلافهما», or splits one word in
// two. Lining up letters handles any joining or splitting, so a wrong word cannot pull its
// neighbours with it. Each bayt word is then judged by how many of its own letters were heard.

export type Mark = 'ok' | 'wrong' | 'skipped' | 'pending'

export interface WordResult {
  word: string        // the bayt word as written in the edition
  mark: Mark
  heard?: string      // the heard letters lined up with this word
  similarity: number  // 0..1: letters matched / (word letters + letters inserted inside it)
}

export interface MatchResult {
  words: WordResult[]
  extra: string[]     // heard pieces that fall between bayt words
  reached: number     // live mode: how many bayt words have been reached so far
}

// Harakat, Qur'anic marks, superscript alef, tatweel.
const MARKS = /[ؐ-ًؚ-ٰٟۖ-ۭ࣓-ࣿـ]/g
const NOT_LETTER = /[^ء-ي\s]/g

export function normalize(s: string): string {
  return s
    .replace(MARKS, '')
    .replace(/[أإآٱ]/g, 'ا')
    .replace(/ى/g, 'ا')     // alif maqsura is said as alef; recognizers write either
    .replace(/ة/g, 'ه')
    .replace(/ؤ/g, 'و')
    .replace(/ئ/g, 'ي')
    .replace(/ء/g, '')
    .replace(/اا+/g, 'ا')   // رءا / رأا / راا: the hamza seat is spelt many ways
    .replace(NOT_LETTER, ' ')
    .replace(/\s+/g, ' ')
    .trim()
}

export const words = (s: string) => normalize(s).split(' ').filter(Boolean)

function editDistance(a: string, b: string): number {
  if (a === b) return 0
  let prev = Array.from({ length: b.length + 1 }, (_, j) => j)
  for (let i = 1; i <= a.length; i++) {
    const cur = [i]
    for (let j = 1; j <= b.length; j++) {
      cur[j] = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1))
    }
    prev = cur
  }
  return prev[b.length]
}

export function similarity(a: string, b: string): number {
  const len = Math.max(a.length, b.length)
  return len === 0 ? 1 : 1 - editDistance(a, b) / len
}

export const OK_AT = 0.7      // a word with at least this share of its letters heard counts as said
const SKIP_AT = 0.67          // a word with at least this share of its letters missing counts as skipped

/**
 * @param partial live mode: the recitation may not be finished. Bayt words after the last one
 *   reached are 'pending' instead of 'skipped', and the last two words reached stay 'pending'
 *   unless already right (they may still be being said), so a word never flashes red mid-word.
 * @param audioSeconds live mode: how much audio was heard. On very short audio a recognizer given
 *   the bayt as a prompt sometimes jumps ahead and writes words not said yet; nobody recites faster
 *   than LETTERS_PER_SECOND, so bayt words beyond that point are not considered yet.
 */
export const LETTERS_PER_SECOND = 10

export function match(expectedText: string, heardText: string, partial = false, audioSeconds = Infinity): MatchResult {
  const shown = expectedText.split(/\s+/).filter(w => normalize(w))
  const exp = shown.map(w => normalize(w).replace(/ /g, ''))
  const heardWords = words(heardText)

  // Letters of both sides, with the word each letter belongs to. A "soft" bayt letter may be silent
  // in recitation with wasl: the alef of a word after the first (hamzat al-wasl, «في اختلافهما» is said
  // «فِخْتِلافهما»), and a long vowel at the end of a word whose next word starts with that alef.
  const E: string[] = [], eWord: number[] = [], soft: boolean[] = []
  exp.forEach((w, k) => {
    const nextStartsAlef = exp[k + 1]?.[0] === 'ا'
    for (let c = 0; c < w.length; c++) {
      E.push(w[c]); eWord.push(k)
      soft.push((c === 0 && k > 0 && w[c] === 'ا') || (c === w.length - 1 && nextStartsAlef && 'اوي'.includes(w[c])))
    }
  })
  const H: string[] = [], hWord: number[] = []
  heardWords.forEach((w, k) => { for (const c of w) { H.push(c); hWord.push(k) } })
  let n = E.length
  const m = H.length
  if (partial && Number.isFinite(audioSeconds)) {
    // Cut the bayt at the end of the word holding the last letter that could have been said by now.
    let cap = Math.ceil(audioSeconds * LETTERS_PER_SECOND)
    if (cap < n) { while (cap < n && eWord[cap] === eWord[cap - 1]) cap++; n = cap }
  }

  // Plain edit distance table. A heard letter at a word boundary costs a little less to insert than
  // inside a word, so stray letters prefer to sit between words.
  const W = m + 1
  const cost = new Float64Array((n + 1) * W)
  const move = new Uint8Array((n + 1) * W)   // 1 = match/sub, 2 = bayt letter not heard, 3 = heard letter extra
  for (let i = 1; i <= n; i++) { cost[i * W] = cost[(i - 1) * W] + (soft[i - 1] ? 0.2 : 1); move[i * W] = 2 }
  for (let j = 1; j <= m; j++) { cost[j] = j; move[j] = 3 }
  for (let i = 1; i <= n; i++) {
    for (let j = 1; j <= m; j++) {
      const sub = cost[(i - 1) * W + j - 1] + (E[i - 1] === H[j - 1] ? 0 : soft[i - 1] ? 1.3 : 1)
      const del = cost[(i - 1) * W + j] + (soft[i - 1] ? 0.2 : 1)
      const ins = cost[i * W + j - 1] + 1
      let best = sub, mv = 1
      if (del < best) { best = del; mv = 2 }
      if (ins < best) { best = ins; mv = 3 }
      cost[i * W + j] = best; move[i * W + j] = mv
    }
  }

  // Where the line-up ends on the bayt side. Live: the cheapest end, as the rest is not said yet
  // (ties go to the later end, so a word that was just said is not left pending).
  let endI = n
  if (partial) {
    let best = Infinity
    for (let i = 0; i <= n; i++) {
      if (cost[i * W + m] <= best) { best = cost[i * W + m]; endI = i }
    }
  }

  // Walk back and give each bayt word its counts.
  const matched = new Array(exp.length).fill(0)
  const missing = new Array(exp.length).fill(0)
  const silent = new Array(exp.length).fill(0)   // soft letters not heard: not counted against the word
  const inserted = new Array(exp.length).fill(0)
  const heardOf: string[][] = exp.map(() => [])
  const between: string[] = []
  let i = endI, j = m
  while (i > 0 || j > 0) {
    const mv = i === 0 ? 3 : j === 0 ? 2 : move[i * W + j]
    if (mv === 1) {
      const k = eWord[i - 1]
      if (E[i - 1] === H[j - 1]) matched[k]++
      heardOf[k].unshift(H[j - 1])
      i--; j--
    } else if (mv === 2) {
      if (soft[i - 1]) silent[eWord[i - 1]]++
      else missing[eWord[i - 1]]++
      i--
    } else {
      // An extra heard letter: inside a bayt word if both neighbours on the bayt side are that word.
      const left = i > 0 ? eWord[i - 1] : -1
      const right = i < endI ? eWord[i] : -2
      if (left === right) { inserted[left]++; heardOf[left].unshift(H[j - 1]) } else between.unshift(H[j - 1])
      j--
    }
  }

  const reached = endI === 0 ? 0 : eWord[endI - 1] + 1
  const result: WordResult[] = shown.map((word, k) => {
    const len = Math.max(1, exp[k].length - silent[k])
    const sim = matched[k] / (len + inserted[k])
    const heard = heardOf[k].join('')
    let mark: Mark
    if (partial && k >= reached) mark = 'pending'
    else if (sim >= OK_AT) mark = 'ok'
    else if (partial && k >= reached - 2) mark = 'pending'   // may still be being said
    else if (missing[k] / len >= SKIP_AT) mark = 'skipped'
    else mark = 'wrong'
    return { word, mark, heard: heard || undefined, similarity: sim }
  })
  const extra = between.length >= 3 ? [between.join('')] : []
  return { words: result, extra, reached }
}
