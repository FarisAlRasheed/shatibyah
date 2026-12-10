# Tie-Break Pack `C_tb15` — Track C (10 disagreements)

PDF pages needed (batch-read all in Turn 1/2):
- `content-review/_ref/pages/p079.png`
- `content-review/_ref/pages/p080.png`
- `content-review/_ref/pages/p081.png`
- `content-review/_ref/pages/p082.png`
- `content-review/_ref/pages/p083.png`

## Case: key=`468:G1` (chunk `c06`, verse `468`, item `G1`)
- PDF Page Image: `content-review/_ref/pages/p079.png`
### Verse 468 (sec 35: سُورَةُ البَقَرَةِ, PDF p.79)
- `a`: وَ⦃G0 «يُنزِلُ» → البقرة 2:90⦄ خَفِّفْهُۥ وَ⦃G1 «تُنزِلُ» → الإسراء 17:93⦄ مِثْلُهُ
- `b`: وَ⦃G2 «نُنزِلُ» → الإسراء 17:82 · حيث وقع⦄ حَقٌّ وَهْوَ فِي الحِجْرِ ثُقِّلَا
- `G1` [half `a`, 23:30]: «تُنزِلُ» (word «وَتُنزِلُ») | x: «حتى تنزل علينا كتابا»
  - Simple-clean precheck: q_len=1, q[0]=17:93 | sec_kind=surah`سورة البقرة` | simple_exact=1 (first=(17, 93)), norm_hits=1 (first=(17, 93)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[17]
  - Mushaf `17:93` (الإسراء): أَوْ يَكُونَ لَكَ بَيْتٌ مِّن زُخْرُفٍ أَوْ تَرْقَىٰ فِى ٱلسَّمَآءِ وَلَن نُّؤْمِنَ لِرُقِيِّكَ حَتَّىٰ تُنَزِّلَ عَلَيْنَا كِتَٰبًا نَّقْرَؤُهُۥ قُلْ سُبْحَانَ رَبِّى هَلْ كُنتُ إِلَّا بَشَرًا رَّسُولًا
- **Wafi Compact** (`b468`, v.468-470, p.206): قرأ المكى والبصري كل فعل مضارع من لفظ يُنَزِّلَ* مضموم الأول بتخفيف الزاي ويلزمه سكون النون سواء كان مبدوءا بياء الغيب مثل: أَنْ يُنَزِّلَ اللَّهُ مِنْ فَضْلِهِ، أم بتاء الخطاب نحو: يَسْئَلُكَ أَهْلُ الْكِتابِ أَنْ تُنَزِّلَ عَلَيْهِمْ. أم بنون العظمة نحو إِنْ نَشَأْ نُنَزِّلْ عَلَيْهِمْ مِنَ السَّماءِ آيَةً. وسواء كان مبنيّا للمعلوم كهذه الأمثلة، أو مبنيّا للمجهول نحو: أَنْ يُنَزَّلَ عَلَيْكُمْ مِنْ خَيْرٍ مِنْ رَبِّكُمْ، ونحو: مِنْ قَبْلِ أَنْ تُنَزَّلَ التَّوْراةُ. وقولنا: مضموم الأول؛ خرج به، وَما يَنْزِلُ مِنَ السَّماءِ وَما يَعْرُجُ فِيها*، فلا خلاف بين القراء في تخفيف زائه. وقرأ الباقون بتشديد الزاى منه فتح النون وقوله: (وهو في الحجر ثقلا) معناه: أن كل ما في الحجر ثقّل لجميع القراء كما يفيده الإطلاق. وفي الحجر موضعان: أولهما ما نُنَزِّلُ الْمَلائِكَةَ إِلَّا بِالْحَقِّ، والثاني: وَما نُنَزِّلُهُ إِلَّا بِقَدَرٍ مَعْلُومٍ، ولا خلاف بين القراء السبعة في تشديدهما،

### Run 1 Finding(s)
{"id": "C-468-a-G1", "track": "C", "chunk": "c06", "run": "run1", "verse": 468, "half": "a", "item": "G1", "category": "ambiguous-ayah", "severity": "high", "confidence": 0.95, "current": "q: [\"17:93\"], note: null", "proposed": "q: [\"3:93\"] or [\"4:153\"], note: \"حيث وقع\"", "evidence": "Mushaf 3:93: «مِن قَبْلِ أَن تُنَزَّلَ ٱلتَّوْرَىٰةُ»; Mushaf 4:153: «أَن تُنَزِّلَ عَلَيْهِمْ كِتَٰبًا». Wafi b468 p.206 cites both 4:153 and 3:93 as examples of «تُنَزِّلُ», and notes that in «سبحان» (17:93) Ibn Kathir actually doubles it (v.469a).", "reasoning": "G1 is missing «حيث وقع», and points to 17:93 (Al-Isra') instead of the first occurrence in the Mushaf (3:93 passive / 4:153 active), even though 17:93 is excepted for Ibn Kathir in v.469."}
### Run 2 Finding(s)
{"id": "C-468-a-G1-1", "track": "C", "chunk": "c06", "run": "run2", "verse": 468, "half": "a", "item": "G1", "category": "ambiguous-ayah", "severity": "high", "confidence": 0.95, "current": "q=[\"17:93\"] (حَتَّىٰ تُنَزِّلَ عَلَيْنَا كِتَٰبًا)", "proposed": "q=[\"4:153\"] (أَن تُنَزِّلَ عَلَيْهِمْ كِتَٰبًا)", "evidence": "Mushaf 3:93 («أَن تُنَزَّلَ»), 4:153 («أَن تُنَزِّلَ عَلَيْهِمْ كِتَٰبًا»), and 9:64 («أَن تُنَزَّلَ») all precede 17:93. Wafi (b468, p.206) cites 4:153: «نحو: يَسْئَلُكَ أَهْلُ الْكِتابِ أَنْ تُنَزِّلَ عَلَيْهِمْ» and 3:93; moreover 17:93 is in Surat al-Isra' («سبحان»), which v.469a treats as an exception where Ibn Kathir does not lighten.", "reasoning": "Pointing G1 in the general rule (v.468) to 17:93 is misleading because 4:153 (and 3:93, 9:64) occur earlier in the Mushaf and 17:93 is specifically excepted for Ibn Kathir in the very next verse (469a)."}
{"id": "C-468-a-G1-2", "track": "C", "chunk": "c06", "run": "run2", "verse": 468, "half": "a", "item": "G1", "category": "wrong-note", "severity": "high", "confidence": 0.95, "current": "note=null", "proposed": "note=\"حيث وقع (ما عدا المستثنى)\"", "evidence": "Wafi (b468, p.206): «قرأ المكى والبصري كل فعل مضارع من لفظ يُنَزِّلَ* مضموم الأول... أم بتاء الخطاب نحو: يَسْئَلُكَ أَهْلُ الْكِتابِ أَنْ تُنَزِّلَ عَلَيْهِمْ».", "reasoning": "Like G2 «نُنزِلُ» in the same verse, G1 «تُنزِلُ» is a general ruling across the Qur'an (excluding al-Hijr and the v.469 exceptions), so «حيث وقع» is missing."}

## Case: key=`476:G0` (chunk `c06`, verse `476`, item `G0`)
- PDF Page Image: `content-review/_ref/pages/p080.png`
### Verse 476 (sec 35: سُورَةُ البَقَرَةِ, PDF p.80)
- `a`: ⦃G0 «عَلِيمࣱ وَقَالُواْ» → البقرة 2:116⦄ الوَاوُ الُاولَى سُقُوطُهَا
- `b`: وَ⦃G1 «كُن فَيَكُونَ» → البقرة 2:117⦄ النَّصْبُ فِي الرَّفْعِ كُفِّلَا
- `G0` [half `a`, 0:18]: «عَلِيمࣱ وَقَالُواْ» (word «عَلِيمࣱ وَقَالُواْ») | x: «واسع عليم وقالوا اتخذ الله ولدا»
  - Simple-clean precheck: q_len=1, q[0]=2:116 | sec_kind=surah`سورة البقرة` | simple_exact=0 (first=None), norm_hits=0 (first=None), q0==first_exact:False, q0==first_norm:False, sample_surahs=[]
  - Mushaf `2:116` (البقرة): وَقَالُوا۟ ٱتَّخَذَ ٱللَّهُ وَلَدًا سُبْحَٰنَهُۥ بَل لَّهُۥ مَا فِى ٱلسَّمَٰوَٰتِ وَٱلْأَرْضِ كُلٌّ لَّهُۥ قَٰنِتُونَ
- **Wafi Compact** (`b476`, v.476-478, p.208): قرأ ابن عامر إِنَّ اللَّهَ واسِعٌ عَلِيمٌ وَقالُوا اتَّخَذَ اللَّهُ وَلَدًا بحذف الواو الأولى من وَقالُوا والتقييد بالأولى للاحتراز عن الثانية فلا خلاف بين القراء في إثباتها، وقرأ كُنْ فَيَكُونُ بالنصب في مكان الرفع يعني بنصب النون بدلا من رفعها في هذه السورة وَإِذا قَضى أَمْرًا فَإِنَّما يَقُولُ لَهُ كُنْ فَيَكُونُ، وَقالَ الَّذِينَ لا يَعْلَمُونَ وفي آل عمران في الكلمة الأولى فيها وهي كُنْ فَيَكُونُ (٤٧) وَيُعَلِّمُهُ،

### Run 1 Finding(s)
{"id": "C-476-a-G0", "track": "C", "chunk": "c06", "run": "run1", "verse": 476, "half": "a", "item": "G0", "category": "missing-places", "severity": "low", "confidence": 0.85, "current": "q: [\"2:116\"]", "proposed": "q: [\"2:115\", \"2:116\"]", "evidence": "Mushaf 2:115 ends with «إِنَّ ٱللَّهَ وَٰسِعٌ عَلِيمٌ», and 2:116 begins with «وَقَالُوا۟ ٱتَّخَذَ ٱللَّهُ وَلَدًا».", "reasoning": "The green span «عَلِيمٌ وَقَالُوا» spans the boundary of 2:115 and 2:116; while the variant is in 2:116, «عَلِيمٌ» comes from 2:115."}
### Run 2 Finding(s)
*(none — run2 marked OK)*

## Case: key=`476:G1` (chunk `c06`, verse `476`, item `G1`)
- PDF Page Image: `content-review/_ref/pages/p080.png`
### Verse 476 (sec 35: سُورَةُ البَقَرَةِ, PDF p.80)
- `a`: ⦃G0 «عَلِيمࣱ وَقَالُواْ» → البقرة 2:116⦄ الوَاوُ الُاولَى سُقُوطُهَا
- `b`: وَ⦃G1 «كُن فَيَكُونَ» → البقرة 2:117⦄ النَّصْبُ فِي الرَّفْعِ كُفِّلَا
- `G1` [half `b`, 2:15]: «كُن فَيَكُونَ» (word «وَكُن فَيَكُونَ») | x: «له كن فيكون»
  - Simple-clean precheck: q_len=1, q[0]=2:117 | sec_kind=surah`سورة البقرة` | simple_exact=7 (first=(2, 117)), norm_hits=7 (first=(2, 117)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[2, 3, 16, 19, 36, 40]
  - Mushaf `2:117` (البقرة): بَدِيعُ ٱلسَّمَٰوَٰتِ وَٱلْأَرْضِ وَإِذَا قَضَىٰٓ أَمْرًا فَإِنَّمَا يَقُولُ لَهُۥ كُن فَيَكُونُ
- **Wafi Compact** (`b476`, v.476-478, p.208): قرأ ابن عامر إِنَّ اللَّهَ واسِعٌ عَلِيمٌ وَقالُوا اتَّخَذَ اللَّهُ وَلَدًا بحذف الواو الأولى من وَقالُوا والتقييد بالأولى للاحتراز عن الثانية فلا خلاف بين القراء في إثباتها، وقرأ كُنْ فَيَكُونُ بالنصب في مكان الرفع يعني بنصب النون بدلا من رفعها في هذه السورة وَإِذا قَضى أَمْرًا فَإِنَّما يَقُولُ لَهُ كُنْ فَيَكُونُ، وَقالَ الَّذِينَ لا يَعْلَمُونَ وفي آل عمران في الكلمة الأولى فيها وهي كُنْ فَيَكُونُ (٤٧) وَيُعَلِّمُهُ،

### Run 1 Finding(s)
*(none — run1 marked OK)*
### Run 2 Finding(s)
{"id": "C-476-b-G1", "track": "C", "chunk": "c06", "run": "run2", "verse": 476, "half": "b", "item": "G1", "category": "missing-places", "severity": "medium", "confidence": 0.75, "current": "q=[\"2:117\"], note=null", "proposed": "q=[\"2:117\",\"3:47\",\"19:35\",\"40:68\",\"16:40\",\"36:82\"], note=\"البقرة وآل عمران (الأولى) ومريم وغافر والنحل ويس\"", "evidence": "Poems 476b–478a and Wafi (b476, p.208) extend the ruling on «كُن فَيَكُونُ» from 2:117 to 3:47 (آل عمران الأولى), 19:35 (مريم), 40:68 (الطول/غافر), 16:40 (النحل), and 36:82 (يس), without repeating the green word in vv.477–478.", "reasoning": "Because «كُن فَيَكُونَ» is not repeated as a green span in vv.477–478, G1 in 476b is the only green span for all six places."}

## Case: key=`485:G0` (chunk `c06`, verse `485`, item `G0`)
- PDF Page Image: `content-review/_ref/pages/p081.png`
### Verse 485 (sec 35: سُورَةُ البَقَرَةِ, PDF p.81)
- `a`: وَ⦃G0 «أَرۡنَا» → البقرة 2:128⦄ وَ⦃G1 «أَرۡنِي» → البقرة 2:260⦄ سَاكِنَا الكَسْرِ دُمْ يَداً
- `b`: وَفِي فُصِّلَتْ يُرْوِي صَفَا دَرِّهِ كُلَى
- `G0` [half `a`, 2:9]: «أَرۡنَا» (word «وَأَرۡنَا») | x: «لك وأرنا مناسكنا»
  - Simple-clean precheck: q_len=1, q[0]=2:128 | sec_kind=surah`سورة البقرة` | simple_exact=1 (first=(2, 128)), norm_hits=1 (first=(2, 128)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[2]
  - Mushaf `2:128` (البقرة): رَبَّنَا وَٱجْعَلْنَا مُسْلِمَيْنِ لَكَ وَمِن ذُرِّيَّتِنَآ أُمَّةً مُّسْلِمَةً لَّكَ وَأَرِنَا مَنَاسِكَنَا وَتُبْ عَلَيْنَآ إِنَّكَ أَنتَ ٱلتَّوَّابُ ٱلرَّحِيمُ
- **Wafi Compact** (`b485`, v.485-486, p.211): قرأ ابن كثير والسوسي: وَأَرِنا مَناسِكَنا، أَرِنَا اللَّهَ جَهْرَةً، أَرِنِي كَيْفَ تُحْيِ الْمَوْتى، أَرِنِي أَنْظُرْ إِلَيْكَ بسكون الراء. وقرأ السوسي وشعبة وابن كثير وابن عامر أَرِنَا الَّذَيْنِ في فصلت بسكون الراء. وقرأ الباقون بإشباع كسر الراء في الجميع والقراءتان سكون الراء وكسرها مأخوذتان من قول الناظم (ساكنا الكسر) وقرأ ابن عامر فَأُمَتِّعُهُ بتخفيف التاء

### Run 1 Finding(s)
{"id": "C-485-a-G0", "track": "C", "chunk": "c06", "run": "run1", "verse": 485, "half": "a", "item": "G0", "category": "missing-places", "severity": "high", "confidence": 0.95, "current": "q: [\"2:128\"], note: null", "proposed": "q: [\"2:128\", \"4:153\"], note: \"في البقرة والنساء\"", "evidence": "Mushaf 4:153: «فَقَالُوٓا۟ أَرِنَا ٱللَّهَ جَهْرَةً». Wafi b485 p.211: «قرأ ابن كثير والسوسي: وَأَرِنا مَناسِكَنا [2:128]، أَرِنَا اللَّهَ جَهْرَةً [4:153]... بسكون الراء». (41:29 is addressed separately in 485b).", "reasoning": "The ruling in 485a applies to both 2:128 and 4:153 (while 41:29 is in 485b), yet G0 omits 4:153."}
### Run 2 Finding(s)
{"id": "C-485-a-G0", "track": "C", "chunk": "c06", "run": "run2", "verse": 485, "half": "a", "item": "G0", "category": "missing-places", "severity": "high", "confidence": 0.98, "current": "q=[\"2:128\"], note=null", "proposed": "q=[\"2:128\",\"4:153\",\"41:29\"], note=\"البقرة والنساء وفصلت\"", "evidence": "Wafi (b485, p.211): «قرأ ابن كثير والسوسي: وَأَرِنا مَناسِكَنا، أَرِنَا اللَّهَ جَهْرَةً... بسكون الراء. وقرأ السوسي وشعبة وابن كثير وابن عامر أَرِنَا الَّذَيْنِ في فصلت بسكون الراء». Mushaf 2:128, 4:153, and 41:29.", "reasoning": "The ruling on «أَرۡنَا» in 485a–b covers 2:128, 4:153 (an-Nisa'), and 41:29 (Fussilat, named in 485b), yet q lists only 2:128."}

## Case: key=`486:G2` (chunk `c06`, verse `486`, item `G2`)
- PDF Page Image: `content-review/_ref/pages/p081.png`
### Verse 486 (sec 35: سُورَةُ البَقَرَةِ, PDF p.81)
- `a`: وَأَخْفَاهُمَا طَلْقٌ، وَخِفُّ ابْنِ عَامِرٍ
- `b`: ⦃G2 «فَأُمۡتِعُهُۥ» → البقرة 2:126⦄، ⦃G3 «أَوۡصَيٰ» → البقرة 2:132⦄ بِ:⦃G4 «وَصَّيٰ» → البقرة 2:132⦄ كَمَا اعْتَلَى
- `G2` [half `b`, 0:13]: «فَأُمۡتِعُهُۥ» (word «فَأُمۡتِعُهُۥ،») | x: «كفر فأمتعه قليلا»
  - Simple-clean precheck: q_len=1, q[0]=2:126 | sec_kind=surah`سورة البقرة` | simple_exact=1 (first=(2, 126)), norm_hits=1 (first=(2, 126)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[2]
  - Mushaf `2:126` (البقرة): وَإِذْ قَالَ إِبْرَٰهِـۧمُ رَبِّ ٱجْعَلْ هَٰذَا بَلَدًا ءَامِنًا وَٱرْزُقْ أَهْلَهُۥ مِنَ ٱلثَّمَرَٰتِ مَنْ ءَامَنَ مِنْهُم بِٱللَّهِ وَٱلْيَوْمِ ٱلْـَٔاخِرِ قَالَ وَمَن كَفَرَ فَأُمَتِّعُهُۥ قَلِيلًا ثُمَّ أَضْطَرُّهُۥٓ إِلَىٰ عَذَابِ ٱلنَّارِ وَبِئْسَ ٱلْمَصِيرُ
- **Wafi Compact** (`b485`, v.485-486, p.211): وقرأ الدوري عن أبي عمرو بإخفاء الحركة أي اختلاسها في كل ما ذكر. وقرأ الباقون بإشباع كسر الراء في الجميع والقراءتان سكون الراء وكسرها مأخوذتان من قول الناظم (ساكنا الكسر) وقرأ ابن عامر فَأُمَتِّعُهُ بتخفيف التاء ويلزم منه سكون الميم وقرأ غيره بفتح الميم وتشديد التاء؛ لأنه ضد التخفيف ويلزمه فتح الميم وقرأ ابن عامر ونافع وأوصى بها، بزيادة ألف بين الواوين مع سكون الواو الثانية وتخفيف الصاد. وقرأ الباقون بحذف الألف مع فتح الواو الثانية وتشديد الصاد وقد لفظ الناظم بالقراءتين معا.

### Run 1 Finding(s)
*(none — run1 marked OK)*
### Run 2 Finding(s)
{"id": "C-486-b-G2", "track": "C", "chunk": "c06", "run": "run2", "verse": 486, "half": "b", "item": "G2", "category": "span-extent", "severity": "low", "confidence": 0.85, "current": "«فَأُمۡتِعُهُۥ»", "proposed": "«فَأُمۡتِعُهُ»", "evidence": "PDF p.81 (v.486b): «فَأُمْتِعُهُ» is in green ink while the small metrical silah waw «ۥ» after the ha' is in black ink.", "reasoning": "The green span extends one character too far to include the black metrical silah mark «ۥ»."}

## Case: key=`490:G1` (chunk `c06`, verse `490`, item `G1`)
- PDF Page Image: `content-review/_ref/pages/p081.png`
### Verse 490 (sec 35: سُورَةُ البَقَرَةِ, PDF p.81)
- `a`: وَفِي التَّاءِ يَاءٌ شَاعَ، وَ⦃G1 «ٱلرِّيحَ» → البقرة 2:164⦄ وَحَّدَا
- `b`: وَفِي الكَهْفِ مَعْهَا وَالشَّرِيعَةِ وَصَّلاَ
- `G1` [half `a`, 30:38]: «ٱلرِّيحَ» (word «وَٱلرِّيحَ») | x: «وتصريف الرياح والسحاب»
  - Simple-clean precheck: q_len=1, q[0]=2:164 | sec_kind=surah`سورة البقرة` | simple_exact=1 (first=(2, 164)), norm_hits=1 (first=(2, 164)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[2]
  - Mushaf `2:164` (البقرة): إِنَّ فِى خَلْقِ ٱلسَّمَٰوَٰتِ وَٱلْأَرْضِ وَٱخْتِلَٰفِ ٱلَّيْلِ وَٱلنَّهَارِ وَٱلْفُلْكِ ٱلَّتِى تَجْرِى فِى ٱلْبَحْرِ بِمَا يَنفَعُ ٱلنَّاسَ وَمَآ أَنزَلَ ٱللَّهُ مِنَ ٱلسَّمَآءِ مِن مَّآءٍ فَأَحْيَا بِهِ ٱلْأَرْضَ بَعْدَ مَوْتِهَا وَبَثَّ فِيهَا مِن كُلِّ دَآبَّةٍ وَتَصْرِيفِ ٱلرِّيَٰحِ وَٱلسَّحَابِ ٱلْمُسَخَّرِ بَيْنَ ٱلسَّمَآءِ وَٱلْأَرْضِ لَـَٔايَٰتٍ لِّقَوْمٍ يَعْقِلُونَ
- **Wafi Compact** (`b489`, v.489-492, p.212): والمعنى: أنهما قرآ بالياء المعجمة المفتوحة في أول الفعل وبعدها طاء مفتوحة مشددة وبعدها عين ساكنة. وقرأ حمزة والكسائي أيضا بتوحيد لفظ الرِّياحِ* أى بحذف الألف فتسكن الياء في هذه السورة وتصريف الرّيح، وفي الكهف تذروه الرّيح، وفي سورة الشريعة وهي الجاثية وتصريف الرّيح.

### Run 1 Finding(s)
*(none — run1 marked OK)*
### Run 2 Finding(s)
{"id": "C-490-a-G1", "track": "C", "chunk": "c06", "run": "run2", "verse": 490, "half": "a", "item": "G1", "category": "missing-places", "severity": "medium", "confidence": 0.7, "current": "q=[\"2:164\"], note=null", "proposed": "q=[\"2:164\",\"18:45\",\"45:5\",\"27:63\",\"7:57\",\"30:48\",\"35:9\",\"15:22\",\"42:33\",\"14:18\",\"25:48\"], note=\"في مواضع معدودة\"", "evidence": "Poems 490a–492b and Wafi (b489, p.212) list 11 places where «الرِّياح» is read singular «الرِّيح»: 2:164, 18:45, 45:5, 27:63, 7:57, 30:48, 35:9, 15:22, 42:33, 14:18, 25:48, without repeating the green span in vv.491–492.", "reasoning": "G1 in 490a is the sole green span for the «الريح/الرياح» section spanning vv.490–492, so listing only 2:164 without the remaining 10 places or a note omits the other surahs."}

## Case: key=`497:G0` (chunk `c06`, verse `497`, item `G0`)
- PDF Page Image: `content-review/_ref/pages/p082.png`
### Verse 497 (sec 35: سُورَةُ البَقَرَةِ, PDF p.82)
- `a`: سِوَى ⦃G0 «أَوۡ» → المزمل 73:3⦄ وَ⦃G1 «قُلۡ» → الإسراء 17:110⦄ لِابْنِ العَلاَ، وَبِكَسْرِهِ
- `b`: لِتَنْوِينِهِ قَالَ ابْنُ ذَكْوَانَ مُقْوِلَا
- `G0` [half `a`, 6:10]: «أَوۡ» (word «أَوۡ») | x: «أو انقص منه قليلا»
  - Simple-clean precheck: q_len=1, q[0]=73:3 | sec_kind=surah`سورة البقرة` | simple_exact=1 (first=(73, 3)), norm_hits=1 (first=(73, 3)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[73]
  - Mushaf `73:3` (المزمل): نِّصْفَهُۥٓ أَوِ ٱنقُصْ مِنْهُ قَلِيلًا
- **Wafi Compact** (`b495`, v.495-498, p.213): ثم استثنى الناظم لأبي عمرو الواو من أو واللام من قُلِ* فقرأ بالضم فيهما حيث وقعا نحو: قُلِ ادْعُوا اللَّهَ أَوِ ادْعُوا الرَّحْمنَ، قُلِ انْظُرُوا ماذا فِي السَّماواتِ وَالْأَرْضِ، أَوِ انْقُصْ مِنْهُ قَلِيلًا. فيكون أبو عمرو قد خالف أصله في أَوِ* وقُلِ* فقط. وقول الناظم (وبكسره لتنوينه) قال ابن ذكوان: مقولا في قوة الاستثناء من مذهب ابن ذكوان؛ لأن مذهبه ضم الساكن الأول في جملة من يضمون، فإذا كان الساكن تنوينا فإن ابن ذكوان يكسره نحو: مَحْظُورًا (٢٠) انْظُرْ، مُنِيبٍ (٣٣) ادْخُلُوها. و(مقولا) بضم الميم وكسر الواو مأخوذ من أقوله مثل قوّله أي جعله قولا له، وهو منصوب على الحال.

### Run 1 Finding(s)
{"id": "C-497-a-G0", "track": "C", "chunk": "c06", "run": "run1", "verse": 497, "half": "a", "item": "G0", "category": "ambiguous-ayah", "severity": "high", "confidence": 0.95, "current": "q: [\"73:3\"], note: null", "proposed": "q: [\"17:110\", \"73:3\"], note: \"حيث وقع\"", "evidence": "Mushaf 17:110: «قُلِ ٱدْعُوا۟ ٱللَّهَ أَوِ ٱدْعُوا۟ ٱلرَّحْمَٰنَ»; 73:3: «نِّصْفَهُۥٓ أَوِ ٱنقُصْ مِنْهُ». Wafi b495 p.213: «استثنى الناظم لأبي عمرو الواو من أو واللام من قُلِ فقرأ بالضم فيهما حيث وقعا نحو: قُلِ ادْعُوا اللَّهَ أَوِ ادْعُوا الرَّحْمنَ... أَوِ انْقُصْ مِنْهُ قَلِيلًا».", "reasoning": "Abu Amr's exception for «أو» before a damma-initial hamzatul-wasl is general («حيث وقع»), and 17:110 precedes 73:3 in the Mushaf."}
### Run 2 Finding(s)
{"id": "C-497-a-G0", "track": "C", "chunk": "c06", "run": "run2", "verse": 497, "half": "a", "item": "G0", "category": "wrong-note", "severity": "high", "confidence": 0.95, "current": "q=[\"73:3\"], note=null", "proposed": "q=[\"4:66\"], note=\"حيث وقع (قبل همزة الوصل المضمومة)\"", "evidence": "Wafi (b495, p.213): «ثم استثنى الناظم لأبي عمرو الواو من أو واللام من قُلِ* فقرأ بالضم فيهما حيث وقعا نحو: قُلِ ادْعُوا اللَّهَ أَوِ ادْعُوا الرَّحْمنَ... أَوِ انْقُصْ مِنْهُ قَلِيلًا». Mushaf occurrences before damma-initial hamzat wasl: 4:66 («أَوِ ٱخْرُجُوا۟»), 17:110 («أَوِ ٱدْعُوا۟»), 73:3 («أَوِ ٱنقُصْ»).", "reasoning": "The exception for «أَوِ» applies wherever it precedes a damma-initial hamzat al-wasl («حيث وقع»), not only in 73:3, and 4:66 / 17:110 precede 73:3 in the Mushaf."}

## Case: key=`497:G1` (chunk `c06`, verse `497`, item `G1`)
- PDF Page Image: `content-review/_ref/pages/p082.png`
### Verse 497 (sec 35: سُورَةُ البَقَرَةِ, PDF p.82)
- `a`: سِوَى ⦃G0 «أَوۡ» → المزمل 73:3⦄ وَ⦃G1 «قُلۡ» → الإسراء 17:110⦄ لِابْنِ العَلاَ، وَبِكَسْرِهِ
- `b`: لِتَنْوِينِهِ قَالَ ابْنُ ذَكْوَانَ مُقْوِلَا
- `G1` [half `a`, 13:17]: «قُلۡ» (word «وَقُلۡ») | x: «قل ادعوا الله»
  - Simple-clean precheck: q_len=1, q[0]=17:110 | sec_kind=surah`سورة البقرة` | simple_exact=1 (first=(17, 110)), norm_hits=1 (first=(17, 110)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[17]
  - Mushaf `17:110` (الإسراء): قُلِ ٱدْعُوا۟ ٱللَّهَ أَوِ ٱدْعُوا۟ ٱلرَّحْمَٰنَ أَيًّا مَّا تَدْعُوا۟ فَلَهُ ٱلْأَسْمَآءُ ٱلْحُسْنَىٰ وَلَا تَجْهَرْ بِصَلَاتِكَ وَلَا تُخَافِتْ بِهَا وَٱبْتَغِ بَيْنَ ذَٰلِكَ سَبِيلًا
- **Wafi Compact** (`b495`, v.495-498, p.213): ثم استثنى الناظم لأبي عمرو الواو من أو واللام من قُلِ* فقرأ بالضم فيهما حيث وقعا نحو: قُلِ ادْعُوا اللَّهَ أَوِ ادْعُوا الرَّحْمنَ، قُلِ انْظُرُوا ماذا فِي السَّماواتِ وَالْأَرْضِ، أَوِ انْقُصْ مِنْهُ قَلِيلًا. فيكون أبو عمرو قد خالف أصله في أَوِ* وقُلِ* فقط. وقول الناظم (وبكسره لتنوينه) قال ابن ذكوان: مقولا في قوة الاستثناء من مذهب ابن ذكوان؛ لأن مذهبه ضم الساكن الأول في جملة من يضمون، فإذا كان الساكن تنوينا فإن ابن ذكوان يكسره نحو: مَحْظُورًا (٢٠) انْظُرْ، مُنِيبٍ (٣٣) ادْخُلُوها. و(مقولا) بضم الميم وكسر الواو مأخوذ من أقوله مثل قوّله أي جعله قولا له، وهو منصوب على الحال.

### Run 1 Finding(s)
{"id": "C-497-a-G1", "track": "C", "chunk": "c06", "run": "run1", "verse": 497, "half": "a", "item": "G1", "category": "ambiguous-ayah", "severity": "high", "confidence": 0.95, "current": "q: [\"17:110\"], note: null", "proposed": "q: [\"7:195\"], note: \"حيث وقع\"", "evidence": "Mushaf 7:195: «قُلِ ٱدْعُوا۟ شُرَكَآءَكُمْ» (followed by 10:101, 17:56, 17:110, 34:22). Wafi b495 p.213: «فقرأ بالضم فيهما حيث وقعا نحو: قُلِ ادْعُوا اللَّهَ... قُلِ انْظُرُوا ماذا فِي السَّماواتِ».", "reasoning": "Abu Amr's exception for «قل» before a damma-initial hamzatul-wasl applies wherever it occurs («حيث وقع»), and 7:195 is the first occurrence in the Mushaf, not 17:110."}
### Run 2 Finding(s)
{"id": "C-497-a-G1", "track": "C", "chunk": "c06", "run": "run2", "verse": 497, "half": "a", "item": "G1", "category": "wrong-note", "severity": "high", "confidence": 0.95, "current": "q=[\"17:110\"], note=null", "proposed": "q=[\"7:195\"], note=\"حيث وقع (قبل همزة الوصل المضمومة)\"", "evidence": "Wafi (b495, p.213): «ثم استثنى الناظم لأبي عمرو الواو من أو واللام من قُلِ* فقرأ بالضم فيهما حيث وقعا نحو: قُلِ ادْعُوا اللَّهَ أَوِ ادْعُوا الرَّحْمنَ، قُلِ انْظُرُوا ماذا فِي السَّماواتِ وَالْأَرْضِ». Mushaf occurrences before damma-initial hamzat wasl: 7:195 («قُلِ ٱدْعُوا۟»), 10:101 («قُلِ ٱنظُرُوا۟»), 17:56, 17:110, 34:22.", "reasoning": "The exception for «قُلِ» applies wherever it precedes a damma-initial hamzat al-wasl («حيث وقع»), not only in 17:110, and 7:195 / 10:101 precede 17:110 in the Mushaf."}

## Case: key=`503:G0` (chunk `c06`, verse `503`, item `G0`)
- PDF Page Image: `content-review/_ref/pages/p083.png`
### Verse 503 (sec 35: سُورَةُ البَقَرَةِ, PDF p.83)
- `a`: وَكَسْرُ ⦃G0 «بُيُوتٍ» → البقرة 2:189⦄ وَ⦃G1 «ٱلۡبُيُوتِ» → البقرة 2:189⦄ يُضَمُّ عَنْ
- `b`: حِمَى جِلَّةٍ وَجْهاً عَلَى الأَصْلِ أَقْبَلَا
- `G0` [half `a`, 9:16]: «بُيُوتٍ» (word «بُيُوتٍ») | x: «تأتوا البيوت من»
  - Simple-clean precheck: q_len=1, q[0]=2:189 | sec_kind=surah`سورة البقرة` | simple_exact=1 (first=(2, 189)), norm_hits=1 (first=(2, 189)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[2]
  - Mushaf `2:189` (البقرة): يَسْـَٔلُونَكَ عَنِ ٱلْأَهِلَّةِ قُلْ هِىَ مَوَٰقِيتُ لِلنَّاسِ وَٱلْحَجِّ وَلَيْسَ ٱلْبِرُّ بِأَن تَأْتُوا۟ ٱلْبُيُوتَ مِن ظُهُورِهَا وَلَٰكِنَّ ٱلْبِرَّ مَنِ ٱتَّقَىٰ وَأْتُوا۟ ٱلْبُيُوتَ مِنْ أَبْوَٰبِهَا وَٱتَّقُوا۟ ٱللَّهَ لَعَلَّكُمْ تُفْلِحُونَ
- **Wafi Compact** (`b503`, v.503, p.218): قرأ حفص وأبو عمرو وورش بضم كسر الباء في لفظ بُيُوتٍ* حيث وقع وكيف نزل، سواء كان مصاحبا للام التعريف نحو: وَأْتُوا الْبُيُوتَ مِنْ أَبْوابِها أم مضافا إلى اسم ظاهر نحو: لا تَدْخُلُوا بُيُوتَ النَّبِيِّ أم إلى ضمير نحو: غَيْرَ بُيُوتِكُمْ أم كان خاليا من اللام والإضافة نحو: فَإِذا دَخَلْتُمْ بُيُوتًا. وقرأ الباقون بكسر الباء في ذلك وأمثاله. وقد أشار الناظم إلى توجيه قراءة الضم بأنها الأصل؛ إذ الأصل في جمع فعل بفتح الفاء وسكون العين أن يكون على فعول مثل: قلب وقلوب، وشيخ وشيوخ. ووجه قراءة الكسر: مجانسة الياء استثقالا لضمة الياء بعد ضمة.

### Run 1 Finding(s)
{"id": "C-503-a-G0", "track": "C", "chunk": "c06", "run": "run1", "verse": 503, "half": "a", "item": "G0", "category": "wrong-surah", "severity": "high", "confidence": 0.99, "current": "q: [\"2:189\"], note: null", "proposed": "q: [\"3:49\"], note: \"حيث وقع\"", "evidence": "Mushaf 2:189 only contains «ٱلْبُيُوتَ» (twice), not indefinite/construct «بُيُوتٍ». First non-«ال» occurrence is 3:49: «فِى بُيُوتِكُمْ». Wafi b503 p.218: «في لفظ بُيُوتٍ حيث وقع وكيف نزل».", "reasoning": "2:189 does not contain «بُيُوتٍ» without «ال»; its first occurrence is 3:49, and the ruling is general («حيث وقع»)."}
### Run 2 Finding(s)
{"id": "C-503-a-G0", "track": "C", "chunk": "c06", "run": "run2", "verse": 503, "half": "a", "item": "G0", "category": "wrong-note", "severity": "high", "confidence": 0.99, "current": "q=[\"2:189\"], note=null", "proposed": "q=[\"2:189\"], note=\"حيث وقع (معرفا ومنكرا ومضافا)\"", "evidence": "Wafi (b503, p.218): «قرأ حفص وأبو عمرو وورش بضم كسر الباء في لفظ بُيُوتٍ* حيث وقع وكيف نزل، سواء كان مصاحبا للام التعريف... أم مضافا... أم كان خاليا من اللام والإضافة». Also in Mushaf 2:189 only «ٱلْبُيُوتَ» appears, whereas annexed/indefinite «بُيُوت» first appears at 3:49 / 7:74.", "reasoning": "The ruling on «بُيُوتٍ» / «ٱلْبُيُوتِ» applies throughout the entire Qur'an («حيث وقع»), not only in 2:189, so note «حيث وقع» is missing."}

## Case: key=`504:G1` (chunk `c06`, verse `504`, item `G1`)
- PDF Page Image: `content-review/_ref/pages/p083.png`
### Verse 504 (sec 35: سُورَةُ البَقَرَةِ, PDF p.83)
- `a`: وَ⦃G0 «لَا تَقۡتُلُوهُمۡ» → البقرة 2:191⦄ بَعْدَهُ ⦃G1 «يَقۡتُلُوكُمُۥ» → البقرة 2:191⦄
- `b`: ⦃G2 «فَإِن قَتَلُوكُمۡ» → البقرة 2:191⦄ قَصْرُهَا شَاعَ وَانْجَلَى
- `G1` [half `a`, 29:43]: «يَقۡتُلُوكُمُۥ» (word «يَقۡتُلُوكُمُۥ») | x: «حتى يقاتلوكم فيه»
  - Simple-clean precheck: q_len=1, q[0]=2:191 | sec_kind=surah`سورة البقرة` | simple_exact=1 (first=(2, 191)), norm_hits=1 (first=(2, 191)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[2]
  - Mushaf `2:191` (البقرة): وَٱقْتُلُوهُمْ حَيْثُ ثَقِفْتُمُوهُمْ وَأَخْرِجُوهُم مِّنْ حَيْثُ أَخْرَجُوكُمْ وَٱلْفِتْنَةُ أَشَدُّ مِنَ ٱلْقَتْلِ وَلَا تُقَٰتِلُوهُمْ عِندَ ٱلْمَسْجِدِ ٱلْحَرَامِ حَتَّىٰ يُقَٰتِلُوكُمْ فِيهِ فَإِن قَٰتَلُوكُمْ فَٱقْتُلُوهُمْ كَذَٰلِكَ جَزَآءُ ٱلْكَٰفِرِينَ
- **Wafi Compact** (`b504`, v.504, p.218): قرأ حمزة والكسائي: ولا تقتلوهم عند المسجد الحرام حتّى يقاتلوكم فيه فإن قاتلوكم بفتح التاء في الأول والياء في الثاني وإسكان القاف فيهما وضم التاء فيهما أيضا مع القصر؛ أى حذف الألف كما لفظ بها. ويحذف الألف في فَإِنْ قاتَلُوكُمْ. وقرأ الباقون بضم التاء في الأول والياء في الثاني وفتح القاف وكسر التاء فيهما مع المد، أي: إثبات ألف بين القاف والتاء في الثلاثة، ولا خلاف في فَاقْتُلُوهُمْ أنه بغير ألف. ومعنى (شاع وانجلا) اشتهر القصر وانكشف.

### Run 1 Finding(s)
*(none — run1 marked OK)*
### Run 2 Finding(s)
{"id": "C-504-a-G1", "track": "C", "chunk": "c06", "run": "run2", "verse": 504, "half": "a", "item": "G1", "category": "span-extent", "severity": "low", "confidence": 0.85, "current": "«يَقۡتُلُوكُمُۥ»", "proposed": "«يَقۡتُلُوكُمُ»", "evidence": "PDF p.83 (v.504a): «يَقْتُلُوكُمُ» is in green ink while the small metrical silah waw «ۥ» after the mim is in black ink.", "reasoning": "The green span extends one character too far to include the black metrical silah mark «ۥ»."}
