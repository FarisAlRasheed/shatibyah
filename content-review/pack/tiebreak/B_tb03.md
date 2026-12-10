# Tie-Break Pack `B_tb03` — Track B (11 disagreements)

PDF pages needed (batch-read all in Turn 1/2):
- `content-review/_ref/pages/p069.png`
- `content-review/_ref/pages/p070.png`
- `content-review/_ref/pages/p080.png`
- `content-review/_ref/pages/p096.png`
- `content-review/_ref/pages/p116.png`
- `content-review/_ref/pages/p129.png`
- `content-review/_ref/pages/p157.png`
- `content-review/_ref/pages/p161.png`

## Case: key=`385:R5` (chunk `c05`, verse `385`, item `R5`)
- PDF Page Image: `content-review/_ref/pages/p069.png`
### Verse 385 (sec 31: بَابُ الوَقْفِ عَلَى مَرْسُومِ الخَطِّ, PDF p.69)
- `a`: وَأَيࣰّا بِ: أَيࣰّا مَّا ⟦R2 «شَ» → حمزة والكسائي⟧فَا وَسِوَاهُمَا
- `b`: بِ: مَا، وَبِ: وَادِۦ ٱلنَّمۡلِ بِاليَا ⟦R5 «سَ» → أبو الحارث (راوي الكسائي)⟧ناً ⟦R6 «تَ» → الدوري (راوي الكسائي)⟧لَا
- `R5` [half `b`, 40:42, code=`س`, kind=`letter`]: «سَ» (word «سَناً») → أبو الحارث (راوي الكسائي)
- **Wafi Compact** (`b385`, v.385, p.183): المعنى: بين أن الوقف على أيّا من أَيًّا ما تَدْعُوا فَلَهُ الْأَسْماءُ الْحُسْنى بالإسراء. لحمزة والكسائي مع إبدال التنوين ألفا. ومعنى (وسواهما) بما أن الباقين من القراء وقفوا على (ما) فالباء في قوله (بما) بمعنى على هذا مفاد النظم، وقال ابن الجزري في النشر: والأرجح والأقرب للصواب جواز الوقف على كل من أَيًّا، وما لجميع القراء اتباعا للرسم لكونهما كلمتين انفصلتا رسما .. انتهى. أقول: ولا يجوز البدء بما، ولابتدعوا بل يتعين بأيا لجميع القراء.

### Run 1 Finding(s)
{"id": "B-385-b-R5", "track": "B", "chunk": "c05", "run": "run1", "verse": 385, "half": "b", "item": "R5", "category": "span-extent", "severity": "low", "confidence": 0.95, "current": "R5 [40:42]: «سَ» (word «سَناً», code=س → أبو الحارث)", "proposed": "Keep R5 as «سَ» in app data, noting that qasim.pdf p.69 has a typesetting coloring error on «سَناً».", "evidence": "PDF p.69 (printed p.67), v.385b: the entire word «سَنًا» is printed in red ink, whereas «تَلَا» has only «تَ» in red. However, «سَناً» is not a code-word in vv.52–55; «سَ» is the single-letter code for أبو الحارث (paired with R6 «تَ» in «تَلَا» for الدوري = الكسائي). (الوافي b385 omitted commentary on this clause.)", "reasoning": "R5 spans only «سَ» (40:42), which differs from the full-word red ink «سَنًا» in qasim.pdf p.69. Semantically colors.json is right and the PDF typesetter likely confused سَناً with سما, so this is a low-severity PDF-vs-data extent mismatch rather than a decoding bug."}
### Run 2 Finding(s)
*(none — run2 marked OK)*

## Case: key=`392:R5` (chunk `c05`, verse `392`, item `R5`)
- PDF Page Image: `content-review/_ref/pages/p070.png`
### Verse 392 (sec 32: بَابُ مَذَاهِبِهِمْ فِي يَاءَاتِ الإِضَافَةِ, PDF p.70)
- `a`: ذَرُونِىَ وَٱدۡعُونِى ٱذۡكُرُونِىَ فَتْحُهَا
- `b`: دَوَاءٌ، وَأَوۡزِعۡنِى مَعاً ⟦R4 «جَ» → ورش (راوي نافع)⟧ا⟦R5 «دَ» → ابن كثير⟧ ⟦R6 «هُ» → البزي (راوي ابن كثير)⟧طَّلَا
- `R5` [half `b`, 32:34, code=`د`, kind=`letter`]: «دَ» (word «جَادَ») → ابن كثير
- **Wafi Compact** (`b392`, v.392, p.185): المعنى: فتح ابن كثير الياء في: ذَرُونِي أَقْتُلْ مُوسى، ادْعُونِي أَسْتَجِبْ لَكُمْ. والموضعان بغافر، فَاذْكُرُونِي أَذْكُرْكُمْ بالبقرة. فتكون قراءة الباقين بالإسكان وهم نافع والبصري والشامي والكوفيين وفتح ورش والبزي الياء في: أَوْزِعْنِي أَنْ أَشْكُرَ نِعْمَتَكَ* في النمل والأحقاف. فتكون قراءة الباقين بالإسكان وهم قالون وقنبل والبصري والشامي والكوفيون. و(هطّلا) جمع هاطل وهو المطر المتتابع.

