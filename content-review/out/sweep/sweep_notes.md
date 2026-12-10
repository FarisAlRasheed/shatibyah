# Phase 4 Systematic Sweep & Root-Cause Analysis

## 1. Quantitative Reconciliation
- **Total active digest rows reviewed:** `1568` (across `digest_part1.md`–`digest_part17.md`).
- **Unique finding `<id>` strings:** `1533` (`35` IDs appear twice across `run1` and `run2`/`rerun`: 1 in Track B, 22 in Track C, 12 in Track D).
- **Grouped unique IDs:** `1418` across `30` engineering groups (`100%` track-pure, zero duplicate member IDs across groups).
- **Ungrouped count (vs `total_active_reviewed = 1568`):** `150` (`115` genuine one-off/heterogeneous unique IDs + `35` duplicate run rows).

### Coverage by Track (Unique IDs)
| Track | Total Rows | Unique IDs | Grouped IDs | Ungrouped Unique IDs | Groups |
|---|---:|---:|---:|---:|---:|
| A | 92 | 92 | 60 | 32 | 4 |
| B | 19 | 18 | 13 | 5 | 3 |
| C | 484 | 462 | 456 | 6 | 9 |
| D | 924 | 912 | 842 | 70 | 9 |
| E | 28 | 28 | 26 | 2 | 3 |
| F | 21 | 21 | 21 | 0 | 2 |
| **Total** | **1568** | **1533** | **1418** | **115** | **30** |

## 2. Engineering Groups Ordered by Impact (Count & Severity)

### 1. `GRP-D-TURATH-LINEWRAP-BREAKS-AND-STUBS` — Spurious [BREAK] Splits & 1-2 Word Stub Pieces from Turath Line Wraps (`241` items, Track D, medium severity, `garbage`)
- **Sample IDs:** `D-i1b---breaks`, `D-b1---P2`, `D-b5---P3`, `D-b6---P5`, `D-b7---P5` (+236 more)
- **Likely cause:** Turath HTML/source ingestion converted visual line breaks and colons/commas inside continuous commentary sentences into hard paragraph breaks ([BREAK]) and standalone 1-2 word P* fragments (وقوله:, وقرأ, انتهى., ذلك., بالكاف.).
- **Remediation:** Run a deterministic structural merger removing [BREAK] after colons, commas, relative pronouns, and mid-clause prepositions, merging stub P* nodes into their host sentence.

### 2. `GRP-D-TURATH-OCR-LETTER-AND-NAME-TYPOS` — Turath Source Print/OCR Dot Mutations, Misspelled Names & Grammar/Spacing Slips (`149` items, Track D, medium severity, `fidelity-source`)
- **Sample IDs:** `D-i1b---P68`, `D-i1b---P23`, `D-i1b---P0`, `D-b1---P5`, `D-b9---P1` (+144 more)
- **Likely cause:** Legacy typesetting/OCR in the Turath al-Wafi digitization introduced Arabic diacritical dot confusions (تصحيف حروف: بحلائل/بجلائل، مقامة/مقامه، الاستقبال/الاستفال), misspelled reader names (أبو عمر، الدسوسي), wrong case endings/dual pronouns, and fused or misplaced parentheses.
- **Remediation:** Curate a source errata patch table for Turath prose validated against the printed Wafi PDF without altering editorial meaning.

### 3. `GRP-C-SINGLE-ANCHOR-TRUNCATED-Q` — Single-Anchor q Array Truncation Dropping Multi-Occurrence Qur'an Targets (`132` items, Track C, high severity, `missing-places`)
- **Sample IDs:** `C-147-b-G2`, `C-166-a-G1-2`, `C-218-a-G2`, `C-218-b-G3-2`, `C-218-b-G4-2` (+127 more)
- **Likely cause:** The green-span annotation pipeline stored only the first matching [surah, ayah] coordinate in q, silently dropping the remaining occurrences even when the poem explicitly signals معا, الموضعان, كلاهما, ثلاثة, أربع, or applies universally.
- **Remediation:** Re-query the Mushaf index using the rule's full lexical/qira'at filter and poem occurrence count to populate all matching [surah, ayah] pairs in q.

