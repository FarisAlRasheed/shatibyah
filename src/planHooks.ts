// The plan's hooks, apart from PlanScreen so the reader can use them without loading that screen
// (PlanScreen is loaded only when الحفظ is opened).
import { useCallback, useEffect, useState } from 'react'
import * as P from './plan'
import { useStored } from './store'

/** Today's date ('YYYY-MM-DD'), kept current while the app stays open. */
export function useToday() {
  const [today, setToday] = useState(() => P.todayISO())
  useEffect(() => {
    const tick = () => setToday(P.todayISO())
    const id = setInterval(tick, 60_000)
    document.addEventListener('visibilitychange', tick)
    return () => {
      clearInterval(id)
      document.removeEventListener('visibilitychange', tick)
    }
  }, [])
  return today
}

/** The stored plan ('plan' on the device), shared by this screen and the reader's wird strip. */
export function usePlan() {
  const [stored, setStored] = useStored<{ plan: P.Plan | null }>('plan', { plan: null })
  const plan = stored.plan?.version === 1 ? stored.plan : null
  const setPlan = useCallback((next: P.Plan | null) => setStored({ plan: next }), [setStored])
  return [plan, setPlan] as const
}
