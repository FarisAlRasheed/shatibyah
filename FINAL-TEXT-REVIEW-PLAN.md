# Final review — simple plan

Written 2026-12-10. Status: **plan only.** Nothing starts until you say "start".

There are two jobs.

---

## Job 1 — al-Qasim poem text (Claude model)

**Goal:** the verse text students memorize is exactly what the PDF prints, down to every harakah.

- A Claude model reads the PDF one page at a time (159 pages) **from the page image**. It compares every half-line with the app's text: letters, harakat, shadda, sukun, tanwin and small marks.
- On the same pass it checks each word's colour (red / green) against the image.
- It reports **only the differences**, with the page, verse and word.
- I check every reported difference on the image myself:
  - **sure** the app is wrong → fix it to match the PDF
  - not sure → it goes on a short list for you
- The PDF always wins. The poem is never "corrected".

Only the verse text is in scope. al-Zubi stays as it is, with its two heading fixes kept.

---

## Job 2 — the cards (a second model)

These are the cards that open when a coloured word is tapped: green = Qur'an word (surah, ayah and the ayah text), red = code (which reader).

**The problem:** in the سورة يونس section, verse 740, the card for «حَامِيمَ» says يونس:٤ «من حميم وعذاب». That's wrong. حاميم here means «حم», the opening of seven surahs. Other cards may have the same kind of mistake.

**Rule: assume nothing.** A place counts only if an explanation names it: al-Wafi (printed and Turath), إبراز المعاني, or سراج القارئ.

A second model goes through every card with those explanations beside it. For each card it decides:

| Result | What the app shows |
|---|---|
| **Sure** — the explanation confirms it | the card stays as it is |
| **Wrong** — the explanation names a different place, or the word isn't a Qur'an word at all | fixed from the explanation (for example, حاميم → «حم» at the start of the seven surahs) |
| **Not found / not sure** | the place is left blank. The card shows **«لم يتم إضافة الموضع»** and a **«أرسل الموضع»** button |

I check every "wrong" result myself before changing anything. Anything unclear becomes "not sure", so it shows the blank card.

The same applies to anything else on a card I'm not sure of (for example, the quoted ayah text): it's left out and the card says it hasn't been added.

---

## App changes

1. **«أرسل الموضع» button** on a card with no place: opens a small box where the user types the place (surah and ayah, or a note), then opens an email to you with everything ready: verse number, the word, the user's text and the app version. It works like the verse report, with a «نسخ» (copy) button as backup.
2. **Flag button on every card** (🚩 «إبلاغ عن خطأ في البطاقة»), the same as the verse flag: choose wrong place / wrong ayah text / wrong reader / other, add a comment, then send by email.

---

## Order

1. Job 1 and Job 2 run at the same time.
2. I check the results, apply only the sure fixes, and give you a short list of what was changed and what was left blank.
3. Add the two buttons.
4. You try it. Then commit and push.

## Questions

1. Job 2: Claude for both jobs (a separate run), or Gemini for the cards?
2. Red code cards: the meaning of each code letter is fixed by the poem's table, so the only risk is a word coloured wrongly, and Job 1 checks that on the image. Is that enough, or should Job 2 also check each code against the explanation?
