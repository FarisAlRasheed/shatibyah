// Page arithmetic for anything shown as a book: which page holds an item, and which pages lie open
// together. It knows nothing about verses: an edition's printed pages (pages.json) use it now, and a
// mushaf's pages can use it as they are.

/** One page and the first and last item (verse, ayah…) on it. Pages are in order, without gaps. */
export interface PageSpan {
  page: number
  from: number
  to: number
}

export interface BookRules {
  first: number
  last: number
  /** Which page numbers lie on the right of an open book: even here, odd in the Madinah mushaf. */
  right: 'even' | 'odd'
}

export const rulesOf = (pages: PageSpan[], right: BookRules['right'] = 'even'): BookRules => ({
  first: pages[0].page,
  last: pages[pages.length - 1].page,
  right,
})

/** The page that holds item n; the nearest page when n is outside the book. */
export function pageOf(pages: PageSpan[], n: number): number {
  let lo = 0
  let hi = pages.length - 1
  while (lo < hi) {
    const mid = (lo + hi + 1) >> 1
    if (pages[mid].from <= n) lo = mid
    else hi = mid - 1
  }
  return pages[lo].page
}

export const isRight = (page: number, rules: BookRules) => (page % 2 === 0) === (rules.right === 'even')

/** The first page of what lies open when `page` is in view: itself, or the right page of its pair. */
export const openAt = (page: number, two: boolean, rules: BookRules) => (two && !isRight(page, rules) ? page - 1 : page)

/** The pages in view. A pair at either end of the book can hold a number outside first…last. */
export const openPages = (start: number, two: boolean) => (two ? [start, start + 1] : [start])

/** Where turning by `d` leads (the first page of what will lie open), or null at the ends of the book. */
export function turned(start: number, d: 1 | -1, two: boolean, rules: BookRules): number | null {
  const to = start + d * (two ? 2 : 1)
  return to < openAt(rules.first, two, rules) || to > rules.last ? null : to
}