### 4. `GRP-D-WRONG-PARTS-MULTI-VERSE-ALIGN` — Commentary Piece Verse-Range Shifts & Orphaned [UNASSIGNED] Leaves in blocks.json (`126` items, Track D, high severity, `wrong-parts`)
- **Sample IDs:** `D-b34---P9`, `D-b49---P8-parts`, `D-b49---P9-parts`, `D-b49---P13-parts`, `D-b49---P16-parts` (+121 more)
- **Likely cause:** Multi-verse commentary segmentation misaligned piece transitions at verse cues (وقوله:, ثم قال:, الخلاصة:), shifting P* pieces onto adjacent verse IDs or leaving trailing summary/transition pieces as parts=[UNASSIGNED].
- **Remediation:** Re-align P* piece ranges using verse lemma anchors and concluding formula boundaries, and eliminate UNASSIGNED nodes by inheriting surrounding verse scope.

### 5. `GRP-D-SHAMELA-ASTERISK-ARTIFACTS` — Orphaned Shamela/Turath '*' Auto-Tagger Markers Left Inside Qur'anic Quotes (`112` items, Track D, low severity, `garbage`)
- **Sample IDs:** `D-i1b---P46`, `D-i100---P0-ast`, `D-b100---P10-ast`, `D-b108---P3-ast`, `D-b110---b110-ast` (+107 more)
- **Likely cause:** Shamela/Turath HTML preprocessing stripped hyperlink/footnote wrappers around Qur'anic substrings but left literal '*' characters fused onto words (الْأَمْرُ*, التَّوْراةَ*, بِعَذابٍ*).
- **Remediation:** Run a deterministic regex cleanup stripping stray '*' characters attached to Arabic words/punctuation where no asterisk footnote exists.

### 6. `GRP-D-TURATH-TRUNCATIONS-AND-OMISSIONS` — Omitted Words, Dropped Particles & Clipped Qur'an/Verse Quotes in Turath (`88` items, Track D, high severity, `fidelity-source`)
- **Sample IDs:** `D-b23---P4`, `D-b32---P4`, `D-b49---P3`, `D-b49---P27-fid`, `D-b64---P8` (+83 more)
- **Likely cause:** Copy-editing/OCR drops in Turath deleted single words inside Shatibiyyah quotes, negative/exception particles (لا, أو, ما), reader conjunctions, or trailing words of quoted Qur'anic verses.
- **Remediation:** Restore the dropped words and clipped quotation endings directly from the authoritative printed al-Wafi edition.

### 7. `GRP-C-MISSING-W-JOINED-WORD` — Split Qur'anic Word/Phrase Spans Missing Shared w Join Field (`72` items, Track C, medium severity, `wrong-join`)
- **Sample IDs:** `C-170-a-G1-2`, `C-170-b-G5-3`, `C-172-a-G1-2`, `C-172-b-G2-2`, `C-185-a-G1` (+67 more)
- **Likely cause:** Whenever a cited Qur'anic phrase or word is interrupted by a poem connective (like بينه/مع/بـ) or split across hemistichs (a/b), the span extractor emitted separate G* spans with null or missing w instead of linking them to the unified Qur'anic word string.
- **Remediation:** Populate identical normalized w strings on all constituent G* spans of a split citation so the reader highlights and links them as one Qur'anic target.

### 8. `GRP-C-WRONG-SURAH-EARLY-OR-SECTION-DEFAULT` — Matcher Defaulting q to Early Mushaf (Surah 2) or Current Section Surah (`71` items, Track C, high severity, `wrong-surah`)
- **Sample IDs:** `C-148-a-G0`, `C-153-a-G0`, `C-153-a-G1`, `C-157-b-G3`, `C-157-b-G4` (+66 more)
- **Likely cause:** Automated Qur'an search picked the first surface-similar word from Al-Baqarah (2:*) during Usul verses, or constrained lookup to the current Farsh section's surah when the poem cited a cross-surah exception or neighbor-surah word, ignoring explicit surah names and inflections.
- **Remediation:** Parse explicit surah constraints and grammatical case/qira'at constraints before searching the Mushaf, and disable single-surah lock when exception cues appear.

