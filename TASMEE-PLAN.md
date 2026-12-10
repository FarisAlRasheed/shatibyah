# Recitation mode in the reader (وضع التسميع) — plan

Status: built 2026-11-30 (not committed); checked in the browser, not yet on iPad/iPhone.
Replaces the full-screen run screen of «التسميع على مستمع» (`src/Listener.tsx`).

## Why

The current run screen draws the whole range at once, every word a 44pt button, and redraws all of
it on each tap. On iPad a flick outruns the painting: white gaps, then the text pops back (owner's
video IMG_5076, 2026-11-30). Nothing is saved until «إنهاء», so a closed app loses the session.

The reader already draws only the verses near the screen (`virtual.ts`) and already colours slipped
words (`HalfText` `slips`). So the session becomes a layer over the reader instead of its own screen.

## The flow

1. **Start.** From ☰ («وضع التسميع» / «التسميع الذاتي») or from the card in الحفظ.
2. **Choose the range, like التكرار** (`RangePick.tsx`): tap the first verse and the last verse in
   the text, or pick a باب, or type the verse numbers. Today's wird offered when one is due.
3. **The session runs in the reader.** The text keeps its layout, kashida and colours.
   - Bottom glass pill: slip types (the active one ringed), count, undo, «إنهاء».
   - Top line: «تسميع · الأبيات ١٠١–١٢٥ · ٣ أخطاء».
   - Verses outside the range are dimmed.
   - A tap on a word marks it with the active type; the same type again clears it; another type
     changes it. Other reader taps (verse bar, colour explanations) are off during the session.
   - Words are not buttons: one handler on the reader finds the word under the finger
     (`data-w` on word spans, only in drawn verses), so the DOM stays light.
4. **Saved on every mark.** The session is written to `slipLog` at start and on each change.
5. **Drafts.** If the app is closed or goes to the background, or nothing is marked for a while
   (30 min, to confirm), the session becomes a draft (مسودة). Drafts are listed in الحفظ with
   «متابعة» and «إنهاء»; on opening the reader, a banner offers the latest draft.
6. **«إنهاء»** opens the same report as today: count per type, the slipped verses, repeat only those
   verses, slipped verses go to the weak list. History of sessions and reports stays in الحفظ.

## Two kinds of session

- **مع مستمع:** the text is shown; the listener holds the device and marks.
- **التسميع الذاتي** (replaces «ستارة التسميع»): every verse in the range is hidden whole. The
  reciter says the verse, taps it to show it, then marks their own slips. «البيت التالي» peek in
  memorization mode follows this mode instead of the old curtain.

## Old marks and repeated slips

- During a session, marks from earlier sessions show faded.
- Tapping a word that already carries an old mark marks it in this session as a **repeated slip**:
  drawn with a double underline. The report counts repeated slips apart («مكرر»).
- Outside a session the reader shows marks as today (latest session per verse wins, `readerMarks`),
  with the double underline kept on repeated slips.

## Data

- `SlipSession` gains `kind: 'listener' | 'self'`, `status: 'open' | 'draft' | 'done'`, `touched`
  (last change, ms). Old sessions read as `kind: 'listener'`, `status: 'done'`.
- `Slip` gains `again?: true` (repeated slip).
- Backups (`backup.ts`) carry the new fields; nothing else in storage changes.

## Code

- `src/slips.ts`: the new fields, `isRepeat`, drafts, faded old marks.
- `src/Reader.tsx`, `src/colors.tsx` (`HalfText`): word spans with `data-w` while a session runs;
  faded / double-underline styles; whole-verse veil for self mode.
- `src/App.tsx`: session state, the range pick, the pill bar, the draft banner, ☰ entries; remove
  the curtain switch.
- `src/Listener.tsx`: keep setup history and the report; remove the run screen.
- `src/listener.css`: pill bar, faded and repeated marks.

## Checks

- iPad and iPhone: flick through a long باب during a session — no white gaps, taps instant.
- Kill the app mid-session → draft is there with every mark; resume and finish → report right.
- Old backups restore; old sessions still open their reports.

## Decided while building

- A session is a draft from its first mark; it stops being carried on after 30 min with no mark
  (or when the app is opened again after that), and «×» on the top line leaves it as a draft.
- Outside a session the reader draws finished sessions only; a draft's marks show when it is resumed.
- In self recitation the faded old marks show only once a verse is revealed.

## Round 2 (2026-11-30)

- **«ضُبط»:** outside a session, a tap on a slipped word opens a card (type, session, date) with «ضُبط».
  The word stops being drawn but stays in the session's history (`Slip.fixed`); the report counts it
  and draws it struck through. Marking such a word again later still counts as a repeated slip.
- **Second tap in a session:** the same type clears the mark; another type changes it (kept as built).
- **Range picking like a calendar** (التكرار and التسميع): the first tap sets the start; a tap before
  it moves the start; a tap on or after it sets the end (same verse twice = that verse alone); once
  both ends are set, the next tap starts a new range.