### Run 1 Finding(s)
{"id": "B-392-b-R5", "track": "B", "chunk": "c05", "run": "run1", "verse": 392, "half": "b", "item": "R5", "category": "extra-span", "severity": "high", "confidence": 0.98, "current": "R5 [32:34]: «دَ» (word «جَادَ», code=د → ابن كثير)", "proposed": "Remove R5 from «دَ» inside «جَادَ».", "evidence": "PDF p.70 (printed p.68), v.392b: in «جَادَ», only «جَ» (R4) is red ink; «ا» and «دَ» are black ink. الوافي (b392, printed p.186): «وفتح ورش والبزي الياء في: أَوْزِعْنِي أَنْ أَشْكُرَ نِعْمَتَكَ* في النمل والأحقاف. فتكون قراءة الباقين بالإسكان وهم قالون وقنبل والبصري والشامي والكوفيون.»", "reasoning": "R5 is on black ink in qasim.pdf p.70, starts mid-word on the final letter «دَ» of «جَادَ», and is not a code here: per الوافي, only ورش («جَ», R4) and البزي («هُ», R6) open the ya in «أَوْزِعْنِى», whereas قنبل reads with iskan (so ابن كثير «د» does not apply)."}
### Run 2 Finding(s)
{"id": "B-392-b-R5", "track": "B", "chunk": "c05", "run": "run2", "verse": 392, "half": "b", "item": "R5", "category": "not-a-code", "severity": "high", "confidence": 0.99, "current": "R5 [half b, 32:34, code=\"د\", kind=\"letter\"]: «دَ» (word «جَادَ») → ابن كثير", "proposed": "Remove red span R5 («دَ» inside «جَادَ»); only «جَ» (R4, ورش) and «هُ» (R6, البزي) are رموز here.", "evidence": "PDF p.70 (p070.png), verse 392b prints «دَ» at the end of «جَادَ» in red ink, which colors.json extracted as R5 (د = ابن كثير). However, الوافي (pack/D/c05.md, b392 P2–P3) states: «وفتح ورش والبزي الياء في: أَوْزِعْنِي أَنْ أَشْكُرَ نِعْمَتَكَ* في النمل والأحقاف. فتكون قراءة الباقين بالإسكان وهم قالون وقنبل والبصري والشامي والكوفيون.» And verse 46 / الوافي b46 P1 states that single-letter رموز are placed only at the beginnings of words («واضعا هذه الرموز في أوائل كلمات»).", "reasoning": "«دَ» is the final letter of «جَادَ», not a word-initial رمز, and ابن كثير (which would include قنبل) does not open «أَوْزِعْنِي»—only ورش («جَ») and البزي («هُ») do, while قنبل reads with iskan. The red ink on «دَ» in qasim.pdf is a printing error, and keeping R5 misleads students into attributing the reading to all of ابن كثير."}

## Case: key=`392:b:missing-span:-` (chunk `c05`, verse `392`, item `b`)
- PDF Page Image: `content-review/_ref/pages/p070.png`
### Verse 392 (sec 32: بَابُ مَذَاهِبِهِمْ فِي يَاءَاتِ الإِضَافَةِ, PDF p.70)
- `a`: ذَرُونِىَ وَٱدۡعُونِى ٱذۡكُرُونِىَ فَتْحُهَا
- `b`: دَوَاءٌ، وَأَوۡزِعۡنِى مَعاً ⟦R4 «جَ» → ورش (راوي نافع)⟧ا⟦R5 «دَ» → ابن كثير⟧ ⟦R6 «هُ» → البزي (راوي ابن كثير)⟧طَّلَا
- `R4` [half `b`, 29:31, code=`ج`, kind=`letter`]: «جَ» (word «جَادَ») → ورش (راوي نافع)
- `R5` [half `b`, 32:34, code=`د`, kind=`letter`]: «دَ» (word «جَادَ») → ابن كثير
- `R6` [half `b`, 35:37, code=`ه`, kind=`letter`]: «هُ» (word «هُطَّلَا») → البزي (راوي ابن كثير)
- **Wafi Compact** (`b392`, v.392, p.185): المعنى: فتح ابن كثير الياء في: ذَرُونِي أَقْتُلْ مُوسى، ادْعُونِي أَسْتَجِبْ لَكُمْ. والموضعان بغافر، فَاذْكُرُونِي أَذْكُرْكُمْ بالبقرة. فتكون قراءة الباقين بالإسكان وهم نافع والبصري والشامي والكوفيين وفتح ورش والبزي الياء في: أَوْزِعْنِي أَنْ أَشْكُرَ نِعْمَتَكَ* في النمل والأحقاف. فتكون قراءة الباقين بالإسكان وهم قالون وقنبل والبصري والشامي والكوفيون. و(هطّلا) جمع هاطل وهو المطر المتتابع.