### 9. `GRP-C-WRONG-AYAH-SURFACE-OR-QAYD` — Same-Surah Greedy First Match or Hafs-Surface Bias Ignoring Poem Qayd (`59` items, Track C, high severity, `wrong-ayah`)
- **Sample IDs:** `C-108-b-G3`, `C-115-a-G1`, `C-129-a-G0`, `C-151-b-G1`, `C-154-b-G1` (+54 more)
- **Likely cause:** Within the target surah, the matcher stopped at the earliest ayah matching a Hafs unvowelled stem without enforcing verse flow, grammatical case/mood (e.g. jussive vs indicative, genitive vs nominative), or non-Hafs Qira'at letter forms.
- **Remediation:** Match using non-Hafs Qira'at variants and morphological/contextual qayds against adjacent citations in the same verse.

### 10. `GRP-D-TURATH-HAFS-AUTOLINK-CORRUPTION` — Shamela Hafs Auto-Linker & Rasm Normalization Overwriting Non-Hafs Forms (`53` items, Track D, high severity, `fidelity-source`)
- **Sample IDs:** `D-b125---P3`, `D-b144---P8`, `D-b154---P6`, `D-b160---P15`, `D-b171---P28` (+48 more)
- **Likely cause:** Shamela's automated Qur'an link-injector matched unvowelled or non-Hafs Qira'at forms and Uthmani Rasm spellings (شركؤا, جزؤا) against a standard Hafs Mushaf, replacing target readings with wrong Hafs words (سَأَلُوا for سُئِلُوا, أَلَّا for أَلَا, يُصْلِحا for يَصَّالَحَا, فُصِّلَتْ* for فَصَلَ, وَيَتَناجَوْنَ for وَيَنْتَجُونَ).
- **Remediation:** Audit and restore exact non-Hafs readings, Uthmani Rasm spellings, and unlinked prose words against printed al-Wafi, disabling Hafs auto-normalization on Qira'at examples.

### 11. `GRP-C-FALSE-HAYTHU-WAQA` — Spurious 'حيث وقع' Note Attached to Unique or Condition-Restricted Spans (`51` items, Track C, high severity, `wrong-note`)
- **Sample IDs:** `C-115-a-G1-2`, `C-142-a-G1`, `C-148-a-G0-2`, `C-157-b-G3-2`, `C-157-b-G4-2` (+46 more)
- **Likely cause:** Default note templating stamped 'حيث وقع' across unrestricted-looking green spans without checking whether the word occurs only once in the Mushaf or is bounded by a surah name, dual cue (معا/موضعان), or specific Ya'at al-Idafa context.
- **Remediation:** Remove 'حيث وقع' from unique-occurrence and verse-restricted spans, substituting the exact restriction or explicit place count.

### 12. `GRP-D-STRAY-PERIOD-SENTENCE-SPLITS` — Stray Inline Periods After Citations Splitting Single Sentences Across P* Pieces (`51` items, Track D, medium severity, `garbage`)
- **Sample IDs:** `D-b67---breaks`, `D-b183---P22`, `D-b281---P12`, `D-b309---P2`, `D-b321---b321` (+46 more)
- **Likely cause:** Turath inserted an extraneous period at the end of a cited Qur'anic clause or verse quotation (e.g. وَهُوَ ... . | بالياء/بفتح...), causing our sentence-splitter to break the predicate qualification off into the next P* element.
- **Remediation:** Remove spurious period before causal/qualifying phrases (بـ+مصدر, في هذه السورة, وقيل:) and merge the split predicate back into its host P* piece.

### 13. `GRP-C-MISSING-HAYTHU-WAQA` — Omitted 'حيث وقع' Scope Note on Unrestricted General Rulings (`43` items, Track C, high severity, `wrong-note`)
- **Sample IDs:** `C-153-a-G0-2`, `C-153-a-G1-2`, `C-203-a-G0`, `C-278-a-G0`, `C-278-a-G1` (+38 more)
- **Likely cause:** Unrestricted Usul/Farsh examples received only a single representative verse coordinate in q with note=null/"", misleading readers into thinking the rule is confined to one ayah.
- **Remediation:** Set note='حيث وقع' (or scoped general wording where excepted) on all unrestricted recurring rule examples where the poem imposes no surah limit.

