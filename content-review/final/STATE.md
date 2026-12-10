# Final review — working state (2026-12-10)

## Cards (Job 2): DONE and applied to data/editions/qasim/colors.json
- Script: `_scripts/apply_cards.py`. Log: `cards_applied.json`. Backup of the old colors: the git HEAD version.
- 674 cards auto-confirmed (editor [surah: ayah] reference). 1500 judged by 6 Sonnet agents (`out/cards_*.jsonl`).
- Applied: 34 fix, 6 bad_quote, 42 blank (blank = q/x/note removed, `u: 1`, so the card shows «لم يتم إضافة الموضع» + «أرسل الموضع»).
- Overrides: 1044b19 and 1103b17 kept (the quoted phrase is unique in the Mushaf). 157b2 and 157b22 forced blank. 794a23: note only.
- Open question for the user: the rule words (إذ قد هل بل, إلى حتى على…) are now blank. Should they show «حيث وقع» instead?

## App: DONE, tested in the browser
- `ColorMark.u`, `ColorCard` (blank state + flag link), `CardReportSheet` in sheets.tsx, panel 'card' in App.tsx, `.cc-missing` and `.cc-flag` in styles.css.

## Text (Job 1): in progress
- Output: `out/text_*.jsonl` (A–E were stopped by the limit; F1, F2, F3… are small fresh batches).
- Pages left after F1–F3: 139–144 and 164–175 (check with the "pages left" one-liner).
- Cause found: the PDF text layer encodes some dotless final ى (drawn by the Qur'anic font) as ي, so the app shows dots the print does not have. Fix per word only where the image shows dotless. Some words do have dots (النسي 224, سمي 259, زكي 268, تروي 270, خطايا 299): keep those.
- Confirmed on the image by me: 545 (بيتى عهدى ربى منى), 449 هِىَ, 485 وَأَرۡنِى, 515 وَفِى, 590 فِى×2, 650 فِى, 757 بُنَىَّ, 989 فِى → ى. 984 «فَتْح» has no kasra (fix). 512 رِّبࣰا is correct (the agent was wrong).
- Unclear, leave as is: 985 ٱلسَّيِّيِٕ, 1064 ـغَنِيُّ.
- Headings («عليه السلام» after هود, يوسف, يونس; «مقدمة الناظم» not printed) are out of scope (not memorized text). Mention them to the user.
- Still to verify on the image before applying: colour-span findings (50 ذا, 137 ذا, 264, 293, 327), 533 comma, 752 وَمَا alif, 1008 النَّبَأَ fatha, 772 يَـٰأَبَتَ space, 779 small alif, plus every new finding from the F batches.
- Pace: one batch of ~6 pages at a time. Check get_usage first; the user asked not to hit the limit.

## Update (later the same night)
- Batches F1, F2, F3 done (pages 48, 78–80, 105–112, 131–138). F4 (139–144) running. Still to run: F5 = 164–169, F6 = 170–175, one at a time (usage was 50% after F3; each batch costs ~10%).
- Also confirmed by me on the image: 50 ذَا red covers the dhal+alif (extend the span by 1). 137 ذَا green (+1). 264 ذَا green (+1). 327 بَارِئۡكُمُۥ: the small waw is green (+1). 752 half a ends «وَمَا» (app has «وَمَ»). 772 «وَيَـٰأَبَتَ» is one word (remove the space). 533 has a comma after «نَ» («نَ، عَنۡهُ»).
- Checked and kept as they are: 772 ءَايَٰتࣱ (tanwin is right), 293 colour of the و (unclear), 480 لا ligature colour, 460 tanwin shapes, 779 faint small alif, 731 hamza seat.
- F3 flags 926a لَيۡتَنِى: the print has DOTTED ي (the reverse case). Apply it as well.
- Apply with fixlib.edit_half (it remaps the spans). Dotless fixes: replace only the last ي of that word with ى.
- F4 done (139–144). F5 (164–169) and F6 (170–175) running. Usage 50% after F4.
- From F4, skip the «لاَ vs لَا» items (only the stored order of the fatha differs; they look the same) and 947 جِذۡوَةࣲ (tanwin shape). Verify on the image before applying: 941b حُلَا→حُلَى (a letter change in a black poem word) and 965a ٱلَّـٰٓيِٕ.
- F6 done (170–175): verify on the image 1135a رِبا→رِبًا (tanwin) and 1157a وَرَاءٌ green including the وَ. The closing «تم بحمد الله» is decoration (out of scope; mention it).
- 1008 النبأ: WITHDRAWN. In this font a kasra on the hamza is drawn as a stroke between the hamza and the alif, so it is unsure; leave it.

## DONE (2026-12-10, end of night)
- All 159 pages checked. Text fixes applied by `_scripts/apply_text.py --write` → 151 changes, log in `text_applied.json`. Spans valid, tsc and npm test pass. Nothing committed.
- Also applied: ya before hamza printed dotless (170, 209, 228, 229, 447, 448 — checked on the image), 209 أُنْزِلاَ (hamza), 1027 تَشۡتَهِى.
- Left as is (unsure): 224, 985, 1064, 609 تَلۡوُۥاْ, 1008 النبأ, 293, 460, 480, 731, 779, 947, the لاَ/لَا storage order.
- Out of scope, tell the user: headings (honorifics after هود, يوسف, يونس, الأنبياء; «مقدمة الناظم»), basmala, the closing «تم بحمد الله».

## Now: I verify the ~120 agent-only ى changes myself (user asked 2026-12-10)
- Groups of 6 verses stacked (scratchpad v_NN.png). Results go to content-review/final/verify_agent_ya.json ({verse: "ok" | "revert: word" }).
- Reverting a wrong one: put the dotted ي back in that word with fixlib.edit_half and remove its entry from text_applied.json.
- Recheck stopped by the user (2026-12-10): the agents are the same Opus model. I verified group 1 (557–687) myself, all ok; the rest stay as the agents found them.
- Check page for the 14 doubtful items: artifact d6a40d5a-ad6e-4291-b8c7-2b33b31d46a5 (https://claude.ai/artifact/TWH2da3i8bNmhzAxNBkbEt). Read the user's answers with db_list collection 'verdicts' (doc id v<verse>: v = agree | reject | unsure, plus note). Source: content-review/final/check/.
- Owner's answers applied (_scripts/apply_user_check.py): 209 and 926 undone; 224, 985, 1064, 892 dotless; 1008 النَّبَأِ; 779 حَٰشَٰ; 480 red only on لَ. 293, 460, 609, 731, 947 unchanged (owner agrees). Lesson: my own 'dotted' reading of 224 was wrong, so even hand checks at 300 DPI can miss dots.
