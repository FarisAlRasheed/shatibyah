# Job 2 — the Qur'an-word cards

In the app, green words in the poem are Qur'an words. Tapping one opens a card that shows the place (surah:ayah), a short quote of the ayah, and sometimes a note. A user found a bad card: in verse 740 (سورة يونس section), «حَامِيمَ» was shown as يونس 10:4 «من حميم وعذاب». In fact it means the letters «حم» at the opening of the seven حم surahs. There may be more mistakes like this.

## The rule: assume nothing
A card's place counts only if the **explanations** support it: al-Wafi, إبراز المعاني (Abu Shama) or سراج القارئ (Ibn al-Qasih), all given in the files. Never rely on your own memory of the Qur'an, and never pick a place only because the word occurs there. The Mushaf file `content-review/_ref/quran-uthmani.txt` (lines `surah|ayah|text`) may be used **only** to check or find the ayah number **inside a surah that an explanation names** (or that the explanation clearly means by «هنا», "here", in the poem section of that surah).

## Input (repo root: /Users/faris/Documents/WebProjects/shatibiahReader)
Files `content-review/final/cards/gNNN_vNNNN.md`. Each has one or more verses, and each verse lists its **Cards to judge**: id, word, the card's current place(s) with the Mushaf text at that place, the quoted ayah text, and the note. Then the editor references, Abu Shama and Ibn al-Qasih on that verse, and the al-Wafi text. The printed al-Wafi OCR pages are named at the end; open them when the Turath text is unclear.

## Verdict for each card
- `sure` — an explanation shows that this poem word refers to this Qur'an word, and to this surah (named, or meant by «هنا»/«في هذه السورة»), and the Mushaf text at the card's ayah contains the word. If the explanation says it applies everywhere (حيث وقع / حيث جاء / كيف أتى), a place that is one real occurrence is fine. The quoted text must appear in that ayah (ignore diacritics and spelling forms like ى/ي, ٱ/ا, small alif).
- `fix` — the explanations clearly point to a different place, a different Qur'an word, or a different meaning (like حاميم → حم). Give the corrected card: `q` (list of [surah, ayah]), `x` (a few words copied from the Mushaf text of that ayah, plain letters without diacritics, as the current cards do), and `note` (Arabic, short, e.g. «حيث وقع» or «حم أول السور السبع»). Only use places you can support from the explanations plus the Mushaf check above.
- `blank` — you cannot confirm the place from the explanations: not mentioned, unclear which surah, several candidates, or any doubt. The app will then show «لم يتم إضافة الموضع». **When in doubt, choose blank.** Blank is not a failure. A wrong place is.
- `bad_quote` — the place is sure but the quoted text `x` is not in that ayah. Give a corrected `x` from the Mushaf, or `"x": null` to remove it.
- For a card with **no place** (shown as «حرف»): `letter_ok` if the explanations treat it as letters or a term, not a Qur'an word. If they show it is a Qur'an word, use `fix` (with a supported place) or `blank`.

## Output
Append one JSON object per line to `content-review/final/out/cards_<CHUNK>.jsonl` (create the folder if needed), **after each file**:
`{"id": "740a16", "verdict": "fix", "q": [[40,1],[41,1]], "x": "حم", "note": "حم أول السور السبع", "evidence": "<book>: <a short quote (≤ 20 words) from the explanation that decides it>"}`
For `sure`, `blank` and `letter_ok`, leave out q, x and note, but still give the evidence (for `blank`, why it can't be confirmed).

Judge every card in every file of your chunk. Never skip one. At the end, reply with the counts per verdict only.