### 14. `GRP-A-YA-MAQSURA-FORM-MISMATCH` — Unicode Ya/Alif-Maqsura Confusion in Verse Text (ى U+0649 vs ي U+064A) (`42` items, Track A, medium severity, `letter`)
- **Sample IDs:** `A-125-a-1`, `A-131-a-1`, `A-185-b-2`, `A-219-a-1`, `A-486-b-1` (+37 more)
- **Likely cause:** Hybrid extraction mixed Uthmani Mushaf substrings (dotless final ى after kasra like لِّى/دُونِى/فِى) with Naive Unicode normalization that wrote dotted ي + dagger alif (يٰ like أَوۡصَيٰ/يُسۡقَيٰ/طُوࣰي), diverging from qasim.pdf orthography.
- **Remediation:** Run a deterministic regex/Unicode pass normalizing ي+ٰ/ي+ࣰ to ى+ٰ/ى+ً, and align final ya vs alif maqsura after kasra against the vetted PDF ground truth.

### 15. `GRP-C-PDF-INK-SPAN-BOUNDARY` — Green Span Offsets Shifted 1-4 Chars vs PDF Green Ink (Trailing ۦ/ۥ/ى or Prefix) (`16` items, Track C, medium severity, `span-extent`)
- **Sample IDs:** `C-170-b-G5-4`, `C-189-b-G0`, `C-221-a-G0`, `C-244-a-G1`, `C-188-b-G1` (+11 more)
- **Likely cause:** Character-offset projection between PDF ink masks and normalized Unicode clipped trailing small letters (ۦ, ۥ, ى, ا, يِٕ) or bled onto leading black metrical silah marks (ۥ) and conjunction/prefix tokens (وَ, قُل).
- **Remediation:** Audit and adjust [s:e] offsets directly against qasim.pdf green ink boundaries and trailing metrical/Qur'anic marks.

### 16. `GRP-E-ARABIC-NUMBER-AGREEMENT` — Broken Arabic Counted-Noun Morphology (تمييز العدد 1/2/3-10/11+) in UI Strings (`14` items, Track E, medium severity, `ui-text`)
- **Sample IDs:** `E-ui---src/App.tsx:571`, `E-ui---src/Listener.tsx:39`, `E-ui---src/PlanScreen.tsx:283`, `E-ui---src/PlanScreen.tsx:195`, `E-ui---src/Quiz.tsx:154` (+9 more)
- **Likely cause:** React components (App.tsx, Listener.tsx, PlanScreen.tsx, Quiz.tsx, sheets.tsx) used naive n===1 ternary branches or hardcoded 'أبيات'/'ثانية' instead of a shared full modulo-100 Arabic pluralization helper covering dual (بابان/جلستان) and accusative singular (11+ بيتاً/باباً).
- **Remediation:** Route all dynamic counters, durations, streaks, and adjectives through one centralized Arabic counted-noun helper implementing 1/2/3-10/11-99/0-modulo-100 rules.

### 17. `GRP-F-INTRA-VERSE-PAUSE-MISALIGN` — Audio Forced-Aligner Snapping Verse Splits to Short Intra-Verse Pauses (`12` items, Track F, high severity, `cut-end`)
- **Sample IDs:** `F-475-b--`, `F-476-a--`, `F-625-b--`, `F-626-a--`, `F-651-b--` (+7 more)
- **Likely cause:** Audio verse alignment placed split timestamps at brief internal breath/caesura silences (0.15-0.25s) just before the rhyme word or right after an opening conjunction, producing paired cut-end/bleed-prev or bleed-next/cut-start boundary errors (vv. 475/476, 625/626, 651/652, 790/791, 968/969, 1080/1081).
- **Remediation:** Re-snap adjacent pair split points onto the longer true inter-verse silence window (>0.45s) and constrain aligner minimum inter-verse pause duration.

### 18. `GRP-D-FOOTNOTE-MISATTRIBUTED-BLOCK` — Turath Page-Bottom Footnotes (١) Attached to Last Block on Page Instead of Citing Block (`11` items, Track D, high severity, `fidelity-ours`)
- **Sample IDs:** `D-b1---P0`, `D-b3---notes`, `D-b108---P5`, `D-b111---notes`, `D-b253---b253` (+6 more)
- **Likely cause:** The Turath scraper attached each page-bottom footnote (١) to the final commentary block on that HTML/print page (b3, b111, b255, b670) instead of scanning backward for the block containing the inline (١) callout (b1, b108, b253, b669).
- **Remediation:** Fix the scraper/migrator to match inline (n) callout markers to footnote (n) payloads within the page window; move these 4 misattributed notes immediately.

