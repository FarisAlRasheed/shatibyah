# Recitation check: phase 0 results (2026-11-28)

Plan: `RECITE-PLAN.md`. Everything here ran on the Mac (Apple M4, macOS 26.7), offline.

## What was tested

- **50 baits** from the reciter (د. محمود بن حليم), cut with the app's own timings: 19 from the usul, 31 from the farsh, about 7 minutes of audio. Spread evenly over the whole poem, skipping baits whose timing confidence is below 0.85. (`phase0/cut_samples.py`)
- **Each recognizer** turned each bayt into text. **`src/match.ts`** then lined that text up with the edition's bayt and marked each word ✅ said · ❌ wrong · ⚪ skipped. (`phase0/score.ts`, every bayt in `_out/details.md`)
- The reciter recites every word correctly, so **every ❌ or ⚪ is a false alarm**.
- **Skipped word test:** a word from another bayt was added to the expected text (as if the reciter had left it out). It should be marked ⚪ or ❌.
- **Changed word test:** one expected word was swapped for a word from another bayt (as if the reciter had said the wrong word). It should be marked ❌.
- "+ bayt as prompt" means the recognizer is told the expected bayt before listening, which the app can do because it knows which bayt the user picked. In the skipped and changed tests, the prompt included the made-up word, as it would in real use.

## Results

| Recognizer | Size | Words marked right | Baits with no false mark | False marks per bayt | Skipped word caught | Changed word caught | Seconds per bayt (Mac) |
|---|---|---|---|---|---|---|---|
| Apple on-device dictation (ar_SA) | built into the OS | 66% | 0/50 | 3.5 | 50/50 | 50/50 | 0.19 |
| Apple dictation + bayt words as hints | built into the OS | 72% | 1/50 | 2.9 | 50/50 | 50/50 | 0.22 |
| Whisper tiny | 78 MB | 53% | 1/50 | 4.9 | 50/50 | 49/50 | 0.27 |
| Whisper base | 148 MB | 71% | 4/50 | 3.0 | 50/50 | 49/50 | 0.31 |
| **Whisper base + bayt as prompt** | **148 MB** | **96%** | **36/50** | **0.4** | 50/50 | 50/50 | 0.47 |
| Whisper small | 488 MB | 87% | 10/50 | 1.4 | 50/50 | 49/50 | 0.69 |
| **Whisper small + bayt as prompt** | **488 MB** | **99%** | **47/50** | **0.1** | 50/50 | 50/50 | 1.01 |
| Tarteel Whisper base (Qur'an-tuned) | ~148 MB | 78% | 11/50 | 2.4 | 50/50 | 50/50 | 0.64* |
| Tarteel Whisper base + bayt as prompt | ~148 MB | 86% | 18/50 | 1.4 | 50/50 | 50/50 | 0.66* |
| Whisper large-v3-turbo (reference only) | 1625 MB | 94% | 28/50 | 0.7 | 50/50 | 50/50 | 1.73 |

\* Tarteel ran through PyTorch on the CPU, the others through whisper.cpp with Metal, so its time isn't comparable.

Usul vs farsh (words marked right): the farsh, full of code letters, is harder for every recognizer without a prompt (e.g. Whisper small 89% vs 85%). With a prompt the gap almost closes (small 99% / 99%, base 98% / 95%).

Did the prompt make Whisper "hear" a word that was never said? In 200 tries with a made-up word in the prompt (base and small, skipped and changed tests), **it never did (0/200)**.

## What this means

1. **Telling Whisper the bayt is the key.** It takes base from 71% to 96% and small from 87% to 99%, and it doesn't make it invent the words it was told.
2. **The phone's built-in recognizer isn't good enough.** Apple's offline Arabic dictation gets about 1 word in 3 wrong on chanted verse, and the hint list barely helps. Also, Apple's older speech API (the one most Capacitor plugins use) does Arabic **only through Apple's servers** on this Mac, not offline. It still has to be checked on the iPhone itself, but it doesn't look promising.
3. **The Qur'an-tuned Tarteel model doesn't help here.** It beats plain base on its own (78% vs 71%), but with a prompt plain Whisper wins (96% vs 86%). The Shatibiyyah isn't Qur'an.
4. **Whisper base + prompt (148 MB) is the best fit for the phone.** It nearly reaches the plan's 85% bar on its own (it's well past it) at a size a phone can hold. Small + prompt is close to perfect but 3.3× bigger and about 2× slower.

