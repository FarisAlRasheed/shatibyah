// A date field with the day, month and year as three wheels (native <select>s, a wheel on iPhone),
// in the Hijri (Umm al-Qura) or the Gregorian calendar (الإعدادات ← التقويم). Values stay ISO
// Gregorian dates (YYYY-MM-DD), as the plan stores them; only what the user sees and picks changes.
import { toArabicDigits } from './arabic'
import { addDays, daysBetween, fromISO, toISO } from './plan'

export type Calendar = 'hijri' | 'gregory'

const HIJRI_MONTHS = ['محرم', 'صفر', 'ربيع الأول', 'ربيع الآخر', 'جمادى الأولى', 'جمادى الآخرة', 'رجب', 'شعبان', 'رمضان', 'شوال', 'ذو القعدة', 'ذو الحجة']
const GREGORY_MONTHS = ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو', 'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر']
export const monthNames = (cal: Calendar) => (cal === 'hijri' ? HIJRI_MONTHS : GREGORY_MONTHS)

const hijriFmt = new Intl.DateTimeFormat('en-u-ca-islamic-umalqura-nu-latn', { day: 'numeric', month: 'numeric', year: 'numeric' })

interface Ymd {
  y: number
  m: number // 1…12
  d: number
}

/** The date's day, month and year in the given calendar. */
export function partsOf(iso: string, cal: Calendar): Ymd {
  if (cal === 'gregory') {
    const [y, m, d] = iso.split('-').map(Number)
    return { y, m, d }
  }
  const get = (t: string) => Number(hijriFmt.formatToParts(fromISO(iso)).find((x) => x.type === t)?.value.replace(/\D/g, ''))
  return { y: get('year'), m: get('month'), d: get('day') }
}

// A rough day count, only to steer the search below (a Hijri month is 29 or 30 days).
const roughDays = ({ y, m, d }: Ymd) => Math.round(y * 354.367 + (m - 1) * 29.53 + d)

/** The Gregorian ISO date of a Hijri day (Umm al-Qura, as the phone's own calendar counts it). */
export function hijriToISO(target: Ymd): string {
  // Start near the answer (1 Muharram 1 AH ≈ 622-07-16) and walk towards it.
  let iso = addDays('0622-07-16', Math.round((target.y - 1) * 354.367 + (target.m - 1) * 29.53 + target.d - 1))
  for (let i = 0; i < 8; i++) {
    const off = roughDays(target) - roughDays(partsOf(iso, 'hijri'))
    if (off === 0) break
    iso = addDays(iso, off)
  }
  // Settle the last day or two exactly.
  const order = ({ y, m, d }: Ymd) => y * 10000 + m * 100 + d
  for (let step = 0; step < 6; step++) {
    const p = partsOf(iso, 'hijri')
    if (order(p) === order(target)) return iso
    iso = addDays(iso, order(target) > order(p) ? 1 : -1)
  }
  return iso
}

/** How many days the month has (29 or 30 for Hijri). */
export function daysInMonth(y: number, m: number, cal: Calendar): number {
  if (cal === 'gregory') return new Date(y, m, 0).getDate()
  const first = hijriToISO({ y, m, d: 1 })
  return partsOf(addDays(first, 29), 'hijri').m === m ? 30 : 29
}

function toIso({ y, m, d }: Ymd, cal: Calendar): string {
  return cal === 'hijri' ? hijriToISO({ y, m, d }) : toISO(new Date(y, m - 1, d, 12))
}

export function DateField(p: { value: string; min?: string; calendar: Calendar; label: string; onChange: (iso: string) => void }) {
  const cal = p.calendar
  const cur = partsOf(p.value, cal)
  const now = partsOf(toISO(new Date()), cal)
  const years = Array.from({ length: 8 }, (_, i) => now.y - 1 + i)
  if (!years.includes(cur.y)) years.unshift(cur.y)
  const dim = daysInMonth(cur.y, cur.m, cal)

  const set = (next: Partial<Ymd>) => {
    const y = next.y ?? cur.y, m = next.m ?? cur.m
    const d = Math.min(next.d ?? cur.d, daysInMonth(y, m, cal))
    let iso = toIso({ y, m, d }, cal)
    if (p.min && daysBetween(p.min, iso) < 0) iso = p.min
    p.onChange(iso)
  }

  return (
    <span className="date-field" role="group" aria-label={p.label}>
      <select aria-label="اليوم" value={cur.d} onChange={(e) => set({ d: +e.target.value })}>
        {Array.from({ length: dim }, (_, i) => i + 1).map((d) => (
          <option key={d} value={d}>
            {toArabicDigits(d)}
          </option>
        ))}
      </select>
      <select aria-label="الشهر" value={cur.m} onChange={(e) => set({ m: +e.target.value })}>
        {monthNames(cal).map((name, i) => (
          <option key={i} value={i + 1}>
            {name}
          </option>
        ))}
      </select>
      <select aria-label="السنة" value={cur.y} onChange={(e) => set({ y: +e.target.value })}>
        {years.map((y) => (
          <option key={y} value={y}>
            {toArabicDigits(y)}
            {cal === 'hijri' ? 'هـ' : 'م'}
          </option>
        ))}
      </select>
    </span>
  )
}