### 19. `GRP-D-INLINE-AYAH-NUMBERS` — Leaked Mushaf Ayah Numbers (١)-(٦٠) Colliding Visually With Footnotes (`11` items, Track D, low severity, `garbage`)
- **Sample IDs:** `D-b226---P12`, `D-b274---P12`, `D-b281---P2`, `D-b286---P24`, `D-b286---P27` (+6 more)
- **Likely cause:** Shamela Qur'an span insertion copied inline Mushaf verse-end markers like (١), (٢٢), (٢٨), (٦٠) between quoted verses inside commentary prose, looking indistinguishable from footnote callouts.
- **Remediation:** Strip parenthesized Arabic numerals (١)-(٢٨٦) embedded directly between contiguous Qur'anic quotation clauses while preserving genuine footnote markers (١)/(٢).

### 20. `GRP-C-FALSE-GREEN-ON-BLACK-INK` — Black-Ink Non-Qur'anic/Connective Words Falsely Tagged as Green Spans (`9` items, Track C, high severity, `extra-span`)
- **Sample IDs:** `C-282-a-G3`, `C-296-a-G1`, `C-398-b-G10`, `C-438-b-G4`, `C-753-b-G4` (+4 more)
- **Likely cause:** Color extraction or over-eager lexical matching turned black-ink metrical/connecting words (قَالَ، صِفْ، لعُلَى، مَن يُرِد، مَا، نُنجِ، هَلۡ، يَسۡتَوِي، أُخۡفِي) into spurious green Qur'an citations.
- **Remediation:** Delete the erroneous green spans from colors.json so these tokens remain black narrative/connective text matching qasim.pdf.

### 21. `GRP-E-LEGEND-CODE-TABLE-ERRORS` — Duplicate/Truncated Legend Keys & Imprecise Rawi Definitions in Code Table (`9` items, Track E, medium severity, `legend`)
- **Sample IDs:** `E-code-المكين---legend`, `E-code-ابنالعل---legend`, `E-code-ولدالعل---legend`, `E-code-دوري---legend`, `E-code-دمشقي---legend` (+4 more)
- **Likely cause:** Code legend construction created truncated duplicate keys missing final alif (ابنالعل alongside ابنالعلا, ولدالعل alongside ولدالعلا) and hardcoded single-imam labels for shared/plural codes (المكين, دوري, دمشقي).
- **Remediation:** Deduplicate truncated keys in colors.json/legend.md (remapping occurrences of ابنالعل->ابنالعلا and removing dead ولدالعل) and update المكين, دوري, and دمشقي descriptions.

### 22. `GRP-F-INCLUDES-SECTION-TITLE` — Section-Boundary Verse Timestamps Capturing Spoken Bab/Surah Heading (`9` items, Track F, medium severity, `includes-title`)
- **Sample IDs:** `F-445---`, `F-829---`, `F-952---`, `F-1014---`, `F-1038---` (+4 more)
- **Likely cause:** The audio aligner trimmed only leading/trailing silence at audio track edges (or merged tracks before s83), failing to exclude the reciter's spoken section title before the opening verse (vv. 952, 1038, 1115, 1121, 1134, 1160) or next title after closing verse (vv. 427/829/1014).
- **Remediation:** Detect the post-title/pre-next-title inter-section pause in each section file and set verse start/end boundaries after/before the spoken title segment.

### 23. `GRP-A-EMBEDDED-PUNCT-BEFORE-ALIF` — Stray Punctuation or Closing Quote Embedded Inside Final Alif (لَ.ا / لَ،ا / بِ«لَ»ا) (`7` items, Track A, medium severity, `letter`)
- **Sample IDs:** `A-621-b-1`, `A-854-a-1`, `A-936-a-1`, `A-1073-b--`, `A-1087-b--` (+2 more)
- **Likely cause:** PDF text-layer extraction or post-split punctuation attachment inserted end-of-verse period, comma, or guillemet immediately before trailing alif instead of after it (e.g., حُفَّلَ.ا, تَجَمَّلَ.ا, وَلَ.ا, تَحَصَّلَ.ا, العَلَ،ا, دَلِيلً،ا, بِ«لَ»ا).
- **Remediation:** Run a deterministic regex repair moving any [.،»] immediately preceding final ا to follow the completed word, and re-verify span offsets.