### Run 1 Finding(s)
{"id": "B-392-b--", "track": "B", "chunk": "c05", "run": "run1", "verse": 392, "half": "b", "item": "-", "category": "missing-span", "severity": "high", "confidence": 0.98, "current": "No red span on «دَ» in «دَوَاءٌ،» (0:2)", "proposed": "Add red span on «دَ» (0:2) in «دَوَاءٌ،» with code «د» (ابن كثير).", "evidence": "PDF p.70 (printed p.68), v.392b: initial «دَ» of «دَوَاءٌ،» is printed in red ink while «وَاءٌ» is black. الوافي (b392, printed p.185): «المعنى: فتح ابن كثير الياء في: ذَرُونِي أَقْتُلْ مُوسى، ادْعُونِي أَسْتَجِبْ لَكُمْ. والموضعان بغافر، فَاذْكُرُونِي أَذْكُرْكُمْ بالبقرة.»", "reasoning": "«دَ» in «دَوَاءٌ،» is the single-letter رمز «د» for ابن كثير governing «ذَرُونِىَ وَٱدۡعُونِى ٱذۡكُرُونِىَ فَتْحُهَا» in v.392a. It is red in qasim.pdf p.70 but missing from colors.json (the span was mistakenly placed on the final «دَ» of «جَادَ» as R5)."}
### Run 2 Finding(s)
{"id": "B-392-b--", "track": "B", "chunk": "c05", "run": "run2", "verse": 392, "half": "b", "item": "-", "category": "missing-span", "severity": "high", "confidence": 0.98, "current": "دَوَاءٌ، (no red span on «دَ»)", "proposed": "Add red span [0, 2] on «دَ» (word «دَوَاءٌ،») with code \"د\" (ابن كثير)", "evidence": "PDF p.70 (p070.png), verse 392b: the initial letter «دَ» in «دَوَاءٌ،» is printed in red ink while «وَاءٌ،» is black. الوافي (pack/D/c05.md, b392 P0): «فتح ابن كثير الياء في: ذَرُونِي أَقْتُلْ مُوسى، ادْعُونِي أَسْتَجِبْ لَكُمْ. والموضعان بغافر، فَاذْكُرُونِي أَذْكُرْكُمْ بالبقرة.»", "reasoning": "«دَ» at the start of «دَوَاءٌ،» is the red رمز «د» standing for ابن كثير for the three preceding ya'at (ذروني، ادعوني، اذكروني). It is coloured red in sources/qasim.pdf p.70 and confirmed by الوافي, but omitted from colors.json."}

## Case: key=`480:R1` (chunk `c06`, verse `480`, item `R1`)
- PDF Page Image: `content-review/_ref/pages/p080.png`
### Verse 480 (sec 35: سُورَةُ البَقَرَةِ, PDF p.80)
- `a`: وَفِيهَا وَفِي نَصِّ النِّسَاءِ ثَلاَثَةٌ
- `b`: أَوَاخِرُ إِبۡرَٰهَـٰمُ ⟦R1 «لَا» → هشام (راوي ابن عامر)⟧حَ وَجَمَّلاَ
- `R1` [half `b`, 24:27, code=`ل`, kind=`letter`]: «لَا» (word «لَاحَ») → هشام (راوي ابن عامر)
- **Wafi Compact** (`b480`, v.480-484, p.209): ضمير فيها يعود على السورة التي يتحدث عن اختلاف القراء في مواضع الاختلاف فيها، وهي سورة البقرة، يعني أن المرموز له باللام وهو هشام قرأ لفظ إِبْراهِيمَ* بفتح الهاء وألف بعدها في جميع المواضع في سورة البقرة كما يدل على ذلك إطلاق كلامه وكذلك قرأ بفتح الهاء وألف بعدها في المواضع الثلاثة الأخيرة في سورة النساء وهي: وَاتَّبَعَ مِلَّةَ إِبْراهِيمَ حَنِيفًا، وَاتَّخَذَ اللَّهُ إِبْراهِيمَ خَلِيلًا، وَأَوْحَيْنا إِلى إِبْراهِيمَ واحترز بالمواضع الأخيرة عن الموضع الأول منها وهو: فَقَدْ آتَيْنا آلَ إِبْراهِيمَ فإن هشاما يقرؤه كالجماعة.