## What this test could not show (needs the owner)

- **Studio audio, one trained reciter.** A phone mic in a normal room, and other voices, will be worse.
- **The made-up mistakes are easy.** The test words come from other baits and look nothing like the real word. Real mistakes are often close (one letter, a similar word, the wrong code letter), and that is exactly where a prompt might "correct" what it heard toward the bayt. **This is the biggest open risk.** Only real recordings with real mistakes can test it.
- **Phone speed.** The Mac takes 0.5 s per bayt with base. A guess (not measured): the iPhone about 1–2 s, the Galaxy, which can't use the GPU path, a few seconds. Phase 2 measures it.

## Remaining errors (Whisper small + prompt, 3 baits)

- 153: «مَن يَشَآءُ» heard as «مَيَّ شَاءُ» (the idgham joins the words; arguably right as heard).
- 716: «وَلَٰـ ـكِنِ» is two pieces in the edition text; heard «وَلَٰا كِنِ».
- 904: «وَاضْمُمْ وَاكْسِرِ» heard «وَضْمُ مُوَكْسِرِ» (wasl joins the words).

These are about joining words when reciting with wasl, not about hearing. The matcher can learn these later.

## Suggested decision

Skip phase 1 (built-in recognizer). Go to **phase 2 with Whisper base + bayt as prompt** through whisper.cpp, with small as a switch to compare. Before that, record the owner's voice (next section).

## Next: the owner's recordings

Record 10–20 baits as voice memos on the iPhone, in a normal room:

- About 10 recited correctly.
- About 5 with one word left out on purpose.
- About 5 with one word said **slightly** wrong on purpose (a near word, a different code letter).

Name each file with the bayt number and what you did, for example `0153-ok.m4a`, `0458-skip.m4a`, `0646-wrong-كلا.m4a`, and send them to the Mac. They go in `lab/recite/_samples/owner/` and run through the same test.

## Files

- `phase0/cut_samples.py`: cuts the samples.
- `phase0/run_whisper_cpp.py`: whisper.cpp runs (`--prompt`, `--alt skip|change`).
- `phase0/run_tarteel.py`: Tarteel model through Transformers (needs `_models/venv`).
- `phase0/apple/dictate.swift`: Apple's on-device DictationTranscriber.
- `phase0/score.ts`: scoring, table, `_out/details.md`.
- `src/match.ts`: the word matcher (the phone app will use the same file).
- Not in git: `_samples/` (audio), `_models/` (~1.2 GB), `_out/` (transcripts).

## Update: live test page and letter-based matcher (2026-11-28, later)

- `mac-test/` is now **live**: words turn green as they are recited, «إخفاء البيت» hides the bayt until it is said, and the page moves to the next bayt by itself after a breath pause. Run with `node lab/recite/mac-test/server.ts`, open http://localhost:5190.
- **`src/match.ts` now lines up letters, not words.** The recognizer joins words that are joined in recitation (wasl), so a wrong word used to pull the correct words after it into "wrong". It also knows that a hamzat al-wasl alef and a long vowel before it are silent in wasl, and that final «ى» is said as alef. Phase 0 rescored: Whisper base + prompt **98%** of words right, **39/50** baits with no false mark (was 96%, 36/50); base without prompt 71% → 83%.
- Live mode details: nothing is sent before speech starts (Whisper rambles on silence); a word turns red only once two later words are heard; words beyond 10 letters/second of audio are not considered yet (on very short audio the prompt can make Whisper jump ahead); repeated loops in Whisper's output are collapsed; live passes skip the temperature fallback (fast), the final pass keeps it (it otherwise drops unsure parts).
- Mic: auto gain is off and the mic stays open after the first press. Auto gain was what made the first seconds quiet.
- On the Mac a live pass takes about 0.2–0.4 s with base.