### 24. `GRP-A-SPACING-SPLIT-OR-MERGED` — Missing or Spurious Word-Boundary Spaces in Verse Text (`6` items, Track A, medium severity, `letter`)
- **Sample IDs:** `A-108-b-1`, `A-315-b--`, `A-530-b-1`, `A-741-b-1`, `A-1009-b--` (+1 more)
- **Likely cause:** PDF glyph x-coordinate kerning thresholds merged adjacent tokens (مَاهَا, وَبَعْدَلَا, هَايَا, مَاهِيَهۡ) or inserted spaces after prefixed letters/vocative particles (لِ قُنْبُلَا, يَٰ عِبَادِي).
- **Remediation:** Fix the 6 tokenization boundaries directly against qasim.pdf and update corresponding color span indices.

### 25. `GRP-B-HOMONYM-PERSON-MISLABEL` — Homonymous Reader/Rawi Names Collapsed to Wrong Legend Code Key (`6` items, Track B, high severity, `wrong-label`)
- **Sample IDs:** `B-35-a-R0`, `B-40-b-R2`, `B-40-b-R3`, `B-legend-دمشقي`, `B-187-b-R3` (+1 more)
- **Likely cause:** The red-span annotator keyed red text by surface string without disambiguating homonymous names/nisbahs across verses: أبوبكر (Asim in v.35 vs Shu'bah), حفص (al-Duri in v.40/305 vs Hafs), دوري (al-Kisa'i's rawi vs Abu Amr's), and دمشقي (Imam Ibn Amir in v.187 vs Hisham).
- **Remediation:** Introduce distinct legend code keys (or verse-scoped disambiguation) for Asim's kunyah, Hafs al-Duri, Kisa'i's al-Duri, and update codes['دمشقي'] to point to Ibn Amir.

### 26. `GRP-A-MULTI-TATWEEL-OCR` — Excessive Multi-Tatweel Runs Retained from PDF Justification (ـــــ) (`5` items, Track A, low severity, `letter`)
- **Sample IDs:** `A-409-b--`, `A-773-b-2`, `A-1047-b--`, `A-1068-a--`, `A-1084-a--`
- **Likely cause:** PDF line-justification kashidas extracted as sequences of 5-10 U+0640 characters inside single words (A-409-b--, A-773-b-2, A-1047-b--, A-1068-a--, A-1084-a--), leaving dangling medial glyphs.
- **Remediation:** Run a deterministic pass collapsing U+0640{2,} in verse text (removing standalone stretching while preserving single tatweels only where required by split spans) and recompute character offsets.

### 27. `GRP-B-V102-CONTESTED-CODES` — Verse 102 Non-Code Words Colored Red in PDF vs Al-Wafi Consensus (`4` items, Track B, high severity, `not-a-code`)
- **Sample IDs:** `B-102-a-R0`, `B-102-a-R1`, `B-102-b-R2`, `B-102-a-R0-extent`
- **Likely cause:** qasim.pdf printed كَلَّا, حُبَّ, and جِيدُهُ in red despite al-Wafi and Qira'at authorities stating v.102 contains no رمز, causing the PDF-matching color extractor to create spurious red spans (plus a partial-word extent bug on كَ inside كَلَّا).
- **Remediation:** Editorial policy decision: remove the three false red code spans (ك، ح، ج) on v.102 to match scholarly consensus, or convert to plain black text with an explanatory note.

### 28. `GRP-B-LIGATURE-SPAN-OVEREXTEND` — Single-Letter Red Symbol Over-Extended Across Lam-Alif Ligature (لَا / دَلَا) (`3` items, Track B, medium severity, `span-extent`)
- **Sample IDs:** `B-480-b-R1`, `B-777-b-R4`, `B-1067-b-R5`
- **Likely cause:** PDF bounding-box extraction for red ink treated the unitary lam-alif glyph (لا) or adjacent alif as a single red character span, capturing two letters (لَا in v.480/1067, دَلَا in v.777) for 1-letter codes ل (Hisham) and د (Ibn Kathir).
- **Remediation:** Restrict each red span to the first consonant only (لَ / دَ) and audit all lam-alif initial words in colors.json.