### Run 1 Finding(s)
{"id": "B-480-b-R1", "track": "B", "chunk": "c06", "run": "run1", "verse": 480, "half": "b", "item": "R1", "category": "span-extent", "severity": "medium", "confidence": 0.95, "current": "لَا", "proposed": "لَ", "evidence": "p080.png (printed p.78) 480b colors the ligature «لَا» of «لَاحَ» in red (with «حَ» in black), and pack/B/c06.md R1 [half b, 24:27, code=ل] spans «لَا». By v.45–46 and Wafi b480 («المرموز له باللام وهو هشام»), only the initial letter «لَ» is the code letter for هشام.", "reasoning": "Single-letter رمز «ل» (هشام) is over-extended to cover two letters «لَا» in «لَاحَ» because of the lam-alif ligature in the PDF; the span should cover only the code letter «لَ»."}
### Run 2 Finding(s)
{"id": "B-480-b-R1", "track": "B", "chunk": "c06", "run": "run2", "verse": 480, "half": "b", "item": "R1", "category": "span-extent", "severity": "medium", "confidence": 0.95, "current": "«لَا» (24:27 in «لَاحَ»)", "proposed": "«لَ» (24:26 in «لَاحَ»)", "evidence": "PDF p.80 (printed p.78) v.480b prints the lam-alif ligature «لَا» in red inside «لَاحَ», and pack/B/c06.md records R1 [half b, 24:27, code=`ل`, kind=`letter`]: «لَا» (word «لَاحَ») → هشام (راوي ابن عامر). Per v.45 and legend.md, only the first letter «لَ» is the رمز for هشام.", "reasoning": "Single-letter code «ل» (هشام) covers two letters «لَا» instead of just «لَ» because the Arabic lam-alif ligature was colored as a single glyph in qasim.pdf."}

## Case: key=`621:R2` (chunk `c07`, verse `621`, item `R2`)
- PDF Page Image: `content-review/_ref/pages/p096.png`
### Verse 621 (sec 38: سُورَةُ المَائِدَةِ, PDF p.96)
- `a`: وَقَبْلَ يَقُولُ الوَاوُ ⟦R1 «غُ» → الكوفيون وأبو عمرو (عاصم وحمزة والكسائي وأبو عمرو)⟧صْنٌ وَرَافِعٌ
- `b`: سِوَى ⟦R2 «ابْنِ العَلَ» → أبو عمرو (ابن العلاء)⟧،ا مَن يَرۡتَدِدۡ ⟦R4 «عَمَّ» → نافع وابن عامر⟧ مُرْسَلَا
- `R2` [half `b`, 6:18, code=`ابنالعل`, kind=`name`]: «ابْنِ العَلَ» (word «ابْنِ العَلَ،ا») → أبو عمرو (ابن العلاء)
- **Wafi Compact** (`b621`, v.621-622, p.252): قرأ أبو عمرو والكوفيون: وَيَقُولُ الَّذِينَ آمَنُوا أَهؤُلاءِ الَّذِينَ أَقْسَمُوا بواو قبل يقول وقرأ غيرهم بغير واو. وقرأ السبعة سوى أبي عمرو برفع لام وَيَقُولُ وقرأ أبو عمرو بنصبها فيتحصل من هذا أن نافعا وابن كثير وابن عامر يقرءون بحذف الواو ورفع اللام. وأن أبا عمرو يقرأ بإثبات الواو ونصب اللام. وأن الكوفيين يقرءون بإثبات الواو ورفع اللام. وقرأ نافع وابن عامر مَنْ يَرْتَدِدْ مِنْكُمْ عَنْ دِينِهِ بفك الإدغام أى بدالين خفيفتين الأولى مكسورة والثانية ساكنة كما لفظ به. وقرأ غيرهما بدال واحدة مفتوحة مشددة. وقوله (مرسلا) حال من ضمير عم الراجع للفظ (يرتدد) يعنى أن هذا اللفظ على قراءة نافع وابن عامر بدالين أرسل وأطلق من عقال الإدغام.

### Run 1 Finding(s)
{"id": "B-621-b-R2", "track": "B", "chunk": "c07", "run": "run1", "verse": 621, "half": "b", "item": "R2", "category": "span-extent", "severity": "medium", "confidence": 0.98, "current": "«ابْنِ العَلَ» (word «ابْنِ العَلَ،ا»)", "proposed": "«ابْنِ العَلَا» (word «ابْنِ العَلَا،»)", "evidence": "PDF p. 96 (printed 94), verse 621 half b shows «ابْنِ العَلَا» completely in red ink (including the final alif in the لا ligature) followed by a black comma «،»; Wafi b621 confirms the code refers to أبو عمرو (ابن العلاء).", "reasoning": "In half b (سِوَى ⟦R2 «ابْنِ العَلَ»⟧،ا مَن يَرۡتَدِدۡ ⟦R4 «عَمَّ»⟧ مُرْسَلَا), the comma was misplaced before the final alif of «العَلَا», truncating the red span R2 at «ابْنِ العَلَ» and leaving «،ا» outside the span."}
### Run 2 Finding(s)
{"id": "B-621-b-R2", "track": "B", "chunk": "c07", "run": "run2", "verse": 621, "half": "b", "item": "R2", "category": "span-extent", "severity": "medium", "confidence": 1.0, "current": "⟦R2 «ابْنِ العَلَ» → أبو عمرو (ابن العلاء)⟧،ا (code=ابنالعل, word «ابْنِ العَلَ،ا»)", "proposed": "⟦R2 «ابْنِ العَلَا» → أبو عمرو (ابن العلاء)⟧، (code=ابنالعلا, word «ابْنِ العَلَا،»)", "evidence": "PDF p.96 (printed p.94), verse 621 half b: «سِوَى ابْنِ العَلَا، مَن يَرْتَدِدْ عَمَّ مُرْسَلَا» — the entire name «ابْنِ العَلَا» (including the final «ا») is printed in red ink, followed by a black comma «،».", "reasoning": "The span R2 stops one letter early at «ابْنِ العَلَ» (using truncated code key `ابنالعل`) because the comma «،» was placed before the final alif «ا» («ابْنِ العَلَ،ا»), leaving «ا» uncoloured outside the span. Both the text order («ابْنِ العَلَا،») and the red span extent («ابْنِ العَلَا» with code `ابنالعلا`) should cover the full red name shown on PDF p.96."}

