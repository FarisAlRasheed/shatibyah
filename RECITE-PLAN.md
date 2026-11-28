# Recitation check: simple test version (plan, 2026-11-28)

Status (2026-11-28): phase 0 done on the reciter audio, results in `lab/recite/RESULTS.md`. Best: Whisper base (148 MB) with the bayt given as a prompt, 96% of words right; the phone's built-in Apple recognizer only 66–72%. Still waiting: the owner's own recordings, then the owner's decision on phase 1 vs phase 2.

## Goal

A small test app, used only for development, where the owner recites one bayt into the phone and the app shows which words were said, which were wrong and which were skipped. It runs on the owner's iPhone and Samsung Galaxy with **no internet**.

This first version exists to answer one question: **is on-device recognition good enough for the Shatibiyyah?** If it is, a later plan makes it reliable and moves it into the real app as an optional feature (switch in الإعدادات → «مزايا إضافية»).

## What the simple version does and does not do

Does:
- Pick a bayt by number (1–1173) and show its text.
- Record while a button is held down, then stop.
- Show the raw text the recognizer heard (for debugging).
- Mark each word of the bayt: ✅ said · ❌ said wrong · ⚪ skipped.
- Work in airplane mode.
- Save each attempt (bayt, method, what was heard, marks, time taken) so results can be compared later.

Does not (not now):
- Detect harakat or tajweed mistakes.
- Follow along live while reciting (one bayt at a time, the check runs after stopping).
- Find which bayt you are on by itself.
- Any polished design, settings, or saving progress for the user.

## Rule: keep it apart from the real app

- Everything lives in a new folder **`lab/recite/`** with its own `package.json`, Vite config, Capacitor config, `ios/` and `android/` folders.
- Its own app ID **`com.farisalrasheed.shatibyah.recitelab`** and name «اختبار التسميع», so it installs **next to** the real app on both phones and never replaces it.
- Nothing in `src/`, the root `ios/`, root `android/`, or the root `package.json` changes. New plugins and models are installed only inside `lab/recite/`.
- The poem text is **read** from `data/editions/qasim/edition.json` when the lab builds (copied, never edited).
- The lab is not deployed to Vercel. Its build output and model files are git-ignored.
- One commit per phase, only touching `lab/` (and `.gitignore`, and this file).

## How the word check works (the same in every phase)

The bayt is known, so the recognizer only has to be roughly right. One small module, `lab/recite/src/match.ts`, does it:

1. **Normalize** both texts: remove harakat and tatweel, make أ إ آ ٱ into ا, ى into ي, ة into ه, ؤ ئ into و ي, remove punctuation and «» marks.
2. **Line up words** between the bayt and what was heard (edit distance over words, where two words count as "the same" if their letters are close enough, e.g. ≥ 70% alike).
3. **Mark** each bayt word: matched = ✅, matched to a different word = ❌, no partner = ⚪.

The same module runs on the Mac in phase 0 and in the app in phases 1–2, so the numbers stay comparable.

## Phase 0: test on the Mac first (no phone, about one session)

Why: it's the cheapest way to learn whether this can work before building any app.

- Cut about **50 baits** from the reciter audio (Mahmud Haleem) using the existing timings in `data/reciters/mahmud-haleem/reciter.json`. Mix easy baits with ones full of letter codes. The cuts go in `lab/recite/_samples/` (git-ignored).
- Also record **10–20 baits in the owner's own voice** on the phone (an ordinary voice memo), because a phone mic in a normal room is the real use.
- Run each recognizer on all samples and score them with `match.ts`:
  - Apple on-device speech recognition (macOS, Arabic, offline mode on), as a stand-in for the iPhone.
  - Whisper: `tiny`, `base`, `small` (general models).
  - Whisper tuned on Qur'an recitation (Tarteel published models on Hugging Face; check the licence before using one).
- Output: a table in `lab/recite/RESULTS.md` showing, per recognizer: % of words marked right, false ❌ per bayt, time per bayt, model size.
- Extra test: delete one word from 10 of the owner's recordings' expected text (pretend it was skipped), and check the app catches it.

**Decision after phase 0** (owner decides):
- If Apple/Android built-in recognition is good enough → phase 1 only.
- If only Whisper is good enough → skip to phase 2.
- If nothing is close → stop here; the idea needs a trained model, which is a much bigger project.

## Phase 1: lab app with the phone's built-in recognizer

- A plain one-screen app in `lab/recite/` (React + Vite, like the main app, but no shared code except reading the text).
- Speech through a Capacitor speech-recognition plugin (e.g. `@capacitor-community/speech-recognition`), Arabic (`ar-SA`), **offline only**: if the phone can't do Arabic offline, the app says so instead of quietly using the internet.
- Screen: bayt number field · bayt text · big hold-to-recite button · heard text · marked words · "next bayt".
- A results list with a "share as file" button (JSON), so results from both phones can be brought back to the Mac.
- To check on each phone before testing:
  - iPhone: whether Arabic on-device recognition is offered (Settings → Keyboard → dictation language may need downloading).
  - Galaxy: whether Google's offline Arabic speech pack is installed, or whether Samsung's own recognizer handles Arabic offline.

## Phase 2: lab app with Whisper on the phone (only if phase 0 says so)

- Same screen as phase 1, with a switch "built-in / Whisper" so both can be compared on the same bayt.
- First try: Whisper running **inside the web view** (Transformers.js). It needs no native code, so it's the fastest to try. It may be slow on phones; phase 0 timings tell us roughly how slow.
- If too slow: a small native plugin that wraps **whisper.cpp** for iOS (Swift) and Android (JNI). More work, much faster.
- The model file (about 40–150 MB) is copied into the lab app for testing. Downloading it on demand is a later question for the real feature.

## Phase 3: test on both phones

Install:
- iPhone: build in Xcode with the free Apple ID, by cable (7-day install, like the main app).
- Galaxy: debug APK by USB with `adb install -r` (same Java 21 and SDK already set up on this Mac).

Test sheet (same on both phones, results saved in `lab/recite/RESULTS.md`):
- 20 baits recited normally, quiet room.
- 10 of them with one word skipped on purpose.
- 10 of them with one word changed on purpose.
- 5 in a noisy room.
- Airplane mode on for all of it.
- Write down: words marked right %, skipped word caught (x/10), changed word caught (x/10), seconds from stop to result, battery/heat if noticeable.

## When is it "working"?

Suggested bar to move on to the real feature (owner can change these):
- At least **85%** of words marked right on normal recitation.
- A skipped word caught **8 of 10** times; a changed word caught **7 of 10** times.
- Fewer than **1 false ❌** per bayt on average.
- Result shown in **under 3 seconds** after stopping.
- Works fully offline on **both** phones.

If it passes, the next plan covers: making it reliable (better normalization, codes handling, maybe tuning a model on the reciter audio), the real design, the settings switch, and model download size.

## Questions for the owner

1. Test with **your own voice** only, or also other people (family, students) to see how it handles different voices?
2. Recite in the same melody as the reciter, or plain reading? (The recognizer may handle one much better.)
3. Which Galaxy model is it? (The Note 10+ that was used for the app earlier, or another phone?)
4. Is a test app of up to ~200 MB on the phone OK for phase 2?
5. OK to use a Tarteel Whisper model for testing only, if its licence allows it?