### 29. `GRP-C-HARF-ALBAB-MISCLASSIFIED` — Real Qur'anic Tokens Falsely Labeled 'حرف من حروف الباب، لا كلمة قرآنية' (`3` items, Track C, high severity, `wrong-note`)
- **Sample IDs:** `C-418-a-G3`, `C-381-b-G1`, `C-385-b-G3`
- **Likely cause:** Short Qur'anic green tokens (مَا of مَالِ/أَيًا مَا, يَاـ of يَٰعِبَادِىَ) were misclassified by a heuristic filter as alphabetical section-letter markers (حروف الباب) and stripped of q coordinates.
- **Remediation:** Restore proper Mushaf coordinates q (and w for split words) on these 3 real Qur'anic tokens and remove the false non-Qur'anic label.

### 30. `GRP-E-QURAN-TERMINOLOGY-LEFTOVER` — Leftover Qur'an-App Terminology ('السورة' / 'التلاوة') in Audio/Offline UI (`3` items, Track E, high severity, `ui-text`)
- **Sample IDs:** `E-all-006`, `E-all-007`, `AUDIT-E-ui-src-player-ts-249`
- **Likely cause:** Offline playback and audio status UI strings (src/player.ts, src/screens.tsx) were adapted from a Qur'an reader template and retained 'هذه السورة غير منزّلة' and 'التلاوة' instead of Shatibiyyah section/recitation terms.
- **Remediation:** Replace 'هذه السورة' with 'هذا الباب'/'هذا المقطع' (plus correct download path hint) and 'التلاوة' with 'القراءة الصوتية'.

## 3. Suspected Systematic Root Causes

| Cause ID | Title | Tracks | Fix Type | Related Groups |
|---|---|---|---|---|
| `CAUSE-01` | Turath HTML Line-Wrap & Stray Period Over-Fragmentation | D | `deterministic_script` | `GRP-D-TURATH-LINEWRAP-BREAKS-AND-STUBS`, `GRP-D-STRAY-PERIOD-SENTENCE-SPLITS` |
| `CAUSE-02` | Single-Anchor Greedy Mushaf Matching With Hafs Bias | C | `mixed` | `GRP-C-SINGLE-ANCHOR-TRUNCATED-Q`, `GRP-C-WRONG-SURAH-EARLY-OR-SECTION-DEFAULT`, `GRP-C-WRONG-AYAH-SURFACE-OR-QAYD` |
| `CAUSE-03` | Shamela Auto-Linker & Artifact Contamination in Al-Wafi Source | D | `mixed` | `GRP-D-SHAMELA-ASTERISK-ARTIFACTS`, `GRP-D-TURATH-HAFS-AUTOLINK-CORRUPTION`, `GRP-D-INLINE-AYAH-NUMBERS` |
| `CAUSE-04` | Heuristic Scope-Note Templating ('حيث وقع') & Span Misclassification | C | `manual_review` | `GRP-C-FALSE-HAYTHU-WAQA`, `GRP-C-MISSING-HAYTHU-WAQA`, `GRP-C-HARF-ALBAB-MISCLASSIFIED` |
| `CAUSE-05` | Multi-Verse Commentary Piece-Range Alignment Drift | D | `mixed` | `GRP-D-WRONG-PARTS-MULTI-VERSE-ALIGN` |
| `CAUSE-06` | PDF OCR / Text-Layer Normalization & Ink-Mask Boundary Errors | A,B,C | `mixed` | `GRP-A-YA-MAQSURA-FORM-MISMATCH`, `GRP-A-EMBEDDED-PUNCT-BEFORE-ALIF`, `GRP-A-SPACING-SPLIT-OR-MERGED`, `GRP-A-MULTI-TATWEEL-OCR`, `GRP-B-LIGATURE-SPAN-OVEREXTEND`, `GRP-C-PDF-INK-SPAN-BOUNDARY`, `GRP-C-FALSE-GREEN-ON-BLACK-INK` |
| `CAUSE-07` | Split Qur'anic Phrase Representation Lacking Unified w Link | C | `deterministic_script` | `GRP-C-MISSING-W-JOINED-WORD` |
| `CAUSE-08` | Upstream Digitization Print/OCR Typos & Clipped Clauses in Turath | D | `manual_review` | `GRP-D-TURATH-OCR-LETTER-AND-NAME-TYPOS`, `GRP-D-TURATH-TRUNCATIONS-AND-OMISSIONS` |
| `CAUSE-09` | Page-Level Footnote Scraper Attaching Notes to Final Block on Page | D | `deterministic_script` | `GRP-D-FOOTNOTE-MISATTRIBUTED-BLOCK` |
| `CAUSE-10` | Global Code Legend Collision on Homonyms & Truncated Duplicate Keys | B,E | `manual_review` | `GRP-B-HOMONYM-PERSON-MISLABEL`, `GRP-B-V102-CONTESTED-CODES`, `GRP-E-LEGEND-CODE-TABLE-ERRORS` |
| `CAUSE-11` | Unlocalized React UI Plurals & Leftover Qur'an Template Strings | E | `deterministic_script` | `GRP-E-ARABIC-NUMBER-AGREEMENT`, `GRP-E-QURAN-TERMINOLOGY-LEFTOVER` |
| `CAUSE-12` | Audio Forced-Aligner Snapping to Short Intra-Verse Pauses & Unstripped Titles | F | `mixed` | `GRP-F-INTRA-VERSE-PAUSE-MISALIGN`, `GRP-F-INCLUDES-SECTION-TITLE` |