## Case: key=`777:R4` (chunk `c09`, verse `777`, item `R4`)
- PDF Page Image: `content-review/_ref/pages/p116.png`
### Verse 777 (sec 45: سُورَةُ يُوسُفَ, PDF p.116)
- `a`: وَهِيتَ بِكَسْرٍ ⟦R1 «أَ» → نافع⟧صْلُ ⟦R2 «كُ» → ابن عامر⟧فْءٍ وَهَمْزُهُ
- `b`: لِسَانٌ وَضَمُّ التَّا ⟦R3 «لِ» → هشام (راوي ابن عامر)⟧وَا خُلْفِهِ ⟦R4 «دَلَا» → ابن كثير⟧
- `R4` [half `b`, 38:43, code=`د`, kind=`letter`]: «دَلَا» (word «دَلَا») → ابن كثير
- **Wafi Compact** (`b777`, v.777, p.295): قرأ نافع وابن عامر: وَقالَتْ هَيْتَ لَكَ بكسر الهاء فتكون قراءة غيرهما بفتحها، وقرأ هشام بهمزة ساكنة بعد الهاء، فتكون قراءة غيره بياء ساكنة. وقرأ ابن كثير وهشام بخلف عنه بضم التاء؛ فتكون قراءة غيرهما بفتحها. والخلاصة: أن نافعا وابن ذكوان يقرءان بهاء مكسورة وبعدها ياء ساكنة مع فتح التاء، ويقرأ هشام بكسر الهاء وبعدها همزة ساكنة، وله في التاء وجهان: الفتح والضم وقرأ ابن كثير بفتح الهاء وبعدها ياء ساكنة مع ضم التاء وقرأ أبو عمرو والكوفيون بفتح الهاء وبعدها ياء ساكنة مع فتح التاء.

### Run 1 Finding(s)
{"id": "B-777-b-R4", "track": "B", "chunk": "c09", "run": "run1", "verse": 777, "half": "b", "item": "R4", "category": "span-extent", "severity": "medium", "confidence": 0.98, "current": "«دَلَا»", "proposed": "«دَ»", "evidence": "PDF p.116 (printed p.114), v.777b shows only «دَ» in red ink and «لَا» in black ink; الوافي b777 P1 (printed p.295): «وقرأ ابن كثير وهشام بخلف عنه بضم التاء».", "reasoning": "In v.777b «دَلَا», only the initial letter «دَ» is a رمز for Ibn Kathir (code «د»); «لَا» is black text completing the word and must not be included in the red span."}
### Run 2 Finding(s)
{"id": "B-777-b-R4", "track": "B", "chunk": "c09", "run": "run2", "verse": 777, "half": "b", "item": "R4", "category": "span-extent", "severity": "medium", "confidence": 1.0, "current": "R4 [half b, 38:43, code=«د», kind=«letter»]: «دَلَا» (word «دَلَا»)", "proposed": "R4 [half b, 38:40, code=«د», kind=«letter»]: «دَ» (word «دَلَا»)", "evidence": "PDF p.116 (printed p.114), verse 777b shows only «دَ» in red ink and «لَا» in black ink.", "reasoning": "«د» is a single-letter رمز for ابن كثير. In the PDF only «دَ» is red while «لَا» is black to complete the rhyme word «دَلَا», so R4 extends across the entire word (38:43) instead of just «دَ» (38:40)."}

