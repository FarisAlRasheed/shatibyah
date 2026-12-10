# Job 1 — al-Qasim poem text vs the printed page image

Students memorize this poem from the app, one harakah at a time. Your job is to find every place where the app's text differs from the printed page. The page image is the only authority.

## Input (repo root: /Users/faris/Documents/WebProjects/shatibiahReader)
- `content-review/final/text/pNNN.md` — the app's text for PDF page NNN: the headings, each verse's half `a` (right-hand half-line) and `b` (left-hand half-line), and which words the app colours red or green.
- `content-review/final/img/pNNN_top.png` and `pNNN_bot.png` — the printed page at 300 DPI in two overlapping halves. Look at **both** for every page.

## What to compare, word by word, for every half-line and heading
- Letters: every letter, hamza and its seat (أ إ ؤ ئ ء), ى vs ي (the print uses dotless ى in many words; copy what you see), ة vs ه, ا vs ٱ.
- Marks: fatha, damma, kasra, sukun, shadda, tanwin, and which letter each one sits on; shadda+vowel combinations; small Qur'anic marks (small alif ٰ, small waw ۥ, small ya ۦ, small high noon ۨ, the rounded Uthmani sukun ۡ, madda ٓ, etc.).
- A mark that the image has and the app lacks, or the app has and the image lacks. **This is the most important kind.**
- Word order, missing or extra words, punctuation (، and similar).
- Colour: a word (or part of a word) that is red or green in the image but not in the app, the reverse, the wrong colour, or a colour that covers different letters (for example, only the first letter is red in the print).
- Verse numbers and which half a word belongs to.

## Do NOT report
- Tatweel (ـ) stretching that the print uses only to justify the line. The app keeps ـ only where a word is split across the two halves; that split is correct, so don't report it.
- Whether a tanwin is placed before or after an alif (اً vs ًا), when the vowel is the same.
- Anything about fonts or letter shapes that doesn't change a letter or a mark.
- "Corrections" from your own knowledge of the poem or the Qur'an. If the print looks wrong to you, the print still wins. Report only where app ≠ image.

## Output
Append one JSON object per line to `content-review/final/out/text_<CHUNK>.jsonl` (create the folder if needed), **after each page**, so nothing is lost:
- a difference: `{"page": 77, "verse": 448, "half": "b", "app": "<the app's word>", "pdf": "<the word as printed, with every mark>", "kind": "mark|letter|word|colour|heading|other", "sure": true, "note": "<short English: what exactly differs>"}`
  - `sure: false` when the image is not clear enough to be certain.
- a page with no differences: `{"page": 77, "ok": true}`

Be slow and exact: zoom in mentally on each word, and compare each mark with its letter. Check every word, never a sample. At the end, reply with the counts only: pages done, differences found, how many are sure.