## 4. Ungrouped Unique Findings Breakdown (`115` unique IDs)

These findings represent genuine one-off errors, bespoke scholarly disputes (`contradiction-opinion`), or heterogeneous prose/diacritic slips that require individual inspection rather than bulk pattern fixes:

- **Track A (`letter`): 15** — e.g. `A-1008-b--`, `A-108-b-2`, `A-1125-a--`, `A-185-b-1`, `A-223-b-1`, `A-484-a-1` (+9 more)
- **Track A (`shadda`): 1** — e.g. `A-586-b-2`
- **Track A (`tanwin`): 5** — e.g. `A-750-a-1`, `A-828-a-1`, `A-830-b-1`, `A-866-b-1`, `A-933-a-1`
- **Track A (`vowel`): 11** — e.g. `A-1047-a--`, `A-226-a-1`, `A-557-b-1`, `A-623-a-1`, `A-773-b-1`, `A-862-b-1` (+5 more)
- **Track B (`extra-span`): 1** — e.g. `B-392-b-R5`
- **Track B (`missing-span`): 2** — e.g. `B-392-b--`, `B-777-b--`
- **Track B (`not-a-code`): 1** — e.g. `B-1046-b-R4`
- **Track B (`span-extent`): 1** — e.g. `B-621-b-R2`
- **Track C (`missing-span`): 1** — e.g. `C-398-b--`
- **Track C (`wrong-note`): 5** — e.g. `C-572-b-G3-2`, `C-713-a-G1`, `C-713-a-G2`, `C-713-b-G4`, `C-737-b-G5`
- **Track D (`contradiction-opinion`): 10** — e.g. `D-803---P3`, `D-825---P2`, `D-b102---P10`, `D-b113---P14`, `D-b259---P8`, `D-b49---P16-contra` (+4 more)
- **Track D (`fidelity-source`): 53** — e.g. `D-785---P2`, `D-806---P1`, `D-b1043---P1-a`, `D-b1046---P1`, `D-b1079---P1`, `D-b108---P3` (+47 more)
- **Track D (`garbage`): 5** — e.g. `D-b262---P16`, `D-b274---P21`, `D-b295---P17`, `D-b343---P40`, `D-b48---P7`
- **Track D (`wrong-block`): 1** — e.g. `D-b227---P31`
- **Track D (`wrong-intro`): 1** — e.g. `D-i202---i202`
- **Track E (`title`): 2** — e.g. `E-all-001`, `E-sec79---title`

> **Note:** Among Track D's ungrouped `fidelity-source` findings is `D-b1079---P1` (which combines a leaked inline ayah number `(٢٨)` with typo `هّلك` -> `هَلَكَ`); among Track E's ungrouped items, `E-sec79---title` and `E-all-001` report the same single missing kasra on `سُورَةِ النَّبَأِ` in section 79 across `run1` and `rerun`.