## Case: key=`777:b:missing-span:-` (chunk `c09`, verse `777`, item `b`)
- PDF Page Image: `content-review/_ref/pages/p116.png`
### Verse 777 (sec 45: سُورَةُ يُوسُفَ, PDF p.116)
- `a`: وَهِيتَ بِكَسْرٍ ⟦R1 «أَ» → نافع⟧صْلُ ⟦R2 «كُ» → ابن عامر⟧فْءٍ وَهَمْزُهُ
- `b`: لِسَانٌ وَضَمُّ التَّا ⟦R3 «لِ» → هشام (راوي ابن عامر)⟧وَا خُلْفِهِ ⟦R4 «دَلَا» → ابن كثير⟧
- `R1` [half `a`, 17:19, code=`أ`, kind=`letter`]: «أَ» (word «أَصْلُ») → نافع
- `R2` [half `a`, 24:26, code=`ك`, kind=`letter`]: «كُ» (word «كُفْءٍ») → ابن عامر
- `R3` [half `b`, 23:25, code=`ل`, kind=`letter`]: «لِ» (word «لِوَا») → هشام (راوي ابن عامر)
- `R4` [half `b`, 38:43, code=`د`, kind=`letter`]: «دَلَا» (word «دَلَا») → ابن كثير
- **Wafi Compact** (`b777`, v.777, p.295): قرأ نافع وابن عامر: وَقالَتْ هَيْتَ لَكَ بكسر الهاء فتكون قراءة غيرهما بفتحها، وقرأ هشام بهمزة ساكنة بعد الهاء، فتكون قراءة غيره بياء ساكنة. وقرأ ابن كثير وهشام بخلف عنه بضم التاء؛ فتكون قراءة غيرهما بفتحها. والخلاصة: أن نافعا وابن ذكوان يقرءان بهاء مكسورة وبعدها ياء ساكنة مع فتح التاء، ويقرأ هشام بكسر الهاء وبعدها همزة ساكنة، وله في التاء وجهان: الفتح والضم وقرأ ابن كثير بفتح الهاء وبعدها ياء ساكنة مع ضم التاء وقرأ أبو عمرو والكوفيون بفتح الهاء وبعدها ياء ساكنة مع فتح التاء.

### Run 1 Finding(s)
*(none — run1 marked OK)*
### Run 2 Finding(s)
{"id": "B-777-b--", "track": "B", "chunk": "c09", "run": "run2", "verse": 777, "half": "b", "item": "-", "category": "missing-span", "severity": "high", "confidence": 1.0, "current": "لِسَانٌ (no red span on «لِ»)", "proposed": "R at 0:2, code=«ل», kind=«letter»: «لِ» (word «لِسَانٌ») → هشام (راوي ابن عامر)", "evidence": "PDF p.116 (printed p.114), verse 777b shows «لِ» of «لِسَانٌ» in red ink; الوافي (b777, v.777, p.295): «وقرأ هشام بهمزة ساكنة بعد الهاء، فتكون قراءة غيره بياء ساكنة.»", "reasoning": "In v.777b, the initial «لِ» of «لِسَانٌ» is printed in red on p.116 and is the رمز «ل» for هشام (راوي ابن عامر) indicating hamza after the ha' in «هِيتَ» («وَهَمْزُهُ لِسَانٌ»), but it has no red span in colors.json."}

## Case: key=`863:R1` (chunk `c10`, verse `863`, item `R1`)
- PDF Page Image: `content-review/_ref/pages/p129.png`
### Verse 863 (sec 52: سُورَةُ مَرْيَمَ, PDF p.129)
- `a`: وَمِن تَحۡتِهَا اكْسِرْ وَاخْفِضِ ⟦R1 «ا» → نافع⟧لدَّهْرَ ⟦R2 «عَ» → حفص (راوي عاصم)⟧نْ ⟦R3 «شَ» → حمزة والكسائي⟧ذاً
- `b`: وَخَفَّ تَسَٰقَطۡ ⟦R5 «فَ» → حمزة⟧اصِلًا فَتُحُمِّلَا
- `R1` [half `a`, 34:35, code=`أ`, kind=`letter`]: «ا» (word «الدَّهْرَ») → نافع
- **Wafi Compact** (`b863`, v.863-864, p.317): قرأ نافع وحفص وحمزة والكسائي بكسر ميم مِنْ وخفض تاء تَحْتِها في: مِنْ تَحْتِها وقرأ غيرهم بفتح ميم من ونصب تاء تحتها. وقرأ حمزة تسقط بتخفيف السين، وقرأ حفص بضم التاء وتخفيف السين وكسر القاف فتكون قراءة حمزة بفتح التاء والقاف وتخفيف السين، وقراءة الباقين بفتح التاء والقاف وتشديد السين.

### Run 1 Finding(s)
*(none — run1 marked OK)*
### Run 2 Finding(s)
{"id": "B-863-a-R1", "track": "B", "chunk": "c10", "run": "run2", "verse": 863, "half": "a", "item": "R1", "category": "extra-span", "severity": "low", "confidence": 0.95, "current": "⟦R1 «ا» → نافع⟧لدَّهْرَ", "proposed": "الدَّهْرَ (black in PDF, though semantically «ا» is indeed the رمز for نافع)", "evidence": "PDF p.129 (printed 127), v.863a prints «الدَّهْرَ» entirely in black ink (only «عَ» in «عَنْ» and «شَ» in «شَذاً» are red). الوافي (b863, p.317) confirms: «قرأ نافع وحفص وحمزة والكسائي بكسر ميم مِنْ وخفض تاء تَحْتِها في: مِنْ تَحْتِها».", "reasoning": "In sources/qasim.pdf (p.129, v.863a), the initial alif «ا» of «الدَّهْرَ» is printed in black ink, whereas colors.json marks R1 [34:35, code=أ] in red for نافع. Relative to the PDF image this is an extra red span, though الوافي confirms «ا» is indeed the رمز for نافع here (so it appears to be a PDF colouring omission rather than an erroneous code)."}

