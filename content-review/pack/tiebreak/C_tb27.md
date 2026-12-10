# Tie-Break Pack `C_tb27` — Track C (10 disagreements)

PDF pages needed (batch-read all in Turn 1/2):
- `content-review/_ref/pages/p146.png`
- `content-review/_ref/pages/p147.png`
- `content-review/_ref/pages/p148.png`
- `content-review/_ref/pages/p149.png`
- `content-review/_ref/pages/p160.png`
- `content-review/_ref/pages/p162.png`

## Case: key=`982:G2` (chunk `c11`, verse `982`, item `G2`)
- PDF Page Image: `content-review/_ref/pages/p146.png`
### Verse 982 (sec 64: سُورَةُ سَبَأَ وَفَاطِرٍ, PDF p.146)
- `a`: وَفِي ⦃G0 «ٱلۡغُرۡفَتِ» → سبأ 34:37⦄ التَّوْحِيدُ فَازَ، وَيُهْمَزُ ⦃G2 «ٱلتۡـ» → سبأ 34:52⦄
- `b`: ـ⦃G3 «تَنَاوُشُ» → سبأ 34:52⦄ حُلْواً صُحْبَةً وَتَوَصُّلاَ
- `G2` [half `a`, 49:54]: «ٱلتۡـ» (word «ٱلتۡـ») | x: «وأنى لهم التناوش»
  - Simple-clean precheck: q_len=1, q[0]=34:52 | sec_kind=surah`سورة سبأ وفاطر` | simple_exact=1 (first=(34, 52)), norm_hits=1 (first=(34, 52)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[34]
  - Mushaf `34:52` (سبأ): وَقَالُوٓا۟ ءَامَنَّا بِهِۦ وَأَنَّىٰ لَهُمُ ٱلتَّنَاوُشُ مِن مَّكَانٍۭ بَعِيدٍ
- **Wafi Compact** (`b982`, v.982, p.347): قرأ حمزة: وهم فى الغرفة بسكون الراء وحذف الألف بعد الفاء على التوحيد، فتكون قراءة غيره بضم الراء وإثبات ألف بعد الفاء على الجمع، وقرأ أبو عمرو وحمزة والكسائي وشعبة: وأنّى لهم التّناؤش بالهمز المضموم في مكان الواو المضمومة في قراءة الباقين، ولا يخفى أن مد الألف في قراءة البصري ومن معه يكون من قبيل المتصل فكل يمده حسب أصله.

### Run 1 Finding(s)
{"id": "C-982-a-G2", "track": "C", "chunk": "c11", "run": "run1", "verse": 982, "half": "a", "item": "G2", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "G2 «ٱلتۡـ» (982a) and G3 «تَنَاوُشُ» (982b) have no joined word `w` field.", "proposed": "Add \"w\": \"ٱلتَّنَاوُشُ\" on both G2 (982a) and G3 (982b).", "evidence": "p146.png v.982a–b prints ٱلتَّـ / ـتَنَاوُشُ split across the two halves in green ink; Mushaf 34:52 (وَأَنَّىٰ لَهُمُ ٱلتَّنَاوُشُ).", "reasoning": "A single Qur'anic word split across halves must have `w` linking both spans to the full joined word."}
### Run 2 Finding(s)
{"id": "C-982-a-G2", "track": "C", "chunk": "c11", "run": "run2", "verse": 982, "half": "a", "item": "G2", "category": "wrong-join", "severity": "medium", "confidence": 0.9, "current": "G2 («ٱلتۡـ») and G3 («تَنَاوُشُ») have no joined word `w`", "proposed": "Set `w`: \"ٱلتَّنَاوُشُ\" on both G2 and G3", "evidence": "c11_part5.md v.982 G2 [a 49:54] «ٱلتۡـ» + G3 [b 1:10] «تَنَاوُشُ»; p146.png shows اْلتْـ / ـتَنَاوُشُ split across halves", "reasoning": "The single Qur'anic word ٱلتَّنَاوُشُ (34:52) is split across halves a and b into G2 and G3 without the joined word field `w`."}

## Case: key=`984:G0` (chunk `c11`, verse `984`, item `G0`)
- PDF Page Image: `content-review/_ref/pages/p147.png`
### Verse 984 (sec 64: سُورَةُ سَبَأَ وَفَاطِرٍ, PDF p.147)
- `a`: وَ⦃G0 «يُجۡزَيٰ» → سبأ 34:4⦄ بِيَاءٍ ضُمَّ مَعْ فَتْحِ زَايِهِ
- `b`: وَ⦃G1 «كُلُّ» → فاطر 35:36⦄ بِهِ ارْفَعْ وَهْوَ عَنْ وَلَدِ العَلَا
- `G0` [half `a`, 2:10]: «يُجۡزَيٰ» (word «وَيُجۡزَيٰ») | x: «ليجزي الذين»
  - Simple-clean precheck: q_len=1, q[0]=34:4 | sec_kind=surah`سورة سبأ وفاطر` | simple_exact=4 (first=(10, 4)), norm_hits=4 (first=(10, 4)), q0==first_exact:False, q0==first_norm:False, sample_surahs=[10, 30, 34, 53]
  - Mushaf `34:4` (سبأ): لِّيَجْزِىَ ٱلَّذِينَ ءَامَنُوا۟ وَعَمِلُوا۟ ٱلصَّٰلِحَٰتِ أُو۟لَٰٓئِكَ لَهُم مَّغْفِرَةٌ وَرِزْقٌ كَرِيمٌ
- **Wafi Compact** (`b984`, v.984, p.348): قرأ أبو عمرو: كذلك يجزى كلّ كفور بياء مضمومة مع فتح الزاي وألف بعدها ورفع لام كُلَّ فتكون قراءة غيره بنون مفتوحة مع كسر الزاي وياء ساكنة بعدها ونصب لام كُلَّ.

### Run 1 Finding(s)
{"id": "C-984-a-G0", "track": "C", "chunk": "c11", "run": "run1", "verse": 984, "half": "a", "item": "G0", "category": "wrong-surah", "severity": "high", "confidence": 0.99, "current": "G0 «يُجۡزَيٰ» points to سبأ 34:4 (x: «ليجزي الذين»).", "proposed": "Change G0 `q` to [\"35:36\"] (فاطر 35:36: كَذَٰلِكَ نَجْزِى كُلَّ كَفُورٍ).", "evidence": "p147.png v.984a–b (وَيُجْزَىٰ بِيَاءٍ ضُمَّ مَعْ فَتْحِ زَايِهِ / وَكُلُّ بِهِ ٱرْفَعْ وَهْوَ عَنْ وَلَدِ ٱلعَلَا); Mushaf 35:36 (كَذَٰلِكَ نَجْزِى كُلَّ كَفُورٍ); Wafi b984 (p.348): «قرأ أبو عمرو: كذلك يجزى كلّ كفور بياء مضمومة مع فتح الزاي وألف بعدها ورفع لام كُلَّ».", "reasoning": "G0 «يُجۡزَيٰ» and G1 «كُلُّ» belong to the same clause in فاطر 35:36 (كَذَٰلِكَ نَجْزِى كُلَّ كَفُورٍ), not سبأ 34:4 (لِّيَجْزِىَ ٱلَّذِينَ ءَامَنُوا۟)."}
### Run 2 Finding(s)
{"id": "C-984-a-G0", "track": "C", "chunk": "c11", "run": "run2", "verse": 984, "half": "a", "item": "G0", "category": "wrong-surah", "severity": "high", "confidence": 1.0, "current": "q: [\"34:4\"], x: \"ليجزي الذين\"", "proposed": "q: [\"35:36\"], x: \"كذلك نجزي كل كفور\"", "evidence": "Mushaf 35:36 (فاطر): كَذَٰلِكَ نَجْزِى كُلَّ كَفُورٍ; Wafi b984 p.348: قرأ أبو عمرو: كذلك يجزى كلّ كفور بياء مضمومة مع فتح الزاي وألف بعدها ورفع لام كُلَّ", "reasoning": "G0 («يُجۡزَيٰ» in 984a) and G1 («كُلُّ» in 984b) both refer to فاطر 35:36 (كَذَٰلِكَ نَجْزِى كُلَّ كَفُورٍ). G0 was wrongly matched to سبأ 34:4 (لِّيَجْزِىَ ٱلَّذِينَ)."}

## Case: key=`985:G0` (chunk `c11`, verse `985`, item `G0`)
- PDF Page Image: `content-review/_ref/pages/p147.png`
### Verse 985 (sec 64: سُورَةُ سَبَأَ وَفَاطِرٍ, PDF p.147)
- `a`: وَفِي ⦃G0 «ٱلسَّيِّ» → فاطر 35:43⦄يِٕ المَخْفُوضِ هَمْزاً سُكُونُهُ
- `b`: فَشَا، ⦃G2 «بَيِّنَٰتࣲ» → فاطر 35:40⦄ قَصْرُ حَقِّ فَتىً عَلاَ
- `G0` [half `a`, 6:14]: «ٱلسَّيِّ» (word «ٱلسَّيِّيِٕ») | x: «ومكر السيئ ولا»
  - Simple-clean precheck: q_len=1, q[0]=35:43 | sec_kind=surah`سورة سبأ وفاطر` | simple_exact=1 (first=(35, 43)), norm_hits=1 (first=(35, 43)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[35]
  - Mushaf `35:43` (فاطر): ٱسْتِكْبَارًا فِى ٱلْأَرْضِ وَمَكْرَ ٱلسَّيِّئِ وَلَا يَحِيقُ ٱلْمَكْرُ ٱلسَّيِّئُ إِلَّا بِأَهْلِهِۦ فَهَلْ يَنظُرُونَ إِلَّا سُنَّتَ ٱلْأَوَّلِينَ فَلَن تَجِدَ لِسُنَّتِ ٱللَّهِ تَبْدِيلًا وَلَن تَجِدَ لِسُنَّتِ ٱللَّهِ تَحْوِيلًا
- **Wafi Compact** (`b985`, v.985, p.348): قرأ حمزة بتسكين الهمز وصلا ووقفا في لفظ السَّيِّئِ المحفوظ همزه وهو: وَمَكْرَ السَّيِّئِ واحترز بالمخفوض همزه عن المرفوع همزة وهو: وَلا يَحِيقُ الْمَكْرُ السَّيِّئُ فلا خلاف في رفع همزه بين القراء. وقرأ ابن كثير وأبو عمرو وحمزة وحفص: فهم على بيّنت منه بحذف الألف بعد النون على الإفراد، فتكون قراءة غيرهم بإثباتها على الجمع.

### Run 1 Finding(s)
{"id": "C-985-a-G0", "track": "C", "chunk": "c11", "run": "run1", "verse": 985, "half": "a", "item": "G0", "category": "span-extent", "severity": "medium", "confidence": 0.99, "current": "G0 covers 6:14 «ٱلسَّيِّ» inside «ٱلسَّيِّيِٕ», stopping before trailing «يِٕ».", "proposed": "Extend G0 end index to 6:18 so the span covers the full green word «ٱلسَّيِّيِٕ».", "evidence": "p147.png v.985a prints the entire word ٱلسَّيِّيِٕ in green ink; weak-spots/c11.md §5 also notes «Green G0 ends mid-word ٱلسَّيِّ inside ٱلسَّيِّيِٕ».", "reasoning": "Span is truncated before the final hamza-on-ya letter of the green word."}
### Run 2 Finding(s)
{"id": "C-985-a-G0", "track": "C", "chunk": "c11", "run": "run2", "verse": 985, "half": "a", "item": "G0", "category": "span-extent", "severity": "medium", "confidence": 1.0, "current": "G0 [a 6:14] covers «ٱلسَّيِّ» leaving «يِٕ» outside the span", "proposed": "Extend G0 to [a 6:18] covering the full word «ٱلسَّيِّيِٕ»", "evidence": "p147.png v.985a shows the entire word اْلسَّيِّيِٕ in green ink; c11_part5.md v.985a prints ⦃G0 «ٱلسَّيِّ» → فاطر 35:43⦄يِٕ", "reasoning": "The green span G0 terminates mid-word after ٱلسَّيِّ, leaving the final letter يِٕ uncoloured in the data despite the full word being green in the PDF."}

## Case: key=`992:G0` (chunk `c11`, verse `992`, item `G0`)
- PDF Page Image: `content-review/_ref/pages/p148.png`
### Verse 992 (sec 65: سُورَةُ يَاسِينَ, PDF p.148)
- `a`: ⦃G0 «لِيُنذِرَ» → يس 36:70⦄ دُمْ غُصْناً وَالَاحْقَافُ هُمْ بِهَا
- `b`: بِخُلْفٍ هَدَى، ⦃G4 «مَالِي» → يس 36:22 · ياء إضافة⦄ وَ⦃G5 «إِنِّي» → يس 36:24 (+1: 36:25) · ياء إضافة، معا⦄ مَعاً حُلَى
- `G0` [half `a`, 0:9]: «لِيُنذِرَ» (word «لِيُنذِرَ») | x: «لينذر من»
  - Simple-clean precheck: q_len=1, q[0]=36:70 | sec_kind=surah`سورة ياسين` | simple_exact=1 (first=(36, 70)), norm_hits=1 (first=(36, 70)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[36]
  - Mushaf `36:70` (يس): لِّيُنذِرَ مَن كَانَ حَيًّا وَيَحِقَّ ٱلْقَوْلُ عَلَى ٱلْكَٰفِرِينَ
- **Wafi Compact** (`b992`, v.992, p.350): قرأ ابن كثير وأبو عمرو والكوفيون: لِيُنْذِرَ مَنْ كانَ حَيًّا في هذه السورة، لِيُنْذِرَ الَّذِينَ ظَلَمُوا بالأحقاف بياء الغيب، كما نطق به، فتكون قراءة غيرهم وهما: نافع وابن عامر بتاء الخطاب في الموضعين، غير أن البزي اختلف عنه في موضع الأحقاف فروي عنه فيه القراءة بالياء والتاء، ولكن الصحيح أن البزي ليس له في الأحقاف إلا التاء. وياءات الإضافة في هذه السورة: وَما لِيَ لا أَعْبُدُ الَّذِي فَطَرَنِي، إِنِّي إِذًا لَفِي ضَلالٍ مُبِينٍ، إِنِّي آمَنْتُ بِرَبِّكُمْ.

### Run 1 Finding(s)
*(none — run1 marked OK)*
### Run 2 Finding(s)
{"id": "C-992-a-G0", "track": "C", "chunk": "c11", "run": "run2", "verse": 992, "half": "a", "item": "G0", "category": "missing-places", "severity": "medium", "confidence": 0.7, "current": "q: [\"36:70\"]", "proposed": "q: [\"36:70\", \"46:12\"] (with note \"هنا وفي الأحقاف\")", "evidence": "c11_part6.md v.992a: لِيُنذِرَ دُمْ غُصْناً وَالَاحْقَافُ هُمْ بِهَا; Wafi b992 p.350: لِيُنْذِرَ مَنْ كانَ حَيًّا في هذه السورة، لِيُنْذِرَ الَّذِينَ ظَلَمُوا بالأحقاف; Mushaf 46:12: ...لِّيُنذِرَ ٱلَّذِينَ ظَلَمُوا۟...", "reasoning": "The verse explicitly extends the ruling of لِيُنذِرَ to الأحقاف (46:12), just as v.960 and v.1008 include the secondary surah in `q`, yet `q` here omits 46:12."}

## Case: key=`994:G5` (chunk `c11`, verse `994`, item `G5`)
- PDF Page Image: `content-review/_ref/pages/p149.png`
### Verse 994 (sec 66: سُورَةُ وَالصَّافَّاتِ, PDF p.149)
- `a`: وَخَلَّادُهُمْ بِالخُلْفِ ⦃G1 «فَٱلۡمُلۡقِيَٰتِ» → المرسلات 77:5⦄ ⦃G2 «فَٱلۡـ» → العاديات 100:3⦄
- `b`: ـ⦃G3 «مُغِيرَٰتِ» → العاديات 100:3⦄ فِي ⦃G4 «ذِكۡرًا» → المرسلات 77:5⦄ وَ⦃G5 «صُبۡحࣰا» → الصافات 37:177⦄ فَحَصِّلَا
- `G5` [half `b`, 26:33]: «صُبۡحࣰا» (word «وَصُبۡحࣰا») | x: «فساء صباح المنذرين»
  - Simple-clean precheck: q_len=1, q[0]=37:177 | sec_kind=surah`سورة والصافات` | simple_exact=1 (first=(37, 177)), norm_hits=1 (first=(37, 177)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[37]
  - Mushaf `37:177` (الصافات): فَإِذَا نَزَلَ بِسَاحَتِهِمْ فَسَآءَ صَبَاحُ ٱلْمُنذَرِينَ
- **Wafi Compact** (`b993`, v.993-994, p.350): وروي عن خلاد إدغام تاء فَالْمُلْقِياتِ في ذال ذِكْرًا في سورة والمرسلات، وتاء فَالْمُغِيراتِ في صاد صُبْحًا في العاديات بخلف عنه، فله في هذين الموضعين وجهان: الإدغام، والإظهار، وليس لخلف فيهما إلا الإظهار ومعنى: وكذلك يدغم خلّاد في الموضعين المذكورين إدغاما محضا من غير إشارة بالروم، ويمد مدّا مشبعا بخلاف السوسي؛ فإنه يدغم في هذه الكلمات وأشباهها إدغاما محضا مع جواز الإشارة بالروم ومن أجل ذلك يجوز القصر والتوسط والمد.

### Run 1 Finding(s)
{"id": "C-994-b-G5", "track": "C", "chunk": "c11", "run": "run1", "verse": 994, "half": "b", "item": "G5", "category": "wrong-surah", "severity": "high", "confidence": 0.99, "current": "G5 «صُبۡحࣰا» points to الصافات 37:177 (x: «فساء صباح المنذرين»).", "proposed": "Change G5 `q` to [\"100:3\"] (العاديات 100:3: فَٱلْمُغِيرَٰتِ صُبْحًا).", "evidence": "p149.png v.994a–b (وَخَلَّادُهُمْ بِٱلخُلْفِ فَٱلْمُلْقِيَٰتِ فَٱلْمُغِيرَٰتِ فِي ذِكْراً وَصُبْحاً); Mushaf 100:3 (فَٱلْمُغِيرَٰتِ صُبْحًا); Wafi b993 (v.994, p.350): «وتاء فَالْمُغِيراتِ في صاد صُبْحًا في العاديات».", "reasoning": "G5 «صُبۡحࣰا» is the word following فَٱلْمُغِيرَٰتِ in العاديات 100:3, not صَبَاحُ in الصافات 37:177."}
### Run 2 Finding(s)
{"id": "C-994-b-G5", "track": "C", "chunk": "c11", "run": "run2", "verse": 994, "half": "b", "item": "G5", "category": "wrong-surah", "severity": "high", "confidence": 1.0, "current": "q: [\"37:177\"], x: \"فساء صباح المنذرين\"", "proposed": "q: [\"100:3\"], x: \"فالمغيرات صبحا\"", "evidence": "Mushaf 100:3 (العاديات): فَٱلْمُغِيرَٰتِ صُبْحًا; Wafi b993 p.350: وتاء فَالْمُغِيراتِ في صاد صُبْحًا في العاديات", "reasoning": "G5 («صُبۡحࣰا») is paired with G2+G3 («فَٱلۡمُغِيرَٰتِ» → 100:3) in العاديات 100:3, not الصافات 37:177 (صَبَاحُ ٱلْمُنذَرِينَ)."}

## Case: key=`997:G0` (chunk `c11`, verse `997`, item `G0`)
- PDF Page Image: `content-review/_ref/pages/p149.png`
### Verse 997 (sec 66: سُورَةُ وَالصَّافَّاتِ, PDF p.149)
- `a`: وَفِي ⦃G0 «يُنزِفُونَ» → الصافات 37:47⦄ الزَّايَ فَاكْسِرْ شَذاً وَقُلْ
- `b`: فِي الُاخْرَى ثَوَى، وَاضْمُمْ ⦃G3 «يُزِفُّونَ» → الصافات 37:94⦄ فَاكْمُلَا
- `G0` [half `a`, 6:16]: «يُنزِفُونَ» (word «يُنزِفُونَ») | x: «عنها ينزفون»
  - Simple-clean precheck: q_len=1, q[0]=37:47 | sec_kind=surah`سورة والصافات` | simple_exact=1 (first=(37, 47)), norm_hits=1 (first=(37, 47)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[37]
  - Mushaf `37:47` (الصافات): لَا فِيهَا غَوْلٌ وَلَا هُمْ عَنْهَا يُنزَفُونَ
- **Wafi Compact** (`b997`, v.997, p.351): قرأ حمزة والكسائي: وَلا هُمْ عَنْها يُنْزَفُونَ بكسر الزاي فتكون قراءة غيرهما بفتحها، وقرأ الكوفيون بكسر الزاي في الكلمة الأخرى وهي في سورة الواقعة: لا يُصَدَّعُونَ عَنْها وَلا يُنْزِفُونَ فتكون قراءة غيرهم بفتحها. وقرأ حمزة: فَأَقْبَلُوا إِلَيْهِ يَزِفُّونَ بضم الياء فتكون قراءة غيره بفتحها.

### Run 1 Finding(s)
*(none — run1 marked OK)*
### Run 2 Finding(s)
{"id": "C-997-a-G0", "track": "C", "chunk": "c11", "run": "run2", "verse": 997, "half": "a", "item": "G0", "category": "missing-places", "severity": "medium", "confidence": 0.7, "current": "q: [\"37:47\"]", "proposed": "q: [\"37:47\", \"56:19\"] (with note \"هنا وفي الواقعة\")", "evidence": "c11_part6.md v.997a-b: وَفِي يُنزِفُونَ الزَّايَ فَاكْسِرْ شَذاً وَقُلْ / فِي الُاخْرَى ثَوَى; Wafi b997 p.351: في الكلمة الأخرى وهي في سورة الواقعة: لا يُصَدَّعُونَ عَنْها وَلا يُنْزِفُونَ; Mushaf 56:19: لَّا يُصَدَّعُونَ عَنْهَا وَلَا يُنزِفُونَ", "reasoning": "The verse extends the ruling of يُنزِفُونَ to الواقعة 56:19 («فِي الأُخْرَى»), yet `q` only lists 37:47."}

## Case: key=`1062:G3` (chunk `c12`, verse `1062`, item `G3`)
- PDF Page Image: `content-review/_ref/pages/p160.png`
### Verse 1062 (sec 75: سُورَةُ الوَاقِعَةِ وَالحَدِيدِ, PDF p.160)
- `a`: وَ⦃G0 «مِيثَٰقُكُمۡ» → الحديد 57:8⦄ عَنْهُۥ، وَ⦃G1 «كُلࣱّ» → الحديد 57:10⦄ كَفَى، وَ⦃G3 «أَنـ» → الحديد 57:13⦄
- `b`: ـ⦃G4 «ظِرُونَا» → الحديد 57:13⦄ بِقَطْعٍ وَاكْسِرِ الضَّمَّ فَيْصَلَا
- `G3` [half `a`, 41:45]: «أَنـ» (word «وَأَنـ») | x: «انظرونا نقتبس»
  - Simple-clean precheck: q_len=1, q[0]=57:13 | sec_kind=surah`سورة الواقعة والحديد` | simple_exact=1 (first=(57, 13)), norm_hits=1 (first=(57, 13)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[57]
  - Mushaf `57:13` (الحديد): يَوْمَ يَقُولُ ٱلْمُنَٰفِقُونَ وَٱلْمُنَٰفِقَٰتُ لِلَّذِينَ ءَامَنُوا۟ ٱنظُرُونَا نَقْتَبِسْ مِن نُّورِكُمْ قِيلَ ٱرْجِعُوا۟ وَرَآءَكُمْ فَٱلْتَمِسُوا۟ نُورًا فَضُرِبَ بَيْنَهُم بِسُورٍ لَّهُۥ بَابٌۢ بَاطِنُهُۥ فِيهِ ٱلرَّحْمَةُ وَظَٰهِرُهُۥ مِن قِبَلِهِ ٱلْعَذَابُ
- **Wafi Compact** (`b1061`, v.1061-1062, p.367): وقرأ أبو عمرو: وَقَدْ أَخَذَ مِيثاقَكُمْ بضم الهمزة وكسر الخاء مِيثاقَكُمْ برفع القاف، وعلم رفع القاف من لفظه، وقرأ غيره بفتح الهمزة والخاء ونصب القاف. وقرأ ابن عامر: وَكُلًّا وَعَدَ اللَّهُ الْحُسْنى برفع اللام كما لفظ به، وقرأ غيره بنصبها وقرأ حمزة: انْظُرُونا نَقْتَبِسْ مِنْ نُورِكُمْ بهمزة قطع مفتوحة وصلا وابتداء مع كسر ضم الظاء، وقرأ غيره بهمزة وصل تسقط في الوصل وتضم في الابتداء وبضم الظاء.

### Run 1 Finding(s)
{"id": "C-1062-a-G3", "track": "C", "chunk": "c12", "run": "run1", "verse": 1062, "half": "a", "item": "G3", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "w omitted on G3 «أَنـ» (split across halves a/b with G4 «ظِرُونَا»)", "proposed": "w: \"أَنظِرُونَا\"", "evidence": "PDF p.160 (v.1062a-b): «وَأَنـ / ـظِرُونَا»; Mushaf 57:13 (الحديد): «ٱنظُرُونَا نَقْتَبِسْ»; compare v.1064 G2/G3, v.1085 G1/G2, v.1107 G2/G3, v.1116 G2/G3 which set w for split spans.", "reasoning": "The single Qur'anic word «أَنظِرُونَا» (57:13) is split across halves 1062a («أَنـ») and 1062b («ـظِرُونَا»), but G3 is missing the joined word field w."}
### Run 2 Finding(s)
{"id": "C-1062-a-G3", "track": "C", "chunk": "c12", "run": "run2", "verse": 1062, "half": "a", "item": "G3", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "«أَنـ» (no w field; split across 1062a/1062b)", "proposed": "add w: \"أَنظِرُونَا\"", "evidence": "PDF p.160 (v.1062a–b): «وَأَنــــــ / ـــــظِرُونَا»; Mushaf 57:13 (الحديد): «ٱنظُرُونَا نَقْتَبِسْ»; Wafi b1061 (p.367): «وقرأ حمزة: انْظُرُونا نَقْتَبِسْ مِنْ نُورِكُمْ».", "reasoning": "The Qur'anic word «أَنظِرُونَا» is split across half a (G3 «أَنـ») and half b (G4 «ظِرُونَا»), and unlike other split spans in this chunk (e.g. v.1064 G2/G3, v.1085 G1/G2, v.1099 G2/G3, v.1107 G2/G3, v.1116 G2/G3), the joined word field w is missing on G3."}

## Case: key=`1062:G4` (chunk `c12`, verse `1062`, item `G4`)
- PDF Page Image: `content-review/_ref/pages/p160.png`
### Verse 1062 (sec 75: سُورَةُ الوَاقِعَةِ وَالحَدِيدِ, PDF p.160)
- `a`: وَ⦃G0 «مِيثَٰقُكُمۡ» → الحديد 57:8⦄ عَنْهُۥ، وَ⦃G1 «كُلࣱّ» → الحديد 57:10⦄ كَفَى، وَ⦃G3 «أَنـ» → الحديد 57:13⦄
- `b`: ـ⦃G4 «ظِرُونَا» → الحديد 57:13⦄ بِقَطْعٍ وَاكْسِرِ الضَّمَّ فَيْصَلَا
- `G4` [half `b`, 1:9]: «ظِرُونَا» (word «ـظِرُونَا») | x: «آمنوا انظرونا نقتبس»
  - Simple-clean precheck: q_len=1, q[0]=57:13 | sec_kind=surah`سورة الواقعة والحديد` | simple_exact=1 (first=(57, 13)), norm_hits=1 (first=(57, 13)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[57]
  - Mushaf `57:13` (الحديد): يَوْمَ يَقُولُ ٱلْمُنَٰفِقُونَ وَٱلْمُنَٰفِقَٰتُ لِلَّذِينَ ءَامَنُوا۟ ٱنظُرُونَا نَقْتَبِسْ مِن نُّورِكُمْ قِيلَ ٱرْجِعُوا۟ وَرَآءَكُمْ فَٱلْتَمِسُوا۟ نُورًا فَضُرِبَ بَيْنَهُم بِسُورٍ لَّهُۥ بَابٌۢ بَاطِنُهُۥ فِيهِ ٱلرَّحْمَةُ وَظَٰهِرُهُۥ مِن قِبَلِهِ ٱلْعَذَابُ
- **Wafi Compact** (`b1061`, v.1061-1062, p.367): وقرأ أبو عمرو: وَقَدْ أَخَذَ مِيثاقَكُمْ بضم الهمزة وكسر الخاء مِيثاقَكُمْ برفع القاف، وعلم رفع القاف من لفظه، وقرأ غيره بفتح الهمزة والخاء ونصب القاف. وقرأ ابن عامر: وَكُلًّا وَعَدَ اللَّهُ الْحُسْنى برفع اللام كما لفظ به، وقرأ غيره بنصبها وقرأ حمزة: انْظُرُونا نَقْتَبِسْ مِنْ نُورِكُمْ بهمزة قطع مفتوحة وصلا وابتداء مع كسر ضم الظاء، وقرأ غيره بهمزة وصل تسقط في الوصل وتضم في الابتداء وبضم الظاء.

### Run 1 Finding(s)
{"id": "C-1062-b-G4", "track": "C", "chunk": "c12", "run": "run1", "verse": 1062, "half": "b", "item": "G4", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "w omitted on G4 «ظِرُونَا» (split across halves a/b with G3 «أَنـ»)", "proposed": "w: \"أَنظِرُونَا\"", "evidence": "PDF p.160 (v.1062a-b): «وَأَنـ / ـظِرُونَا»; Mushaf 57:13 (الحديد): «ٱنظُرُونَا نَقْتَبِسْ»; compare v.1064 G2/G3, v.1107 G2/G3, v.1116 G2/G3 which set w on both halves.", "reasoning": "The single Qur'anic word «أَنظِرُونَا» (57:13) is split across halves 1062a («أَنـ») and 1062b («ـظِرُونَا»), but G4 is missing the joined word field w."}
### Run 2 Finding(s)
{"id": "C-1062-b-G4", "track": "C", "chunk": "c12", "run": "run2", "verse": 1062, "half": "b", "item": "G4", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "«ظِرُونَا» (no w field; split across 1062a/1062b)", "proposed": "add w: \"أَنظِرُونَا\"", "evidence": "PDF p.160 (v.1062a–b): «وَأَنــــــ / ـــــظِرُونَا»; Mushaf 57:13 (الحديد): «ٱنظُرُونَا نَقْتَبِسْ»; Wafi b1061 (p.367): «وقرأ حمزة: انْظُرُونا نَقْتَبِسْ مِنْ نُورِكُمْ».", "reasoning": "The Qur'anic word «أَنظِرُونَا» is split across half a (G3 «أَنـ») and half b (G4 «ظِرُونَا»), and the joined word field w is missing on G4."}

## Case: key=`1077:G1` (chunk `c12`, verse `1077`, item `G1`)
- PDF Page Image: `content-review/_ref/pages/p162.png`
### Verse 1077 (sec 76: وَمِنْ سُورَةِ المُجَادَلَةِ إِلَى سُورَةِ نُونْ, PDF p.162)
- `a`: ⦃G0 «فَسُحۡقࣰا» → الملك 67:11⦄ سُكُوناً ضُمَّ مَعْ غَيْبِ ⦃G1 «يَعۡلَمُو» → الملك 67:29⦄
- `b`: ⦃G2 «نَ» → الملك 67:29⦄ ⦃G3 «مَنۡ» → الملك 67:29⦄ رُضْ، ⦃G5 «مَعِي» → الملك 67:28⦄ بِاليَا وَ⦃G6 «أَهۡلَكَنِي» → الملك 67:28⦄ انْجَلَى
- `G1` [half `a`, 37:46]: «يَعۡلَمُو» (word «يَعۡلَمُو») | x: «فستعلمون من هو»
  - Simple-clean precheck: q_len=1, q[0]=67:29 | sec_kind=surah`ومن سورة المجادلة إلى سورة نون` | simple_exact=1 (first=(67, 29)), norm_hits=1 (first=(67, 29)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[67]
  - Mushaf `67:29` (الملك): قُلْ هُوَ ٱلرَّحْمَٰنُ ءَامَنَّا بِهِۦ وَعَلَيْهِ تَوَكَّلْنَا فَسَتَعْلَمُونَ مَنْ هُوَ فِى ضَلَٰلٍ مُّبِينٍ
- **Wafi Compact** (`b1077`, v.1077, p.371): قرأ الكسائي: فَسُحْقًا لِأَصْحابِ السَّعِيرِ بضمّ سكون الحاء، وقرأ الباقون بسكون الحاء وقرأ الكسائي أيضا: فسيعلمون من هو فى ضلال مّبين بياء الغيب، وقرأ غيره بتاء الخطاب. وقوله: (من) من ألفاظ القرآن وذكره لتقيد الموضع المختلف فيه للاحتراز عن: فَسَتَعْلَمُونَ كَيْفَ نَذِيرِ فإنه متفق على قراءته بتاء الخطاب. وفي السورة من ياءات الإضافة: إِنْ أَهْلَكَنِيَ اللَّهُ وَمَنْ مَعِيَ أَوْ رَحِمَنا.

### Run 1 Finding(s)
{"id": "C-1077-a-G1", "track": "C", "chunk": "c12", "run": "run1", "verse": 1077, "half": "a", "item": "G1", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "w omitted on G1 «يَعۡلَمُو» (split across halves a/b with G2 «نَ»)", "proposed": "w: \"يَعۡلَمُونَ\"", "evidence": "PDF p.162 (v.1077a-b): «يَعْلَمُو / نَ»; Mushaf 67:29 (الملك): «فَسَتَعْلَمُونَ مَنْ هُوَ فِى ضَلَٰلٍ مُّبِينٍ».", "reasoning": "The single Qur'anic word «يَعۡلَمُونَ» (67:29) is split across halves 1077a («يَعۡلَمُو») and 1077b («نَ»), but G1 is missing the joined word field w."}
### Run 2 Finding(s)
{"id": "C-1077-a-G1", "track": "C", "chunk": "c12", "run": "run2", "verse": 1077, "half": "a", "item": "G1", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "«يَعۡلَمُو» (no w field; split across 1077a/1077b)", "proposed": "add w: \"يَعۡلَمُونَ\"", "evidence": "PDF p.162 (v.1077a–b): «يَعْلَمُو / نَ»; Mushaf 67:29 (الملك): «فَسَتَعْلَمُونَ مَنْ هُوَ فِى ضَلَٰلٍ مُّبِينٍ»; Wafi b1077 (p.371): «وقرأ الكسائي أيضا: فسيعلمون من هو فى ضلال مّبين بياء الغيب».", "reasoning": "The Qur'anic word «يَعۡلَمُونَ» is split across half a (G1 «يَعۡلَمُو») and half b (G2 «نَ»), and the joined word field w is missing on G1."}

## Case: key=`1077:G2` (chunk `c12`, verse `1077`, item `G2`)
- PDF Page Image: `content-review/_ref/pages/p162.png`
### Verse 1077 (sec 76: وَمِنْ سُورَةِ المُجَادَلَةِ إِلَى سُورَةِ نُونْ, PDF p.162)
- `a`: ⦃G0 «فَسُحۡقࣰا» → الملك 67:11⦄ سُكُوناً ضُمَّ مَعْ غَيْبِ ⦃G1 «يَعۡلَمُو» → الملك 67:29⦄
- `b`: ⦃G2 «نَ» → الملك 67:29⦄ ⦃G3 «مَنۡ» → الملك 67:29⦄ رُضْ، ⦃G5 «مَعِي» → الملك 67:28⦄ بِاليَا وَ⦃G6 «أَهۡلَكَنِي» → الملك 67:28⦄ انْجَلَى
- `G2` [half `b`, 0:2]: «نَ» (word «نَ») | x: «فستعلمون من هو»
  - Simple-clean precheck: q_len=1, q[0]=67:29 | sec_kind=surah`ومن سورة المجادلة إلى سورة نون` | simple_exact=1 (first=(67, 29)), norm_hits=1 (first=(67, 29)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[67]
  - Mushaf `67:29` (الملك): قُلْ هُوَ ٱلرَّحْمَٰنُ ءَامَنَّا بِهِۦ وَعَلَيْهِ تَوَكَّلْنَا فَسَتَعْلَمُونَ مَنْ هُوَ فِى ضَلَٰلٍ مُّبِينٍ
- **Wafi Compact** (`b1077`, v.1077, p.371): قرأ الكسائي: فَسُحْقًا لِأَصْحابِ السَّعِيرِ بضمّ سكون الحاء، وقرأ الباقون بسكون الحاء وقرأ الكسائي أيضا: فسيعلمون من هو فى ضلال مّبين بياء الغيب، وقرأ غيره بتاء الخطاب. وقوله: (من) من ألفاظ القرآن وذكره لتقيد الموضع المختلف فيه للاحتراز عن: فَسَتَعْلَمُونَ كَيْفَ نَذِيرِ فإنه متفق على قراءته بتاء الخطاب. وفي السورة من ياءات الإضافة: إِنْ أَهْلَكَنِيَ اللَّهُ وَمَنْ مَعِيَ أَوْ رَحِمَنا.

### Run 1 Finding(s)
{"id": "C-1077-b-G2", "track": "C", "chunk": "c12", "run": "run1", "verse": 1077, "half": "b", "item": "G2", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "w omitted on G2 «نَ» (split across halves a/b with G1 «يَعۡلَمُو»)", "proposed": "w: \"يَعۡلَمُونَ\"", "evidence": "PDF p.162 (v.1077a-b): «يَعْلَمُو / نَ»; Mushaf 67:29 (الملك): «فَسَتَعْلَمُونَ مَنْ هُوَ فِى ضَلَٰلٍ مُّبِينٍ».", "reasoning": "The single Qur'anic word «يَعۡلَمُونَ» (67:29) is split across halves 1077a («يَعۡلَمُو») and 1077b («نَ»), but G2 is missing the joined word field w."}
### Run 2 Finding(s)
{"id": "C-1077-b-G2", "track": "C", "chunk": "c12", "run": "run2", "verse": 1077, "half": "b", "item": "G2", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "«نَ» (no w field; split across 1077a/1077b)", "proposed": "add w: \"يَعۡلَمُونَ\"", "evidence": "PDF p.162 (v.1077a–b): «يَعْلَمُو / نَ»; Mushaf 67:29 (الملك): «فَسَتَعْلَمُونَ مَنْ هُوَ فِى ضَلَٰلٍ مُّبِينٍ»; Wafi b1077 (p.371): «وقرأ الكسائي أيضا: فسيعلمون من هو فى ضلال مّبين بياء الغيب».", "reasoning": "The Qur'anic word «يَعۡلَمُونَ» is split across half a (G1 «يَعۡلَمُو») and half b (G2 «نَ»), and the joined word field w is missing on G2."}
