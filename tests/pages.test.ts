// The page arithmetic (src/book/pages.ts) over the real page data. Run: node tests/pages.test.ts
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { isRight, openAt, openPages, pageOf, rulesOf, turned } from '../src/book/pages.ts'

const { pages } = JSON.parse(readFileSync(new URL('../data/editions/qasim/pages.json', import.meta.url), 'utf8'))
const rules = rulesOf(pages)

// Every verse is on the page whose range holds it.
for (const pg of pages) for (let n = pg.from; n <= pg.to; n++) assert.equal(pageOf(pages, n), pg.page, `verse ${n}`)
assert.equal(pageOf(pages, 0), rules.first)
assert.equal(pageOf(pages, 99999), rules.last)

// Turning from either end shows every page once, in order, and stops at the other end.
for (const two of [false, true]) {
  const seen: number[] = []
  let at: number | null = openAt(rules.first, two, rules)
  let start = at
  while (at != null) {
    seen.push(...openPages(at, two))
    start = at
    at = turned(at, 1, two, rules)
    if (at != null) assert.equal(turned(at, -1, two, rules), start)
  }
  for (const pg of pages) assert.equal(seen.filter((x) => x === pg.page).length, 1, `page ${pg.page}`)
  assert.equal(turned(openAt(rules.first, two, rules), -1, two, rules), null)
  if (two) for (const [i, x] of seen.entries()) assert.equal(isRight(x, rules), i % 2 === 0)
}

// A mushaf opens with page 1 on the right.
const mushaf = { first: 1, last: 604, right: 'odd' as const }
assert.deepEqual(openPages(openAt(2, true, mushaf), true), [1, 2])
assert.deepEqual(openPages(openAt(604, true, mushaf), true), [603, 604])
assert.equal(turned(603, 1, true, mushaf), null)
console.log(`pages: ${pages.length} pages, all checks passed`)