## Case: key=`1046:R4` (chunk `c11`, verse `1046`, item `R4`)
- PDF Page Image: `content-review/_ref/pages/p157.png`
### Verse 1046 (sec 73: وَمِنْ سُورَةِ مُحَمَّدٍ ﷺ إِلَى الرَّحْمَٰنِ, PDF p.157)
- `a`: وَفِي ٱلصَّعۡقَةِ اقْصُرْ مُسْكِنَ العَيْنِ ⟦R1 «رَ» → الكسائي⟧اوِياً
- `b`: وَقَوۡمِ بِخَفْضِ المِيمِ ⟦R3 «شَ» → حمزة والكسائي⟧رَّفَ ⟦R4 «حُ» → أبو عمرو⟧مَّلَا.
- `R4` [half `b`, 34:36, code=`ح`, kind=`letter`]: «حُ» (word «حُمَّلَا.») → أبو عمرو
- **Wafi Compact** (`b1046`, v.1046, p.363): قرأ الكسائي: فأخذتهم الصّعقة بقصر الصاد أي حذف الألف بعدها وبسكون العين، فتكون قراءة الغير بمدّ الصاد أي إثبات ألف بعدها مع كسر العين ولا يخفى أن كسر العين للباقين لا يؤخذ من الضد؛ لأن الضد الإسكان الفتح، فكان على الناظم أن يقول مسكن الكسر. وقال بعض الشارحين: إن كسر العين يؤخذ من نظيره الجمع عليه نحو: فَأَخَذَتْكُمُ الصَّاعِقَةُ، فَأَخَذَتْهُمْ صاعِقَةُ الْعَذابِ. وقرأ حمزة والكسائي: وَقَوْمَ نُوحٍ بخفض الميم فتكون قراءة الباقين بنصبها.

### Run 1 Finding(s)
{"id": "B-1046-b-R4", "track": "B", "chunk": "c11", "run": "run1", "verse": 1046, "half": "b", "item": "R4", "category": "not-a-code", "severity": "high", "confidence": 1.0, "current": "«حُ» (word «حُمَّلَا.») → أبو عمرو", "proposed": "Remove red code span R4 on «حُ» in «حُمَّلَا.» (treat as plain black text, not a رمز)", "evidence": "الوافي في شرح الشاطبية (b1046, printed p.363): «وقرأ حمزة والكسائي: وَقَوْمَ نُوحٍ بخفض الميم فتكون قراءة الباقين بنصبها.»; Q51:46 (quran-uthmani.txt): «وَقَوْمَ نُوحٍ مِّن قَبْلُ»; PDF p.157 (printed 155, v.1046b) colors «حُ» in «حُمَّلَا» red.", "reasoning": "In v.1046b (وَقَوۡمِ بِخَفْضِ المِيمِ شَرَّفَ حُمَّلَا), R3 «شَ» in «شَرَّفَ» encodes حمزة والكسائي for reading وَقَوْمِ نُوحٍ with khafd of the mim. Per الوافي (p.363), all remaining readers—including أبو عمرو—read وَقَوْمَ with nasb. «حُمَّلَا» is not a رمز for أبو عمرو (it completes the verse/rhyme as the object of شَرَّفَ). The red ink on «حُ» in qasim.pdf (p.157) is a coloring slip, and decoding it as أبو عمرو would cause students to memorise an incorrect reading."}
### Run 2 Finding(s)
*(none — run2 marked OK)*

## Case: key=`1067:R5` (chunk `c12`, verse `1067`, item `R5`)
- PDF Page Image: `content-review/_ref/pages/p161.png`
### Verse 1067 (sec 76: وَمِنْ سُورَةِ المُجَادَلَةِ إِلَى سُورَةِ نُونْ, PDF p.161)
- `a`: وَفِي رُسُلِي اليَا. يُخۡرِبُونَ الثَّقِيلَ ⟦R2 «حُ» → أبو عمرو⟧زْ
- `b`: وَمَعْ دُولَةࣱ أَنِّثْ تَكُونَ بِخُلْفِ ⟦R5 «لَا» → هشام (راوي ابن عامر)⟧
- `R5` [half `b`, 40:43, code=`ل`, kind=`letter`]: «لَا» (word «لَا») → هشام (راوي ابن عامر)
- **Wafi Compact** (`b1067`, v.1067, p.369): في سورة المجادلة ياء إضافة واحدة وهي وَرُسُلِي إِنَّ اللَّهَ وقرأ أبو عمرو: يُخْرِبُونَ بُيُوتَهُمْ بتشديد الراء ويلزمه فتح الخاء وقرأ غيره بتخفيف الراء ويلزمه سكون الخاء. وقوله (ومع دولة أنث يكون بخلف لا) معناه: أن هشاما يقرأ برفع تاء دُولَةً كما لفظ به قولا واحدا وله في لفظ يَكُونَ الواقع قبل لفظ دُولَةً التأنيث بخلف عنه؛ فله فيه التأنيث والتذكير، فليس لهشام في لفظ دولة إلا الرفع وله في لفظ يكون التأنيث والتذكير، وقرأ غير هشام يكون بالتذكير ودولة بالنصب.

