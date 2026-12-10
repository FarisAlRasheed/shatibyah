# Tie-Break Pack `C_tb25` — Track C (11 disagreements)

PDF pages needed (batch-read all in Turn 1/2):
- `content-review/_ref/pages/p136.png`
- `content-review/_ref/pages/p138.png`
- `content-review/_ref/pages/p139.png`
- `content-review/_ref/pages/p140.png`
- `content-review/_ref/pages/p150.png`
- `content-review/_ref/pages/p151.png`
- `content-review/_ref/pages/p152.png`
- `content-review/_ref/pages/p154.png`
- `content-review/_ref/pages/p155.png`
- `content-review/_ref/pages/p157.png`

## Case: key=`910:G2` (chunk `c10`, verse `910`, item `G2`)
- PDF Page Image: `content-review/_ref/pages/p136.png`
### Verse 910 (sec 56: سُورَةُ المُؤْمِنِينَ, PDF p.136)
- `a`: وَفِي ⦃G0 «إِنَّهُمۡ» → المؤمنون 23:111⦄ كَسْرٌ شَرِيفٌ، وَ⦃G2 «تُرۡجَعُو» → المؤمنون 23:115⦄
- `b`: ⦃G3 «نَ» → المؤمنون 23:115⦄ فِي الضَّمِّ فَتْحٌ وَاكْسِرِ الجِيمَ وَاكْمُلَا
- `G2` [half `a`, 34:43]: «تُرۡجَعُو» (word «وَتُرۡجَعُو») | x: «لا ترجعون»
  - Simple-clean precheck: q_len=1, q[0]=23:115 | sec_kind=surah`سورة المؤمنين` | simple_exact=1 (first=(23, 115)), norm_hits=1 (first=(23, 115)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[23]
  - Mushaf `23:115` (المؤمنون): أَفَحَسِبْتُمْ أَنَّمَا خَلَقْنَٰكُمْ عَبَثًا وَأَنَّكُمْ إِلَيْنَا لَا تُرْجَعُونَ
- **Wafi Compact** (`b910`, v.910, p.327): قرأ حمزة والكسائي: أَنَّهُمْ هُمُ الْفائِزُونَ بكسر الهمز، والباقون بفتحها. وقرأ أيضا: وَأَنَّكُمْ إِلَيْنا لا تُرْجَعُونَ بفتح ضم التاء وكسر الجيم، وقرأ غيرهما بضم التاء وفتح الجيم وقوله: (وأكملا) بهمزة وصل وضم الميم وإبدال نون التوكيد الخفيفة ألفا أي: صر كاملا بمعرفة هذه القراءات وتوجيهها.

### Run 1 Finding(s)
{"id": "C-910-a-G2", "track": "C", "chunk": "c10", "run": "run1", "verse": 910, "half": "a", "item": "G2", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "G2 («تُرۡجَعُو») and G3 («نَ») have no w field", "proposed": "Set w=\"تُرۡجَعُونَ\" on both G2 (half a) and G3 (half b)", "evidence": "Verse 910 splits the word «تُرۡجَعُونَ» across half a (G2 «تُرۡجَعُو») and half b (G3 «نَ»).", "reasoning": "Joined word w is missing on a green Qur'anic word split across the two halves."}
### Run 2 Finding(s)
{"id": "C-910-a-G2", "track": "C", "chunk": "c10", "run": "run2", "verse": 910, "half": "a", "item": "G2", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "G2 («تُرۡجَعُو») and G3 («نَ») lack joined word w", "proposed": "Set w: \"تُرۡجَعُونَ\" on both G2 and G3", "evidence": "PDF p136.png v.910a-b splits «تُرْجَعُو / نَ» across the two halves (compare v.896, v.901, v.906, v.922, v.929 where split words carry w).", "reasoning": "The split Qur'anic word across halves lacks the joined word attribute w."}

## Case: key=`923:G0` (chunk `c10`, verse `923`, item `G0`)
- PDF Page Image: `content-review/_ref/pages/p138.png`
### Verse 923 (sec 58: سُورَةُ الفُرْقَانِ, PDF p.138)
- `a`: ⦃G0 «تَشَقَّقُ» → الفرقان 25:25⦄ خِفُّ الشِّينِ مَعْ قَافَ غَالِبٌ
- `b`: وَ⦃G2 «يَأۡمُرُ» → الفرقان 25:60⦄ شَافٍ، وَاجْمَعُوا ⦃G4 «سُرُجࣰا» → الفرقان 25:61⦄ وِلَا
- `G0` [half `a`, 0:9]: «تَشَقَّقُ» (word «تَشَقَّقُ») | x: «ويوم تشقق السماء»
  - Simple-clean precheck: q_len=1, q[0]=25:25 | sec_kind=surah`سورة الفرقان` | simple_exact=1 (first=(25, 25)), norm_hits=1 (first=(25, 25)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[25]
  - Mushaf `25:25` (الفرقان): وَيَوْمَ تَشَقَّقُ ٱلسَّمَآءُ بِٱلْغَمَٰمِ وَنُزِّلَ ٱلْمَلَٰٓئِكَةُ تَنزِيلًا
- **Wafi Compact** (`b923`, v.923, p.331): قرأ أبو عمرو والكوفيون: وَيَوْمَ تَشَقَّقُ السَّماءُ بِالْغَمامِ هنا، يَوْمَ تَشَقَّقُ الْأَرْضُ عَنْهُمْ سِراعًا في ق وَالْقُرْآنِ بتخفيف الشين، فتكون قراءة غيرهم بتشديدها. وقرأ حمزة والكسائي: لما يأمرنا بياء الغيب كما لفظ به، فتكون قراءة غيرهما بتاء الخطاب. وقرآ أيضا: وجعل فيها سراجا. بضم السين والراء من غير ألف على الجمع، فتكون قراءة غيرهما بكسر السين وفتح الراء وألف بعدها على الإفراد.

### Run 1 Finding(s)
{"id": "C-923-a-G0", "track": "C", "chunk": "c10", "run": "run1", "verse": 923, "half": "a", "item": "G0", "category": "missing-places", "severity": "high", "confidence": 0.95, "current": "q=[\"25:25\"] (no note)", "proposed": "q=[\"25:25\", \"50:44\"], note=\"هنا وفي ق\"", "evidence": "Verse 923a: «تَشَقَّقُ خِفُّ الشِّينِ مَعْ قَافَ»; Wafi b923 (p.331): «وَيَوْمَ تَشَقَّقُ السَّماءُ بِالْغَمامِ هنا، يَوْمَ تَشَقَّقُ الْأَرْضُ عَنْهُمْ سِراعًا في ق وَالْقُرْآنِ»; Mushaf 25:25 and 50:44 «يَوْمَ تَشَقَّقُ ٱلْأَرْضُ».", "reasoning": "Verse 923a covers both al-Furqan 25:25 and Qaf 50:44, but q omits 50:44."}
### Run 2 Finding(s)
*(none — run2 marked OK)*

## Case: key=`927:G3` (chunk `c10`, verse `927`, item `G3`)
- PDF Page Image: `content-review/_ref/pages/p139.png`
### Verse 927 (sec 59: سُورَةُ الشُّعَرَاءِ, PDF p.139)
- `a`: وَفِي ⦃G0 «حَٰذِرُونَ» → الشعراء 26:56⦄ المَدُّ مَا ثُلَّ، ⦃G3 «فَٰرِهِي» → الشعراء 26:149⦄
- `b`: ⦃G4 «نَ» → الشعراء 26:149⦄ ذَاعَ، وَ⦃G6 «خَلۡقُ» → الشعراء 26:137⦄ اضْمُمْ وَحَرِّكْ بِهِ العُلَى
- `G3` [half `a`, 36:44]: «فَٰرِهِي» (word «فَٰرِهِي») | x: «بيوتا فارهين»
  - Simple-clean precheck: q_len=1, q[0]=26:149 | sec_kind=surah`سورة الشعراء` | simple_exact=1 (first=(26, 149)), norm_hits=1 (first=(26, 149)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[26]
  - Mushaf `26:149` (الشعراء): وَتَنْحِتُونَ مِنَ ٱلْجِبَالِ بُيُوتًا فَٰرِهِينَ
- **Wafi Compact** (`b927`, v.927-928, p.332): قرأ ابن ذكوان والكوفيون: وَإِنَّا لَجَمِيعٌ حاذِرُونَ بالمد أي بإثبات ألف بعد الحاء، فتكون قراءة غيرهم بالقصر أي حذف الألف. وقرأ ابن عامر والكوفيون: وَتَنْحِتُونَ مِنَ الْجِبالِ بُيُوتًا فارِهِينَ بالمد أيضا أي بإثبات ألف بعد الفاء وأخذ هذا من العطف، وقرأ غيرهم بالقصر أي حذف الألف بعد الفاء. وقرأ نافع وابن عامر وحمزة وعاصم: إِنْ هذا إِلَّا خُلُقُ الْأَوَّلِينَ بضم الخاء وتحريك اللام بالضم، فتكون قراءة ابن كثير وأبي عمرو وابن عامر بفتح الخاء وسكون اللام، فالضمير في به يعود على الضم المفهوم من قوله (اضمم).

### Run 1 Finding(s)
{"id": "C-927-a-G3", "track": "C", "chunk": "c10", "run": "run1", "verse": 927, "half": "a", "item": "G3", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "G3 («فَٰرِهِي») and G4 («نَ») have no w field", "proposed": "Set w=\"فَٰرِهِينَ\" on both G3 (half a) and G4 (half b)", "evidence": "Verse 927 splits the word «فَٰرِهِينَ» across half a (G3 «فَٰرِهِي») and half b (G4 «نَ»).", "reasoning": "Joined word w is missing on a green Qur'anic word split across the two halves."}
### Run 2 Finding(s)
{"id": "C-927-a-G3", "track": "C", "chunk": "c10", "run": "run2", "verse": 927, "half": "a", "item": "G3", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "G3 («فَٰرِهِي») and G4 («نَ») lack joined word w", "proposed": "Set w: \"فَٰرِهِينَ\" on both G3 and G4", "evidence": "PDF p139.png v.927a-b splits «فَارِهِيـ / ـنَ» across the two halves (compare v.896, v.901, v.906, v.922, v.929 where split words carry w).", "reasoning": "The split Qur'anic word across halves lacks the joined word attribute w."}

## Case: key=`939:G1` (chunk `c10`, verse `939`, item `G1`)
- PDF Page Image: `content-review/_ref/pages/p140.png`
### Verse 939 (sec 60: سُورَةُ النَّمْلِ, PDF p.140)
- `a`: ⦃G0 «نَقُولَنَّ» → النمل 27:49⦄ فَاضْمُمْ رَابِعاً وَ⦃G1 «نُبَيِّتَنۡـ» → النمل 27:49⦄
- `b`: ـ⦃G2 «نَهُۥ» → النمل 27:49⦄ وَمَعاً فِي النُّونِ خَاطِبْ شَمَرْدَلَا
- `G1` [half `a`, 32:44]: «نُبَيِّتَنۡـ» (word «وَنُبَيِّتَنۡـ») | x: «بالله لنبيتنه وأهله»
  - Simple-clean precheck: q_len=1, q[0]=27:49 | sec_kind=surah`سورة النمل` | simple_exact=1 (first=(27, 49)), norm_hits=1 (first=(27, 49)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[27]
  - Mushaf `27:49` (النمل): قَالُوا۟ تَقَاسَمُوا۟ بِٱللَّهِ لَنُبَيِّتَنَّهُۥ وَأَهْلَهُۥ ثُمَّ لَنَقُولَنَّ لِوَلِيِّهِۦ مَا شَهِدْنَا مَهْلِكَ أَهْلِهِۦ وَإِنَّا لَصَٰدِقُونَ
- **Wafi Compact** (`b939`, v.939, p.335): قرأ حمزة والكسائي: قالوا تقاسموا بالله لنبيّتنّه وأهله ثمّ لتقولنّ بضم الحرف الرابع في لَنَقُولَنَّ وهو اللام وفي لَنُبَيِّتَنَّهُ وهو التاء، وبتاء الخطاب في مكان النون في الفعلين، وقرأ غيرهما بالنون في الفعلين مع فتح الحرف الرابع فيهما وهو التاء في لَنُبَيِّتَنَّهُ واللام في لَنَقُولَنَّ واعتبرت التاء رابعة في الفعل الأول بغض النظر عن اللام، وباعتبار كون الياء فيه حرفا واحدا مشددا، واعتبرت اللام رابعة في الفعل الثاني بقطع النظر عن اللام في أوله.

### Run 1 Finding(s)
{"id": "C-939-a-G1", "track": "C", "chunk": "c10", "run": "run1", "verse": 939, "half": "a", "item": "G1", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "G1 («نُبَيِّتَنۡـ») and G2 («نَهُۥ») have no w field", "proposed": "Set w=\"نُبَيِّتَنَّهُۥ\" on both G1 (half a) and G2 (half b)", "evidence": "Verse 939 splits the word «نُبَيِّتَنَّهُۥ» across half a (G1 «نُبَيِّتَنۡـ») and half b (G2 «نَهُۥ»).", "reasoning": "Joined word w is missing on a green Qur'anic word split across the two halves."}
### Run 2 Finding(s)
{"id": "C-939-a-G1", "track": "C", "chunk": "c10", "run": "run2", "verse": 939, "half": "a", "item": "G1", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "G1 («نُبَيِّتَنۡـ») and G2 («نَهُۥ») lack joined word w", "proposed": "Set w: \"نُبَيِّتَنَّهُۥ\" on both G1 and G2", "evidence": "PDF p140.png v.939a-b splits «نُبَيِّتَنۡـ / ـنَهُۥ» across the two halves (compare v.896, v.901, v.906, v.922, v.929 where split words carry w).", "reasoning": "The split Qur'anic word across halves lacks the joined word attribute w."}

## Case: key=`1002:G0` (chunk `c11`, verse `1002`, item `G0`)
- PDF Page Image: `content-review/_ref/pages/p150.png`
### Verse 1002 (sec 67: سُورَةُ صَادْ, PDF p.150)
- `a`: وَفِي ⦃G0 «يُوعَدُونَ» → ص 38:53⦄ دُمْ حُلىً وَبِقَافَ دُمْ
- `b`: وَثَقَّلَ ⦃G4 «غَسَّاقࣰا» → ص 38:57⦄ مَعاً شَائِدٌ عُلَى
- `G0` [half `a`, 6:16]: «يُوعَدُونَ» (word «يُوعَدُونَ») | x: «ما توعدون ليوم»
  - Simple-clean precheck: q_len=1, q[0]=38:53 | sec_kind=surah`سورة صاد` | simple_exact=1 (first=(38, 53)), norm_hits=1 (first=(38, 53)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[38]
  - Mushaf `38:53` (ص): هَٰذَا مَا تُوعَدُونَ لِيَوْمِ ٱلْحِسَابِ
- **Wafi Compact** (`b1002`, v.1002, p.352): قرأ ابن كثير وأبو عمرو: هذا ما يوعدون ليوم الحساب هنا بياء الغيب وقرأ غيرهما بتاء الخطاب. وقرأ ابن كثير وحده: هذا ما يوعدون لكلّ أوّاب حفيظ في (ق) بياء الغيب، وقرأ غيره بتاء الخطاب. وقرأ حمزة والكسائي وحفص: فَلْيَذُوقُوهُ حَمِيمٌ وَغَسَّاقٌ هنا، إِلَّا حَمِيمًا وَغَسَّاقًا في سورة النبأ بتشديد السين في الموضعين، فتكون قراءة غيرهم بتخفيفها فيهما.

### Run 1 Finding(s)
*(none — run1 marked OK)*
### Run 2 Finding(s)
{"id": "C-1002-a-G0", "track": "C", "chunk": "c11", "run": "run2", "verse": 1002, "half": "a", "item": "G0", "category": "missing-places", "severity": "medium", "confidence": 0.7, "current": "q: [\"38:53\"]", "proposed": "q: [\"38:53\", \"50:32\"] (with note \"هنا وفي ق\")", "evidence": "c11_part7.md v.1002a: وَفِي يُوعَدُونَ دُمْ حُلىً وَبِقَافَ دُمْ; Wafi b1002 p.352: هذا ما يوعدون ليوم الحساب هنا... هذا ما يوعدون لكلّ أوّاب حفيظ في (ق); Mushaf 50:32: هَٰذَا مَا تُوعَدُونَ لِكُلِّ أَوَّابٍ حَفِيظٍ", "reasoning": "The verse applies يُوعَدُونَ to both ص 38:53 and ق 50:32 («وَبِقَافَ دُمْ»), yet `q` omits 50:32."}

## Case: key=`1009:G3` (chunk `c11`, verse `1009`, item `G3`)
- PDF Page Image: `content-review/_ref/pages/p151.png`
### Verse 1009 (sec 68: سُورَةُ الزُّمَرِ, PDF p.151)
- `a`: لِكُوفٍ، وَخُذْ يَا ⦃G1 «تَأۡمُرُونِى» → الزمر 39:64⦄، ⦃G2 «أَرَادَنِى» → الزمر 39:38⦄
- `b`: وَ⦃G3 «إِنِّى» → الزمر 39:39⦄ مَعاً مَعْ ⦃G4 «يَٰ عِبَادِي» → الزمر 39:53⦄ مُحَصِّلاَ
- `G3` [half `b`, 2:8]: «إِنِّى» (word «وَإِنِّى») | x: «مكانتكم إني عامل»
  - Simple-clean precheck: q_len=1, q[0]=39:39 | sec_kind=surah`سورة الزمر` | simple_exact=3 (first=(6, 135)), norm_hits=3 (first=(6, 135)), q0==first_exact:False, q0==first_norm:False, sample_surahs=[6, 11, 39]
  - Mushaf `39:39` (الزمر): قُلْ يَٰقَوْمِ ٱعْمَلُوا۟ عَلَىٰ مَكَانَتِكُمْ إِنِّى عَٰمِلٌ فَسَوْفَ تَعْلَمُونَ
- **Wafi Compact** (`b1008`, v.1008-1009, p.354): وقرأ الكوفيون: فُتِحَتْ أَبْوابُها، وَفُتِحَتْ أَبْوابُها في هذه السورة، وَفُتِحَتِ السَّماءُ في سورة النبأ بتخفيف التاء في المواضع الثلاثة، فتكون قراءة غيرهم بتشديدها. وياءات الإضافة: تَأْمُرُونِّي أَعْبُدُ، إِنْ أَرادَنِيَ، إِنِّي أُمِرْتُ، إِنِّي أَخافُ، يا عِبادِيَ الَّذِينَ أَسْرَفُوا.

### Run 1 Finding(s)
{"id": "C-1009-b-G3-1", "track": "C", "chunk": "c11", "run": "run1", "verse": 1009, "half": "b", "item": "G3", "category": "wrong-ayah", "severity": "high", "confidence": 0.99, "current": "G3 «إِنِّى» points to الزمر 39:39 (x: «مكانتكم إني عامل»).", "proposed": "Replace 39:39 with [\"39:11\", \"39:13\"] (قُلْ إِنِّىٓ أُمِرْتُ and قُلْ إِنِّىٓ أَخَافُ).", "evidence": "p151.png v.1009b (وَإِنِّى مَعاً); Mushaf 39:11 (قُلْ إِنِّىٓ أُمِرْتُ أَنْ أَعْبُدَ ٱللَّهَ) and 39:13 (قُلْ إِنِّىٓ أَخَافُ إِنْ عَصَيْتُ رَبِّى); Wafi b1008 (v.1009, p.354): «وياءات الإضافة: تَأْمُرُونِّي أَعْبُدُ، إِنْ أَرادَنِيَ، إِنِّي أُمِرْتُ، إِنِّي أَخافُ، يا عِبادِيَ الَّذِينَ أَسْرَفُوا».", "reasoning": "39:39 (إِنِّى عَٰمِلٌ) is followed by ع, not hamza, and is not one of the two ياءات الإضافة meant by وَإِنِّى مَعاً (39:11 and 39:13)."}
{"id": "C-1009-b-G3-2", "track": "C", "chunk": "c11", "run": "run1", "verse": 1009, "half": "b", "item": "G3", "category": "missing-places", "severity": "high", "confidence": 0.99, "current": "G3 «إِنِّى» lists only 1 ayah and has no `note` for «معاً».", "proposed": "Include both ayahs [\"39:11\", \"39:13\"] and add \"note\": \"ياء إضافة، معا\".", "evidence": "p151.png v.1009b (وَإِنِّى مَعاً); Wafi b1008 (v.1009, p.354): «إِنِّي أُمِرْتُ، إِنِّي أَخافُ».", "reasoning": "The poem specifies «معاً» for the two occurrences of إِنِّى before hamza in Surah al-Zumar (39:11 and 39:13)."}
### Run 2 Finding(s)
{"id": "C-1009-b-G3", "track": "C", "chunk": "c11", "run": "run2", "verse": 1009, "half": "b", "item": "G3", "category": "wrong-ayah", "severity": "high", "confidence": 1.0, "current": "q: [\"39:39\"], x: \"مكانتكم إني عامل\"", "proposed": "q: [\"39:11\", \"39:13\"], x: \"إني أمرت · إني أخاف\"", "evidence": "Wafi b1008 p.354: وياءات الإضافة: تَأْمُرُونِّي أَعْبُدُ، إِنْ أَرادَنِيَ، إِنِّي أُمِرْتُ، إِنِّي أَخافُ، يا عِبادِيَ الَّذِينَ أَسْرَفُوا; Mushaf 39:11: قُلْ إِنِّىٓ أُمِرْتُ...; Mushaf 39:13: قُلْ إِنِّىٓ أَخَافُ...; Mushaf 39:39: إِنِّى عَٰمِلٌ (not followed by hamza, no ya-idafah disagreement)", "reasoning": "39:39 (إِنِّى عَٰمِلٌ) is followed by ع and has no ya-idafah dispute; the two ya'at al-idafah of الزمر intended by «وَإِنِّى مَعاً» are 39:11 and 39:13."}
{"id": "C-1009-b-G3-places", "track": "C", "chunk": "c11", "run": "run2", "verse": 1009, "half": "b", "item": "G3", "category": "missing-places", "severity": "high", "confidence": 1.0, "current": "q_len=1, no `note`", "proposed": "q: [\"39:11\", \"39:13\"], note: \"ياء إضافة، معا\"", "evidence": "c11_part7.md v.1009b: وَإِنِّى مَعاً مَعْ يَٰ عِبَادِي مُحَصِّلاَ; Wafi b1008 p.354 lists both إِنِّي أُمِرْتُ (39:11) and إِنِّي أَخافُ (39:13)", "reasoning": "The verse explicitly states «مَعاً» for the two occurrences of إِنِّى in الزمر (39:11 and 39:13), yet `q` only has 1 entry and lacks the `معا` note."}

## Case: key=`1013:G0` (chunk `c11`, verse `1013`, item `G0`)
- PDF Page Image: `content-review/_ref/pages/p152.png`
### Verse 1013 (sec 69: سُورَةُ المُؤْمِنِ, PDF p.152)
- `a`: عَلَى الوَصْلِ وَاضْمُمْ كَسْرَهُ، ⦃G0 «يَتَذَكَّرُو» → غافر 40:58⦄
- `b`: ⦃G1 «نَ» → غافر 40:58⦄ كَهْفٌ سَمَا، وَاحْفَظْ مُضَافَاتِهَا العُلَى
- `G0` [half `a`, 35:47]: «يَتَذَكَّرُو» (word «يَتَذَكَّرُو») | x: «قليلا ما تتذكرون»
  - Simple-clean precheck: q_len=1, q[0]=40:58 | sec_kind=surah`سورة المؤمن` | simple_exact=1 (first=(40, 58)), norm_hits=1 (first=(40, 58)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[40]
  - Mushaf `40:58` (غافر): وَمَا يَسْتَوِى ٱلْأَعْمَىٰ وَٱلْبَصِيرُ وَٱلَّذِينَ ءَامَنُوا۟ وَعَمِلُوا۟ ٱلصَّٰلِحَٰتِ وَلَا ٱلْمُسِىٓءُ قَلِيلًا مَّا تَتَذَكَّرُونَ
- **Wafi Compact** (`b1012`, v.1012-1014, p.355): وقرأ ابن كثير وأبو عمرو وابن عامر وشعبة: وَيَوْمَ تَقُومُ السَّاعَةُ أَدْخِلُوا بهمزة وصل تسقط وصلا وتثبت ابتداء مضمومة لضم ثالث الفعل وبضم كسر الخاء فتكون قراءة الباقين بقطع الهمزة مفتوحة وصلا وابتداء مع كسر الخاء. وقرأ ابن عامر ونافع وابن كثير وأبو عمرو: قليلا ما يتذكّرون بياء الغيب كما لفظ به فتكون قراءة الكوفيين بتاء الخطاب. وياءات الإضافة في السورة: ذَرُونِي أَقْتُلْ، ادْعُونِي أَسْتَجِبْ،

### Run 1 Finding(s)
{"id": "C-1013-a-G0", "track": "C", "chunk": "c11", "run": "run1", "verse": 1013, "half": "a", "item": "G0", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "G0 «يَتَذَكَّرُو» (1013a) and G1 «نَ» (1013b) have no joined word `w` field.", "proposed": "Add \"w\": \"يَتَذَكَّرُونَ\" on both G0 (1013a) and G1 (1013b).", "evidence": "p152.png v.1013a–b prints يَتَذَكَّرُو / نَ split across the two halves in green ink; Mushaf 40:58 (قَلِيلًا مَّا تَتَذَكَّرُونَ).", "reasoning": "A single Qur'anic word split across halves must have `w` linking both spans to the full joined word."}
### Run 2 Finding(s)
{"id": "C-1013-a-G0", "track": "C", "chunk": "c11", "run": "run2", "verse": 1013, "half": "a", "item": "G0", "category": "wrong-join", "severity": "medium", "confidence": 0.9, "current": "G0 («يَتَذَكَّرُو») and G1 («نَ») have no joined word `w`", "proposed": "Set `w`: \"يَتَذَكَّرُونَ\" on both G0 and G1", "evidence": "c11_part8.md v.1013 G0 [a 35:47] «يَتَذَكَّرُو» + G1 [b 0:2] «نَ»; p152.png shows يَتَذَكَّرُو / نَ split across halves", "reasoning": "The single Qur'anic word يَتَذَكَّرُونَ (40:58) is split mid-word across halves a and b into G0 and G1 without the joined word field `w`."}

## Case: key=`1018:G2` (chunk `c11`, verse `1018`, item `G2`)
- PDF Page Image: `content-review/_ref/pages/p154.png`
### Verse 1018 (sec 71: سُورَةُ الشُّورَى وَالزُّخْرُفِ وَالدُّخَانِ, PDF p.154)
- `a`: وَ⦃G0 «يُوحَيٰ» → الشورى 42:3⦄ بِفَتْحِ الحَاءِ دَانَ، وَ⦃G2 «يَفۡعَلُو» → الشورى 42:25⦄
- `b`: ⦃G3 «نَ» → الشورى 42:25⦄ غَيْرُ صِحَابٍ، ⦃G5 «يَعۡلَمُ» → الشورى 42:35⦄ ارْفَعْ كَمَا اعْتَلَى
- `G2` [half `a`, 36:45]: «يَفۡعَلُو» (word «وَيَفۡعَلُو») | x: «ما تفعلون»
  - Simple-clean precheck: q_len=1, q[0]=42:25 | sec_kind=surah`سورة الشورى والزخرف والدخان` | simple_exact=4 (first=(16, 91)), norm_hits=4 (first=(16, 91)), q0==first_exact:False, q0==first_norm:False, sample_surahs=[16, 27, 42, 82]
  - Mushaf `42:25` (الشورى): وَهُوَ ٱلَّذِى يَقْبَلُ ٱلتَّوْبَةَ عَنْ عِبَادِهِۦ وَيَعْفُوا۟ عَنِ ٱلسَّيِّـَٔاتِ وَيَعْلَمُ مَا تَفْعَلُونَ
- **Wafi Compact** (`b1018`, v.1018, p.356): قرأ ابن كثير: كَذلِكَ يُوحِي إِلَيْكَ بفتح الحاء وألف بعدها في اللفظ. وقرأ غيره بكسر الحاء وياء ساكنة بعدها. وقرأ (غير صحاب) من السبعة وهم: نافع وابن كثير وأبو عمرو وابن عامر وشعبة: ويعلم ما يفعلون بياء الغيب فتكون قراءة صحاب: حفص وحمزة والكسائي بتاء الخطاب. وقرأ ابن عامر ونافع: وَيَعْلَمَ الَّذِينَ يُجادِلُونَ برفع الميم، وقرأ غيرهما بنصبها.

### Run 1 Finding(s)
{"id": "C-1018-a-G2", "track": "C", "chunk": "c11", "run": "run1", "verse": 1018, "half": "a", "item": "G2", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "G2 «يَفۡعَلُو» (1018a) and G3 «نَ» (1018b) have no joined word `w` field.", "proposed": "Add \"w\": \"يَفۡعَلُونَ\" on both G2 (1018a) and G3 (1018b).", "evidence": "p154.png v.1018a–b prints وَيَفْعَلُو / نَ split across the two halves in green ink; Mushaf 42:25 (وَيَعْلَمُ مَا تَفْعَلُونَ).", "reasoning": "A single Qur'anic word split across halves must have `w` linking both spans to the full joined word."}
### Run 2 Finding(s)
{"id": "C-1018-a-G2", "track": "C", "chunk": "c11", "run": "run2", "verse": 1018, "half": "a", "item": "G2", "category": "wrong-join", "severity": "medium", "confidence": 0.9, "current": "G2 («يَفۡعَلُو») and G3 («نَ») have no joined word `w`", "proposed": "Set `w`: \"يَفۡعَلُونَ\" on both G2 and G3", "evidence": "c11_part9.md v.1018 G2 [a 36:45] «يَفۡعَلُو» + G3 [b 0:2] «نَ»; p154.png shows يَفْعَلُو / نَ split across halves", "reasoning": "The single Qur'anic word يَفْعَلُونَ (42:25) is split mid-word across halves a and b into G2 and G3 without the joined word field `w`."}

## Case: key=`1019:G3` (chunk `c11`, verse `1019`, item `G3`)
- PDF Page Image: `content-review/_ref/pages/p154.png`
### Verse 1019 (sec 71: سُورَةُ الشُّورَى وَالزُّخْرُفِ وَالدُّخَانِ, PDF p.154)
- `a`: ⦃G0 «بِمَا كَسَبَتۡ» → الشورى 42:30⦄ لَا فَاءَ عَمَّ، ⦃G2 «كَبِيرَ» → الشورى 42:22⦄ فِي
- `b`: ⦃G3 «كَبَٰٓئِرَ» → الشورى 42:37⦄ فِيهَا ثُمَّ فِي النَّجْمِ شَمْلَلَا
- `G3` [half `b`, 0:10]: «كَبَٰٓئِرَ» (word «كَبَٰٓئِرَ») | x: «يجتنبون كبائر الإثم»
  - Simple-clean precheck: q_len=1, q[0]=42:37 | sec_kind=surah`سورة الشورى والزخرف والدخان` | simple_exact=2 (first=(42, 37)), norm_hits=2 (first=(42, 37)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[42, 53]
  - Mushaf `42:37` (الشورى): وَٱلَّذِينَ يَجْتَنِبُونَ كَبَٰٓئِرَ ٱلْإِثْمِ وَٱلْفَوَٰحِشَ وَإِذَا مَا غَضِبُوا۟ هُمْ يَغْفِرُونَ
- **Wafi Compact** (`b1019`, v.1019, p.356): قرأ نافع وابن عامر: بما كَسَبَتْ أَيْدِيكُمْ من غير فاء قبل الباء، وقرأ غيرهم فَبِما كَسَبَتْ بفاء قبل الباء. وقرأ حمزة والكسائي: كبير الإثم هنا وفي النجم بكسر الباء وبعدها ياء ساكنة من غير ألف ولا همز كما نطق به، وقرأ الباقون كَبائِرَ بفتح الباء وألف بعدها وهمزة مكسورة بعد الألف على ما لفظ به.

### Run 1 Finding(s)
{"id": "C-1019-b-G3", "track": "C", "chunk": "c11", "run": "run1", "verse": 1019, "half": "b", "item": "G3", "category": "missing-places", "severity": "high", "confidence": 0.99, "current": "G3 «كَبَٰٓئِرَ» lists only 1 place [\"42:37\"].", "proposed": "Set `q` to [\"42:37\", \"53:32\"] and add \"note\": \"هنا وفي النجم\".", "evidence": "p154.png v.1019b (كَبَٰٓئِرَ فِيهَا ثُمَّ فِي ٱلنَّجْمِ شَمْلَلَا); Mushaf 53:32 (ٱلَّذِينَ يَجْتَنِبُونَ كَبَٰٓئِرَ ٱلْإِثْمِ); Wafi b1019 (p.356): «وقرأ حمزة والكسائي: كبير الإثم هنا وفي النجم».", "reasoning": "The poem explicitly cites both الشورى 42:37 («فيها») and النجم 53:32 («ثم في النجم»), so 53:32 is missing."}
### Run 2 Finding(s)
{"id": "C-1019-b-G3", "track": "C", "chunk": "c11", "run": "run2", "verse": 1019, "half": "b", "item": "G3", "category": "missing-places", "severity": "medium", "confidence": 0.7, "current": "q: [\"42:37\"] on G3 (and [\"42:22\"] on G2)", "proposed": "Include \"53:32\" on both G2 and G3 with note \"هنا وفي النجم\"", "evidence": "c11_part9.md v.1019a-b: كَبِيرَ فِي / كَبَٰٓئِرَ فِيهَا ثُمَّ فِي النَّجْمِ شَمْلَلَا; Wafi b1019 p.356: كبير الإثم هنا وفي النجم; Mushaf 53:32: ٱلَّذِينَ يَجْتَنِبُونَ كَبَٰٓئِرَ ٱلْإِثْمِ", "reasoning": "The verse applies this reading to both الشورى 42:37 and النجم 53:32 («ثُمَّ فِي النَّجْمِ»), yet 53:32 is omitted from `q`."}

## Case: key=`1029:G1` (chunk `c11`, verse `1029`, item `G1`)
- PDF Page Image: `content-review/_ref/pages/p155.png`
### Verse 1029 (sec 71: سُورَةُ الشُّورَى وَالزُّخْرُفِ وَالدُّخَانِ, PDF p.155)
- `a`: بِ:⦃G0 «تَحۡتِي» → الزخرف 43:51⦄، ⦃G1 «عِبَادِي» → الدخان 44:23⦄ اليَا. وَ⦃G2 «يَغۡلِي» → الدخان 44:45⦄ دَنَا عُلىً
- `b`: وَ⦃G5 «رَبُّ» → الدخان 44:7⦄ ⦃G6 «ٱلسَّمَٰوَٰتِ» → الدخان 44:7⦄ اخْفِضُوا الرَّفْعَ ثُمَّلَا
- `G1` [half `a`, 12:20]: «عِبَادِي» (word «عِبَادِي») | x: «فأسر بعبادي ليلا»
  - Simple-clean precheck: q_len=1, q[0]=44:23 | sec_kind=surah`سورة الشورى والزخرف والدخان` | simple_exact=1 (first=(44, 23)), norm_hits=1 (first=(44, 23)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[44]
  - Mushaf `44:23` (الدخان): فَأَسْرِ بِعِبَادِى لَيْلًا إِنَّكُم مُّتَّبَعُونَ
- **Wafi Compact** (`b1029`, v.1029, p.359): في سورة الزخرف من ياءات الإضافة: تَجْرِي مِنْ تَحْتِي أَفَلا تُبْصِرُونَ، يا عِبادِ لا خَوْفٌ عَلَيْكُمُ الْيَوْمَ. وقرأ ابن كثير وحفص: كَالْمُهْلِ يَغْلِي بياء التذكير، فتكون قراءة الباقين بتاء التأنيث. وقرأ الكوفيون بخفض رفع الباء في: رَبِّ السَّماواتِ وَالْأَرْضِ* وقرأ الباقون برفع الباء.

### Run 1 Finding(s)
{"id": "C-1029-a-G1", "track": "C", "chunk": "c11", "run": "run1", "verse": 1029, "half": "a", "item": "G1", "category": "wrong-surah", "severity": "high", "confidence": 0.99, "current": "G1 «عِبَادِي» points to الدخان 44:23 (x: «فأسر بعبادي ليلا»).", "proposed": "Change G1 `q` to [\"43:68\"] (الزخرف 43:68: يَٰعِبَادِ لَا خَوْفٌ عَلَيْكُمُ ٱلْيَوْمَ).", "evidence": "p155.png v.1029a (بِ: تَحْتِى، عِبَادِى ٱليَا); Mushaf 43:68 (يَٰعِبَادِ لَا خَوْفٌ عَلَيْكُمُ ٱلْيَوْمَ); Wafi b1029 (p.359): «في سورة الزخرف من ياءات الإضافة: تَجْرِي مِنْ تَحْتِي أَفَلا تُبْصِرُونَ، يا عِبادِ لا خَوْفٌ عَلَيْكُمُ الْيَوْمَ».", "reasoning": "عِبَادِي in 1029a is the second ياء إضافة of سورة الزخرف (43:68), whereas the ياءات الإضافة of سورة الدخان are given separately in v.1030."}
### Run 2 Finding(s)
{"id": "C-1029-a-G1", "track": "C", "chunk": "c11", "run": "run2", "verse": 1029, "half": "a", "item": "G1", "category": "wrong-surah", "severity": "high", "confidence": 1.0, "current": "q: [\"44:23\"], x: \"فأسر بعبادي ليلا\"", "proposed": "q: [\"43:68\"], x: \"يا عباد لا خوف\"", "evidence": "Wafi b1029 p.359: في سورة الزخرف من ياءات الإضافة: تَجْرِي مِنْ تَحْتِي أَفَلا تُبْصِرُونَ، يا عِبادِ لا خَوْفٌ عَلَيْكُمُ الْيَوْمَ; Mushaf 43:68 (الزخرف): يَٰعِبَادِ لَا خَوْفٌ عَلَيْكُمُ ٱلْيَوْمَ; Wafi b1030 p.359 confirms الدخان's ya'at al-idafah are only إِنِّي (44:19) and لِي (44:21)", "reasoning": "In v.1029a, «بِ:تَحْتِي، عِبَادِي اليَا» lists the two ya'at al-idafah of سورة الزخرف before سورة الدخان starts at «وَيَغْلِي». G1 was wrongly linked to الدخان 44:23 instead of الزخرف 43:68."}

## Case: key=`1040:G2` (chunk `c11`, verse `1040`, item `G2`)
- PDF Page Image: `content-review/_ref/pages/p157.png`
### Verse 1040 (sec 73: وَمِنْ سُورَةِ مُحَمَّدٍ ﷺ إِلَى الرَّحْمَٰنِ, PDF p.157)
- `a`: وَ⦃G0 «أَسۡرَارَهُمۡ» → محمد 47:26⦄ فَاكْسِرْ صِحَاباً، وَ⦃G2 «يَبۡلُوَنۡـ» → محمد 47:31⦄
- `b`: ـ⦃G3 «نَكُمۡ» → محمد 47:31⦄، ⦃G4 «يَعۡلَمَ» → محمد 47:31⦄ اليَا صِ⦃G6 «فْ» → محمد 47:31⦄ ⦃G7 «وَيَبۡلُوَاْ» → محمد 47:31⦄ وَاقْبَلَا.
- `G2` [half `a`, 38:49]: «يَبۡلُوَنۡـ» (word «وَيَبۡلُوَنۡـ») | x: «ولنبلونكم حتى نعلم»
  - Simple-clean precheck: q_len=1, q[0]=47:31 | sec_kind=surah`ومن سورة محمد ﷺ إلى الرحمن` | simple_exact=1 (first=(47, 31)), norm_hits=1 (first=(47, 31)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[47]
  - Mushaf `47:31` (محمد): وَلَنَبْلُوَنَّكُمْ حَتَّىٰ نَعْلَمَ ٱلْمُجَٰهِدِينَ مِنكُمْ وَٱلصَّٰبِرِينَ وَنَبْلُوَا۟ أَخْبَارَكُمْ
- **Wafi Compact** (`b1040`, v.1040, p.363): قرأ حفص وحمزة والكسائي: وَاللَّهُ يَعْلَمُ إِسْرارَهُمْ بكسر الهمزة فتكون قراءة غيرهم بفتحها. وقرأ شعبة: وليبلونّكم حتّى يعلم المجاهدين منكم والصابرين وتبلوا أخباركم بالياء في الأفعال الثلاثة وقرأ غيره بالنون فيها.

### Run 1 Finding(s)
{"id": "C-1040-a-G2", "track": "C", "chunk": "c11", "run": "run1", "verse": 1040, "half": "a", "item": "G2", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "G2 «يَبۡلُوَنۡـ» (1040a) and G3 «نَكُمۡ» (1040b) have no joined word `w` field.", "proposed": "Add \"w\": \"يَبۡلُوَنَّكُمۡ\" on both G2 (1040a) and G3 (1040b).", "evidence": "p157.png v.1040a–b prints وَيَبْلُوَنۡـ / ـنَكُمْ split across the two halves in green ink; Mushaf 47:31 (وَلَنَبْلُوَنَّكُمْ).", "reasoning": "A single Qur'anic word split across halves must have `w` linking both spans to the full joined word."}
### Run 2 Finding(s)
{"id": "C-1040-a-G2", "track": "C", "chunk": "c11", "run": "run2", "verse": 1040, "half": "a", "item": "G2", "category": "wrong-join", "severity": "medium", "confidence": 0.9, "current": "G2 («يَبۡلُوَنۡـ») and G3 («نَكُمۡ») have no joined word `w`", "proposed": "Set `w`: \"يَبۡلُوَنَّكُمۡ\" on both G2 and G3", "evidence": "c11_part11.md v.1040 G2 [a 38:49] «يَبۡلُوَنۡـ» + G3 [b 1:7] «نَكُمۡ»; p157.png shows يَبْلُوَنْـ / ـنَكُمْ split across halves", "reasoning": "The single Qur'anic word يَبْلُوَنَّكُمْ (47:31) is split across halves a and b into G2 and G3 without the joined word field `w`."}