### Run 1 Finding(s)
{"id": "B-1067-b-R5", "track": "B", "chunk": "c12", "run": "run1", "verse": 1067, "half": "b", "item": "R5", "category": "span-extent", "severity": "medium", "confidence": 0.95, "current": "«لَا» [40:43, code=ل] in «بِخُلْفِ لَا»", "proposed": "«لَ» [40:42, code=ل]", "evidence": "PDF p.161 (printed 159) shows the ligature «لَا» at the end of 1067b in red ink; Wafi p.369 explains: «أن هشاما يقرأ...» (code ل).", "reasoning": "A single-letter رمز only consists of the first letter of the word (v. 46). Because «لا» is rendered as a single ligature glyph in the PDF font, both «لَ» and «ا» appear red, and R5 includes «ا» (40:43). Only «لَ» (40:42) is the code for هشام."}
### Run 2 Finding(s)
{"id": "B-1067-b-R5", "track": "B", "chunk": "c12", "run": "run2", "verse": 1067, "half": "b", "item": "R5", "category": "span-extent", "severity": "medium", "confidence": 0.9, "current": "R5 covers «لَا» (40:43) in «لَا» with code «ل» (هشام).", "proposed": "Restrict R5 to «لَ» (40:42) so the single-letter code «ل» (هشام) does not include the trailing «ا» (which is the code letter for نافع).", "evidence": "PDF p.161 (printed 159), v.1067b renders the entire ligature «لَا» in red; pack/B/c12_part1.md R5 [half b, 40:43, code=ل, kind=letter]: «لَا»; Wafi Compact b1067 (p.369): «أن هشاما يقرأ برفع تاء دولة... وله في لفظ يكون التأنيث والتذكير».", "reasoning": "Because «لا» is a single typographic ligature in the PDF, the red ink covers both ل and ا, and R5 captures «لَا» (>1 base letter) for the single-letter code ل (هشام). For students memorising the رموز, highlighting «ا» alongside «ل» risks suggesting نافع (أ) participates in the reading."}

## Case: key=`1068:R2` (chunk `c12`, verse `1068`, item `R2`)
- PDF Page Image: `content-review/_ref/pages/p161.png`
### Verse 1068 (sec 76: وَمِنْ سُورَةِ المُجَادَلَةِ إِلَى سُورَةِ نُونْ, PDF p.161)
- `a`: وَكَسْرُ جِــــــدَٰرٍ ضُمَّ وَالفَتْحُ وَاقْصُرُوا
- `b`: ⟦R1 «ذَ» → الكوفيون وابن عامر (عاصم وحمزة والكسائي وابن عامر)⟧وِي ⟦R2 «إِ» → نافع⟧سْوَةٍ، إِنِّى بِيَاءٍ تَوَصَّلاَ.
- `R2` [half `b`, 6:8, code=`أ`, kind=`letter`]: «إِ» (word «إِسْوَةٍ،») → نافع
- **Wafi Compact** (`b1068`, v.1068, p.369): قرأ نافع وابن عامر والكوفيون: أَوْ مِنْ وَراءِ جُدُرٍ بضم كسر الجيم وضم فتح الدال والقصر أي: حذف الألف بعد الدال وتقدير البيت: ضم كسر الجيم وضم فتح الدال وحذف الألف بعدها، فتكون قراءة ابن كثير وأبي عمرو بكسر الجيم وفتح الدال ومدها أي إثبات ألف بعدها وفي سورة الحشر ياء إضافة واحدة: إِنِّي أَخافُ اللَّهَ.

### Run 1 Finding(s)
{"id": "B-1068-b-R2", "track": "B", "chunk": "c12", "run": "run1", "verse": 1068, "half": "b", "item": "R2", "category": "extra-span", "severity": "low", "confidence": 0.9, "current": "«إِ» [6:8, code=أ] in «إِسْوَةٍ،» → نافع", "proposed": "Keep R2 («إِ» → نافع) semantically; note PDF p.161 misprints «إِسْوَةٍ» in green ink instead of red «إِ» + black «سْوَةٍ»", "evidence": "PDF p.161 (printed 159) prints the entire word «إِسْوَةٍ» in green ink with no red ink on «إِ». However, Wafi p.369 explicitly states: «قرأ نافع وابن عامر والكوفيون: أَوْ مِنْ وَراءِ جُدُرٍ».", "reasoning": "By PDF color alone, R2 has no red ink (green in qasim.pdf, likely a coloring mistake treating «إِسْوَةٍ» as a Qur'anic word). However, Wafi p.369 confirms that نافع is included in this reading, and since «ذَ» in «ذَوِي» only covers الكوفيون وابن عامر, «إِ» («أ») is genuinely the رمز for نافع and should not be deleted."}
### Run 2 Finding(s)
*(none — run2 marked OK)*
