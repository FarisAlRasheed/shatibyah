# Tie-Break Pack `C_tb16` — Track C (11 disagreements)

PDF pages needed (batch-read all in Turn 1/2):
- `content-review/_ref/pages/p083.png`
- `content-review/_ref/pages/p084.png`
- `content-review/_ref/pages/p085.png`
- `content-review/_ref/pages/p086.png`

## Case: key=`507:G0` (chunk `c06`, verse `507`, item `G0`)
- PDF Page Image: `content-review/_ref/pages/p083.png`
### Verse 507 (sec 35: سُورَةُ البَقَرَةِ, PDF p.83)
- `a`: وَفِي التَّاءِ فَاضْمُمْ وَافْتَحِ الجِيمَ ⦃G0 «تَرۡجِعُ ٱلۡ» → البقرة 2:210⦄
- `b`: ⦃G1 «أُمُورُ» → البقرة 2:210⦄ سَمَا نَصّاً وَحَيْثُ تَنَزَّلَا
- `G0` [half `a`, 43:55]: «تَرۡجِعُ ٱلۡ» (word «تَرۡجِعُ ٱلۡ») | x: «الله ترجع الأمور»
  - Simple-clean precheck: q_len=1, q[0]=2:210 | sec_kind=surah`سورة البقرة` | simple_exact=6 (first=(2, 210)), norm_hits=6 (first=(2, 210)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[2, 3, 8, 22, 35, 57]
  - Mushaf `2:210` (البقرة): هَلْ يَنظُرُونَ إِلَّآ أَن يَأْتِيَهُمُ ٱللَّهُ فِى ظُلَلٍ مِّنَ ٱلْغَمَامِ وَٱلْمَلَٰٓئِكَةُ وَقُضِىَ ٱلْأَمْرُ وَإِلَى ٱللَّهِ تُرْجَعُ ٱلْأُمُورُ
- **Wafi Compact** (`b507`, v.507, p.219): قرأ نافع وابن كثير وأبو عمرو وعاصم تُرْجَعُ الْأُمُورُ* حيث نزل في القرآن الكريم بضم التاء وفتح الجيم، وقرأ ابن عامر وحمزة والكسائي بفتح التاء وكسر الجيم.

### Run 1 Finding(s)
{"id": "C-507-a-G0", "track": "C", "chunk": "c06", "run": "run1", "verse": 507, "half": "a", "item": "G0", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "G0 «تَرۡجِعُ ٱلۡ» (half a) and G1 «أُمُورُ» (half b) have no w field", "proposed": "Set w: \"تَرۡجِعُ ٱلۡأُمُورُ\" on both G0 (half a) and G1 (half b)", "evidence": "PDF p.83 (p083.png) v.507 splits «تَرْجِعُ الـ» at the end of half a and «ـأُمُورُ» at the start of half b in green ink.", "reasoning": "A Qur'anic phrase is split across halves a and b of verse 507 without the joined word w field."}
### Run 2 Finding(s)
{"id": "C-507-a-G0-1", "track": "C", "chunk": "c06", "run": "run2", "verse": 507, "half": "a", "item": "G0", "category": "wrong-note", "severity": "high", "confidence": 0.99, "current": "q=[\"2:210\"], note=null", "proposed": "q=[\"2:210\"], note=\"حيث وقع\"", "evidence": "Poem 507b: «وَحَيْثُ تَنَزَّلَا». Wafi (b507, p.219): «قرأ نافع وابن كثير وأبو عمرو وعاصم تُرْجَعُ الْأُمُورُ* حيث نزل في القرآن الكريم بضم التاء وفتح الجيم». Mushaf has 6 occurrences: 2:210, 3:109, 8:44, 22:76, 35:4, 57:5.", "reasoning": "The poem explicitly says «وَحَيْثُ تَنَزَّلَا», so «حيث وقع» must be present in the note."}
{"id": "C-507-a-G0-2", "track": "C", "chunk": "c06", "run": "run2", "verse": 507, "half": "a", "item": "G0", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "word=«تَرۡجِعُ ٱلۡ», w=null", "proposed": "word=«تَرۡجِعُ ٱلۡ», w=\"تَرۡجِعُ ٱلۡأُمُورُ\"", "evidence": "PDF p.83 (v.507): «تَرْجِعُ الـ» at the end of half a and «أُمُورُ» at the start of half b split the word «ٱلۡأُمُورُ» across halves.", "reasoning": "«ٱلۡأُمُورُ» is split across 507a (G0) and 507b (G1), and w is missing on G0."}

## Case: key=`507:G1` (chunk `c06`, verse `507`, item `G1`)
- PDF Page Image: `content-review/_ref/pages/p083.png`
### Verse 507 (sec 35: سُورَةُ البَقَرَةِ, PDF p.83)
- `a`: وَفِي التَّاءِ فَاضْمُمْ وَافْتَحِ الجِيمَ ⦃G0 «تَرۡجِعُ ٱلۡ» → البقرة 2:210⦄
- `b`: ⦃G1 «أُمُورُ» → البقرة 2:210⦄ سَمَا نَصّاً وَحَيْثُ تَنَزَّلَا
- `G1` [half `b`, 0:7]: «أُمُورُ» (word «أُمُورُ») | x: «ترجع الأمور»
  - Simple-clean precheck: q_len=1, q[0]=2:210 | sec_kind=surah`سورة البقرة` | simple_exact=6 (first=(2, 210)), norm_hits=6 (first=(2, 210)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[2, 3, 8, 22, 35, 57]
  - Mushaf `2:210` (البقرة): هَلْ يَنظُرُونَ إِلَّآ أَن يَأْتِيَهُمُ ٱللَّهُ فِى ظُلَلٍ مِّنَ ٱلْغَمَامِ وَٱلْمَلَٰٓئِكَةُ وَقُضِىَ ٱلْأَمْرُ وَإِلَى ٱللَّهِ تُرْجَعُ ٱلْأُمُورُ
- **Wafi Compact** (`b507`, v.507, p.219): قرأ نافع وابن كثير وأبو عمرو وعاصم تُرْجَعُ الْأُمُورُ* حيث نزل في القرآن الكريم بضم التاء وفتح الجيم، وقرأ ابن عامر وحمزة والكسائي بفتح التاء وكسر الجيم.

### Run 1 Finding(s)
{"id": "C-507-b-G1", "track": "C", "chunk": "c06", "run": "run1", "verse": 507, "half": "b", "item": "G1", "category": "wrong-note", "severity": "high", "confidence": 0.99, "current": "G0 and G1 both have q: [\"2:210\"], note: null", "proposed": "Add note: \"حيث وقع\" to both G0 and G1", "evidence": "Poem 507b: «وَحَيْثُ تَنَزَّلَا». Wafi b507 p.219: «تُرْجَعُ الْأُمُورُ حيث نزل في القرآن الكريم». Mushaf has 6 occurrences (2:210, 3:109, 8:44, 22:76, 35:4, 57:5).", "reasoning": "The poem explicitly says «وَحَيْثُ تَنَزَّلَا» for all 6 occurrences in the Qur'an, yet both G0 and G1 lack note «حيث وقع»."}
### Run 2 Finding(s)
{"id": "C-507-b-G1", "track": "C", "chunk": "c06", "run": "run2", "verse": 507, "half": "b", "item": "G1", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "word=«أُمُورُ», w=null", "proposed": "word=«أُمُورُ», w=\"تَرۡجِعُ ٱلۡأُمُورُ\"", "evidence": "PDF p.83 (v.507): «تَرْجِعُ الـ» at the end of half a and «أُمُورُ» at the start of half b split the word «ٱلۡأُمُورُ» across halves.", "reasoning": "«ٱلۡأُمُورُ» is split across 507a (G0) and 507b (G1), and w is missing on G1."}

## Case: key=`512:G1` (chunk `c06`, verse `512`, item `G1`)
- PDF Page Image: `content-review/_ref/pages/p083.png`
### Verse 512 (sec 35: سُورَةُ البَقَرَةِ, PDF p.83)
- `a`: وَقَصْرُ ⦃G0 «أَتَيۡتُم مِّن رِّبࣰا» → الروم 30:39⦄ وَ⦃G1 «أَتَيۡتُمُۥ» → البقرة 2:233⦄
- `b`: هُنَا دَارَ وَجْهاً لَيْسَ إِلَّا مُبَجَّلاَ
- `G1` [half `a`, 33:44]: «أَتَيۡتُمُۥ» (word «وَأَتَيۡتُمُۥ») | x: «ما آتيتم بالمعروف»
  - Simple-clean precheck: q_len=1, q[0]=2:233 | sec_kind=surah`سورة البقرة` | simple_exact=1 (first=(2, 233)), norm_hits=1 (first=(2, 233)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[2]
  - Mushaf `2:233` (البقرة): وَٱلْوَٰلِدَٰتُ يُرْضِعْنَ أَوْلَٰدَهُنَّ حَوْلَيْنِ كَامِلَيْنِ لِمَنْ أَرَادَ أَن يُتِمَّ ٱلرَّضَاعَةَ وَعَلَى ٱلْمَوْلُودِ لَهُۥ رِزْقُهُنَّ وَكِسْوَتُهُنَّ بِٱلْمَعْرُوفِ لَا تُكَلَّفُ نَفْسٌ إِلَّا وُسْعَهَا لَا تُضَآرَّ وَٰلِدَةٌۢ بِوَلَدِهَا وَلَا مَوْلُودٌ لَّهُۥ بِوَلَدِهِۦ وَعَلَى ٱلْوَارِثِ مِثْلُ ذَٰلِكَ فَإِنْ أَرَادَا فِصَالًا عَن تَرَاضٍ مِّنْهُمَا وَتَشَاوُرٍ فَلَا جُنَاحَ عَلَيْهِمَا وَإِنْ أَرَدتُّمْ أَن تَسْتَرْضِعُوٓا۟ أَوْلَٰدَكُمْ فَلَا جُنَاحَ عَلَيْكُمْ إِذَا سَلَّمْتُم مَّآ ءَاتَيْتُم بِٱلْمَعْرُوفِ وَٱتَّقُوا۟ ٱللَّهَ وَٱعْلَمُوٓا۟ أَنَّ ٱللَّهَ بِمَا تَعْمَلُونَ بَصِيرٌ
- **Wafi Compact** (`b512`, v.512, p.220): قرأ ابن كثير: وَما آتَيْتُمْ مِنْ رِبًا في الروم، إِذا سَلَّمْتُمْ ما آتَيْتُمْ بِالْمَعْرُوفِ، في هذه السورة بقصر الهمزة فيهما، والمراد بالقصر حذف الألف بعدها، وقرأ غيره بالمد أى بإثبات حرف المد أي: الألف بعد الهمزة في الموضعين. والتبجيل: التعظيم.

### Run 1 Finding(s)
*(none — run1 marked OK)*
### Run 2 Finding(s)
{"id": "C-512-a-G1", "track": "C", "chunk": "c06", "run": "run2", "verse": 512, "half": "a", "item": "G1", "category": "span-extent", "severity": "low", "confidence": 0.85, "current": "«أَتَيۡتُمُۥ»", "proposed": "«أَتَيۡتُمُ»", "evidence": "PDF p.83 (v.512a): «أَتَيْتُمُ» is in green ink while the small metrical silah waw «ۥ» after the mim is in black ink.", "reasoning": "The green span extends one character too far to include the black metrical silah mark «ۥ»."}

## Case: key=`516:G0` (chunk `c06`, verse `516`, item `G0`)
- PDF Page Image: `content-review/_ref/pages/p084.png`
### Verse 516 (sec 35: سُورَةُ البَقَرَةِ, PDF p.84)
- `a`: ⦃G0 «يُضَٰعِفُهُ» → البقرة 2:245⦄ ارْفَعْ فِي الحَدِيدِ وَهَهُنَا
- `b`: سَمَا شُكْرُهُ، وَالعَيْنُ فِي الكُلِّ ثُقِّلاَ
- `G0` [half `a`, 0:11]: «يُضَٰعِفُهُ» (word «يُضَٰعِفُهُ») | x: «حسنا فيضاعفه له»
  - Simple-clean precheck: q_len=1, q[0]=2:245 | sec_kind=surah`سورة البقرة` | simple_exact=2 (first=(2, 245)), norm_hits=2 (first=(2, 245)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[2, 57]
  - Mushaf `2:245` (البقرة): مَّن ذَا ٱلَّذِى يُقْرِضُ ٱللَّهَ قَرْضًا حَسَنًا فَيُضَٰعِفَهُۥ لَهُۥٓ أَضْعَافًا كَثِيرَةً وَٱللَّهُ يَقْبِضُ وَيَبْصُۜطُ وَإِلَيْهِ تُرْجَعُونَ
- **Wafi Compact** (`b516`, v.516-517, p.221): قرأ نافع وابن كثير وأبو عمرو وحمزة والكسائي: فيضاعفه له وله أجر كريم في الحديد، فيضاعفه له أضعافا كثيرة في هذه السورة برفع الفاء، فتكون قراءة ابن عامر وعاصم بنصب الفاء في الموضعين. وقرأ ابن عامر وابن كثير بتشديد العين وحذف الألف قبلها في الموضعين، وكذا في كل فعل مضارع مشتق من المضاعفة سواء بني للفاعل كما هنا أم للمفعول كما في سورة هود: يُضاعَفْ لَهَا الْعَذابُ وسواء اقترن بالضمير كما هنا، وكقوله: وَإِنْ تَكُ حَسَنَةً يُضاعِفْها، يُضاعِفْهُ لَكُمْ. أم تجرد عنه نحو: وَاللَّهُ يُضاعِفُ لِمَنْ يَشاءُ، يُضاعَفْ لَهُ الْعَذابُ يَوْمَ الْقِيامَةِ. الباقين بتخفيف العين، وإثبات الألف قبلها، في الجميع. والحاصل: أن في فَيُضاعِفَهُ* هنا وفي الحديد أربع قراءات: الأولى: بتخفيف العين وإثبات الألف قبلها ورفع الفاء وهذه لنافع وأبي عمرو وحمزة والكسائي. الثانية: بتشديد العين وحذف الألف ورفع الفاء لابن كثير. الثالثة: بتشديد العين وحذف الألف ونصب الفاء لابن عامر. الرابعة: بتخفيف العين وإثبات الألف ونصب الفاء؛ لعاصم. وفي باقي المواضع قراءتان: التشديد لابن كثير وابن عامر، والتخفيف لغيرهما.

### Run 1 Finding(s)
{"id": "C-516-a-G0", "track": "C", "chunk": "c06", "run": "run1", "verse": 516, "half": "a", "item": "G0", "category": "missing-places", "severity": "high", "confidence": 0.99, "current": "q: [\"2:245\"], note: null", "proposed": "q: [\"2:245\", \"57:11\"], note: \"في البقرة والحديد\"", "evidence": "Poem 516a: «يُضَٰعِفُهُ ارْفَعْ فِي الحَدِيدِ وَهَهُنَا». Mushaf 57:11: «فَيُضَٰعِفَهُۥ لَهُۥ وَلَهُۥٓ أَجْرٌ كَرِيمٌ». Wafi b516 p.221: «فيضاعفه له وله أجر كريم في الحديد، فيضاعفه له أضعافا كثيرة في هذه السورة».", "reasoning": "The poem explicitly mentions both Al-Hadid (57:11) and Al-Baqarah (2:245), but G0 omits 57:11."}
### Run 2 Finding(s)
{"id": "C-516-a-G0", "track": "C", "chunk": "c06", "run": "run2", "verse": 516, "half": "a", "item": "G0", "category": "missing-places", "severity": "high", "confidence": 0.99, "current": "q=[\"2:245\"], note=null", "proposed": "q=[\"2:245\",\"57:11\"], note=\"في الحديد والبقرة (ورفع الفاء فيهما، وتشديد العين حيث وقع)\"", "evidence": "Poem 516a: «يُضَاعِفُهُ ارْفَعْ فِي الحَدِيدِ وَهَهُنَا». Wafi (b516, p.221): «قرأ نافع... فيضاعفه له وله أجر كريم في الحديد، فيضاعفه له أضعافا كثيرة في هذه السورة برفع الفاء... وقرأ ابن عامر وابن كثير بتشديد العين وحذف الألف قبلها في الموضعين، وكذا في كل فعل مضارع مشتق من المضاعفة». Mushaf 2:245 and 57:11.", "reasoning": "Poem 516a explicitly specifies both Surat al-Hadid (57:11) and al-Baqarah (2:245), yet 57:11 is omitted from q."}

## Case: key=`517:G3` (chunk `c06`, verse `517`, item `G3`)
- PDF Page Image: `content-review/_ref/pages/p084.png`
### Verse 517 (sec 35: سُورَةُ البَقَرَةِ, PDF p.84)
- `a`: كَمَا دَارَ وَاقْصُرْ مَعْ ⦃G2 «مُضَعَّفَةࣰ» → آل عمران 3:130⦄، وَقُلْ
- `b`: ⦃G3 «عَسِيتُمۡ» → البقرة 2:246⦄ بِكَسْرِ السِّينِ حَيْثُ أَتَى انْجَلَى
- `G3` [half `b`, 0:9]: «عَسِيتُمۡ» (word «عَسِيتُمۡ») | x: «هل عسيتم إن»
  - Simple-clean precheck: q_len=1, q[0]=2:246 | sec_kind=surah`سورة البقرة` | simple_exact=2 (first=(2, 246)), norm_hits=2 (first=(2, 246)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[2, 47]
  - Mushaf `2:246` (البقرة): أَلَمْ تَرَ إِلَى ٱلْمَلَإِ مِنۢ بَنِىٓ إِسْرَٰٓءِيلَ مِنۢ بَعْدِ مُوسَىٰٓ إِذْ قَالُوا۟ لِنَبِىٍّ لَّهُمُ ٱبْعَثْ لَنَا مَلِكًا نُّقَٰتِلْ فِى سَبِيلِ ٱللَّهِ قَالَ هَلْ عَسَيْتُمْ إِن كُتِبَ عَلَيْكُمُ ٱلْقِتَالُ أَلَّا تُقَٰتِلُوا۟ قَالُوا۟ وَمَا لَنَآ أَلَّا نُقَٰتِلَ فِى سَبِيلِ ٱللَّهِ وَقَدْ أُخْرِجْنَا مِن دِيَٰرِنَا وَأَبْنَآئِنَا فَلَمَّا كُتِبَ عَلَيْهِمُ ٱلْقِتَالُ تَوَلَّوْا۟ إِلَّا قَلِيلًا مِّنْهُمْ وَٱللَّهُ عَلِيمٌۢ بِٱلظَّٰلِمِينَ
- **Wafi Compact** (`b516`, v.516-517, p.221): وقرأ ابن عامر وابن كثير بتشديد العين وحذف الألف قبلها في الموضعين، وأشار الناظم إلى هذا العموم بقوله: (كما دار) أي: حيث وقع وعلى أية صورة نزل، وكذا يثقلان العين ويحذفان الألف قبلها في لفظ مُضاعَفَةً في قوله تعالى في آل عمران: لا تأكلوا الرّبوا أضعافا مضعّفة فتكون قراءة الباقين بتخفيف العين، وإثبات الألف قبلها، في الجميع. وقرأ نافع: قالَ هَلْ عَسَيْتُمْ إِنْ كُتِبَ عَلَيْكُمُ هنا، فَهَلْ عَسَيْتُمْ إِنْ تَوَلَّيْتُمْ في القتال بكسر السين في الموضعين، فتكون قراءة غيره بفتحها فيهما.

### Run 1 Finding(s)
{"id": "C-517-b-G3", "track": "C", "chunk": "c06", "run": "run1", "verse": 517, "half": "b", "item": "G3", "category": "wrong-note", "severity": "high", "confidence": 0.99, "current": "q: [\"2:246\"], note: null", "proposed": "q: [\"2:246\"], note: \"حيث وقع\" (أو [\"2:246\", \"47:22\"], note: \"الموضعان\")", "evidence": "Poem 517b: «عَسِيتُمْ بِكَسْرِ السِّينِ حَيْثُ أَتَى انْجَلَى». Wafi b516 p.221: «قالَ هَلْ عَسَيْتُمْ إِنْ كُتِبَ عَلَيْكُمُ هنا، فَهَلْ عَسَيْتُمْ إِنْ تَوَلَّيْتُمْ في القتال... في الموضعين».", "reasoning": "The poem explicitly says «حَيْثُ أَتَى», covering both 2:246 and 47:22, yet G3 has no «حيث وقع» note and omits 47:22."}
### Run 2 Finding(s)
{"id": "C-517-b-G3", "track": "C", "chunk": "c06", "run": "run2", "verse": 517, "half": "b", "item": "G3", "category": "wrong-note", "severity": "high", "confidence": 0.99, "current": "q=[\"2:246\"], note=null", "proposed": "q=[\"2:246\",\"47:22\"], note=\"حيث وقع\"", "evidence": "Poem 517b: «عَسِيتُمْ بِكَسْرِ السِّينِ حَيْثُ أَتَى انْجَلَى». Wafi (b516, p.221): «وقرأ نافع: قالَ هَلْ عَسَيْتُمْ إِنْ كُتِبَ عَلَيْكُمُ هنا، فَهَلْ عَسَيْتُمْ إِنْ تَوَلَّيْتُمْ في القتال بكسر السين في الموضعين». Mushaf 2:246 and 47:22.", "reasoning": "The poem explicitly says «حَيْثُ أَتَى» (covering both 2:246 and 47:22), yet note «حيث وقع» and 47:22 are missing."}

## Case: key=`529:G1` (chunk `c06`, verse `529`, item `G1`)
- PDF Page Image: `content-review/_ref/pages/p085.png`
### Verse 529 (sec 35: سُورَةُ البَقَرَةِ, PDF p.85)
- `a`: ⦃G0 «تَنَزَّلُ» → الحجر 15:8 (+3: 26:221, 26:222, 97:4) · أربعة مواضع: الحجر، والشعراء (موضعان)، والقدر⦄ عَنْهُۥ أَرْبَعٌ وَ⦃G1 «تَنَاصَرُو» → الصافات 37:25⦄
- `b`: ⦃G2 «نَ» → الصافات 37:25⦄، ⦃G3 «نَارࣰا تَلَظَّيٰ» → الليل 92:14⦄، ⦃G4 «إِذۡ تَلَقَّوۡنَ» → النور 24:15⦄ ثَقَّلَا
- `G1` [half `a`, 29:39]: «تَنَاصَرُو» (word «وَتَنَاصَرُو») | x: «ما لكم لا تناصرون»
  - Simple-clean precheck: q_len=1, q[0]=37:25 | sec_kind=surah`سورة البقرة` | simple_exact=1 (first=(37, 25)), norm_hits=1 (first=(37, 25)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[37]
  - Mushaf `37:25` (الصافات): مَا لَكُمْ لَا تَنَاصَرُونَ
- **Wafi Compact** (`b526`, v.526-535, p.224): تَنَزَّلُ الْمَلائِكَةُ في القدر، ما لَكُمْ لا تَناصَرُونَ في الصافات، نارًا تَلَظَّى في الليل، إِذْ تَلَقَّوْنَهُ في النور، لا تَكَلَّمُ نَفْسٌ في هود، وَإِنْ تَوَلَّوْا فَإِنِّي أَخافُ عَلَيْكُمْ، فَإِنْ تَوَلَّوْا فَقَدْ أَبْلَغْتُكُمْ ما أُرْسِلْتُ بِهِ في هود، السادس: حصر الناظم (تنزل) في أربعة مواضع فخرج نحو: وَما تَنَزَّلَتْ بِهِ الشَّياطِينُ فليس فيه تشديد. فَتَفَرَّقَ بِكُمْ، ساكن صحيح نحو: إِذْ تَلَقَّوْنَهُ، فَإِنْ تَوَلَّوْا*، حرف مد نحو: لا تَناصَرُونَ، وَلا تَعاوَنُوا عَلَى الْإِثْمِ.

### Run 1 Finding(s)
{"id": "C-529-a-G1", "track": "C", "chunk": "c06", "run": "run1", "verse": 529, "half": "a", "item": "G1", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "G1 «تَنَاصَرُو» (half a) and G2 «نَ» (half b) have no w field", "proposed": "Set w: \"تَنَاصَرُونَ\" on both G1 (half a) and G2 (half b)", "evidence": "PDF p.85 (p085.png) v.529 splits «تَنَاصَرُو» at the end of half a and «نَ» at the start of half b in green ink.", "reasoning": "A single Qur'anic word is split across halves a and b of verse 529 without the joined word w field."}
### Run 2 Finding(s)
{"id": "C-529-a-G1", "track": "C", "chunk": "c06", "run": "run2", "verse": 529, "half": "a", "item": "G1", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "word=«تَنَاصَرُو», w=null", "proposed": "word=«تَنَاصَرُو», w=\"تَنَاصَرُونَ\"", "evidence": "PDF p.85 (v.529): «تَنَاصَرُو» at end of half a and «نَ» at start of half b form one green word split across halves.", "reasoning": "The word «تَنَاصَرُونَ» is split across 529a (G1) and 529b (G2), and w is missing on G1."}

## Case: key=`529:G2` (chunk `c06`, verse `529`, item `G2`)
- PDF Page Image: `content-review/_ref/pages/p085.png`
### Verse 529 (sec 35: سُورَةُ البَقَرَةِ, PDF p.85)
- `a`: ⦃G0 «تَنَزَّلُ» → الحجر 15:8 (+3: 26:221, 26:222, 97:4) · أربعة مواضع: الحجر، والشعراء (موضعان)، والقدر⦄ عَنْهُۥ أَرْبَعٌ وَ⦃G1 «تَنَاصَرُو» → الصافات 37:25⦄
- `b`: ⦃G2 «نَ» → الصافات 37:25⦄، ⦃G3 «نَارࣰا تَلَظَّيٰ» → الليل 92:14⦄، ⦃G4 «إِذۡ تَلَقَّوۡنَ» → النور 24:15⦄ ثَقَّلَا
- `G2` [half `b`, 0:2]: «نَ» (word «نَ،») | x: «ما لكم لا تناصرون»
  - Simple-clean precheck: q_len=1, q[0]=37:25 | sec_kind=surah`سورة البقرة` | simple_exact=1 (first=(37, 25)), norm_hits=1 (first=(37, 25)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[37]
  - Mushaf `37:25` (الصافات): مَا لَكُمْ لَا تَنَاصَرُونَ
- **Wafi Compact** (`b526`, v.526-535, p.224): تَنَزَّلُ الْمَلائِكَةُ في القدر، ما لَكُمْ لا تَناصَرُونَ في الصافات، نارًا تَلَظَّى في الليل، إِذْ تَلَقَّوْنَهُ في النور، لا تَكَلَّمُ نَفْسٌ في هود، وَإِنْ تَوَلَّوْا فَإِنِّي أَخافُ عَلَيْكُمْ، فَإِنْ تَوَلَّوْا فَقَدْ أَبْلَغْتُكُمْ ما أُرْسِلْتُ بِهِ في هود، السادس: حصر الناظم (تنزل) في أربعة مواضع فخرج نحو: وَما تَنَزَّلَتْ بِهِ الشَّياطِينُ فليس فيه تشديد. فَتَفَرَّقَ بِكُمْ، ساكن صحيح نحو: إِذْ تَلَقَّوْنَهُ، فَإِنْ تَوَلَّوْا*، حرف مد نحو: لا تَناصَرُونَ، وَلا تَعاوَنُوا عَلَى الْإِثْمِ.

### Run 1 Finding(s)
*(none — run1 marked OK)*
### Run 2 Finding(s)
{"id": "C-529-b-G2", "track": "C", "chunk": "c06", "run": "run2", "verse": 529, "half": "b", "item": "G2", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "word=«نَ», w=null", "proposed": "word=«نَ», w=\"تَنَاصَرُونَ\"", "evidence": "PDF p.85 (v.529): «تَنَاصَرُو» at end of half a and «نَ» at start of half b form one green word split across halves.", "reasoning": "The word «تَنَاصَرُونَ» is split across 529a (G1) and 529b (G2), and w is missing on G2."}

## Case: key=`530:G2` (chunk `c06`, verse `530`, item `G2`)
- PDF Page Image: `content-review/_ref/pages/p085.png`
### Verse 530 (sec 35: سُورَةُ البَقَرَةِ, PDF p.85)
- `a`: ⦃G0 «تَكَلَّمُ» → هود 11:105⦄ مَعْ حَرْفَيْ ⦃G1 «تَوَلَّوۡاْ» → هود 11:3 (+3: 11:57, 24:54, 60:9) · موضعان في هود، وفي النور، وفي الممتحنة⦄ بِهُودِهَا
- `b`: وَفِي نُورِهَا وَالِامْتِحَانِ، وَبَعْدَ⦃G2 «لَا» → الأنفال 8:46⦄
- `G2` [half `b`, 40:43]: «لَا» (word «وَبَعْدَلَا») | x: «ولا تنازعوا»
  - Simple-clean precheck: q_len=1, q[0]=8:46 | sec_kind=surah`سورة البقرة` | simple_exact=1 (first=(8, 46)), norm_hits=1 (first=(8, 46)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[8]
  - Mushaf `8:46` (الأنفال): وَأَطِيعُوا۟ ٱللَّهَ وَرَسُولَهُۥ وَلَا تَنَٰزَعُوا۟ فَتَفْشَلُوا۟ وَتَذْهَبَ رِيحُكُمْ وَٱصْبِرُوٓا۟ إِنَّ ٱللَّهَ مَعَ ٱلصَّٰبِرِينَ
- **Wafi Compact** (`b526`, v.526-535, p.224): وَإِنْ تَوَلَّوْا فَإِنِّي أَخافُ عَلَيْكُمْ، فَإِنْ تَوَلَّوْا فَقَدْ أَبْلَغْتُكُمْ ما أُرْسِلْتُ بِهِ في هود، فَإِنْ تَوَلَّوْا فَإِنَّما عَلَيْهِ ما حُمِّلَ في النور، وَظاهَرُوا عَلى إِخْراجِكُمْ أَنْ تَوَلَّوْهُمْ في الممتحنة، وَلا تَوَلَّوْا عَنْهُ، وَلا تَنازَعُوا فَتَفْشَلُوا في الأنفال وَلا تَبَرَّجْنَ تَبَرُّجَ الْجاهِلِيَّةِ الْأُولى، الخامس: حصر لفظ تَوَلَّوْا* في خمسة مواضع: في الأنفال موضع، وفي هود موضعان، وفي النور موضع، وفي الممتحنة موضع. وقد سبق بيان هذه المواضع كلها، فكل ما خرج عن هذه المواضع لا يشدد نحو: وَإِنْ تَوَلَّوْا فَإِنَّما هُمْ فِي شِقاقٍ في البقرة، وَإِنْ تَوَلَّوْا فَاعْلَمُوا أَنَّ اللَّهَ مَوْلاكُمْ بالأنفال، وَلَوْ أَسْمَعَهُمْ لَتَوَلَّوْا وَهُمْ مُعْرِضُونَ بها أيضا، فَإِنْ تَوَلَّوْا فَاعْلَمْ أَنَّما يُرِيدُ اللَّهُ أَنْ يُصِيبَهُمْ بِبَعْضِ ذُنُوبِهِمْ بالمائدة، فَإِنْ تَوَلَّوْا فَقُلْ حَسْبِيَ اللَّهُ بالتوبة فَإِنْ تَوَلَّوْا فَقُلْ آذَنْتُكُمْ عَلى سَواءٍ بالأنبياء. فهذه الأفعال كلها لا تشديد فيها؛ لأنها كلها أفعال ماضية. وأما فَإِنْ تَوَلَّوْا فَإِنَّ اللَّهَ لا يُحِبُّ الْكافِرِينَ بآل عمران فيحتمل أن يكون ماضيا فلا يشدد، وأن يكون مضارعا فيشدد، ولكنه لم يشدد ولم يذكر في هذه التاءات لعدم القطع بكونه مضارعا. والخلاصة: أن التشديد خاص بالمواضع الخمسة للقطع بكونه أفعالا مضارعة، وأما غيرها فلا تشديد فيه؛ إما لكونه مقطوعا بأنه ماض، وإما لكونه مشكوكا في كونه مضارعا أو ماضيا. فَتَفَرَّقَ بِكُمْ، ساكن صحيح نحو: إِذْ تَلَقَّوْنَهُ، فَإِنْ تَوَلَّوْا*،

### Run 1 Finding(s)
{"id": "C-530-b-G2", "track": "C", "chunk": "c06", "run": "run1", "verse": 530, "half": "b", "item": "G2", "category": "wrong-ayah", "severity": "high", "confidence": 0.99, "current": "q: [\"8:46\"] (x: \"ولا تنازعوا\")", "proposed": "q: [\"8:20\"] (x: \"ولا تولوا عنه\")", "evidence": "Poem 530b–531a: «وَبَعْدَ لَا / فِي الَانْفَالِ أَيْضاً، ثُمَّ فِيهَا تَنَازَعُوا». Mushaf 8:20: «وَلَا تَوَلَّوْا۟ عَنْهُ». Wafi b526 p.224: «وَلا تَوَلَّوْا عَنْهُ، وَلا تَنازَعُوا فَتَفْشَلُوا في الأنفال».", "reasoning": "«وَبَعْدَ لَا فِي الَانْفَالِ» refers to the 5th place of «تَوَلَّوْا» (8:20 «وَلَا تَوَلَّوْا۟ عَنْهُ»); 8:46 is «وَلَا تَنَٰزَعُوا۟», which is G0 of verse 531."}
### Run 2 Finding(s)
*(none — run2 marked OK)*

## Case: key=`532:G0` (chunk `c06`, verse `532`, item `G0`)
- PDF Page Image: `content-review/_ref/pages/p085.png`
### Verse 532 (sec 35: سُورَةُ البَقَرَةِ, PDF p.85)
- `a`: وَفِي التَّوْبَةِ الغَرَّاءِ ⦃G0 «قُلۡ هَلۡ تَرَبَّصُو» → التوبة 9:52⦄
- `b`: ⦃G1 «نَ» → التوبة 9:52⦄ عَنْهُ وَجَمْعُ السَّاكِنَيْنِ هُنَا انْجَلَى
- `G0` [half `a`, 29:49]: «قُلۡ هَلۡ تَرَبَّصُو» (word «قُلۡ هَلۡ تَرَبَّصُو») | x: «قل هل تربصون بنا»
  - Simple-clean precheck: q_len=1, q[0]=9:52 | sec_kind=surah`سورة البقرة` | simple_exact=1 (first=(9, 52)), norm_hits=1 (first=(9, 52)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[9]
  - Mushaf `9:52` (التوبة): قُلْ هَلْ تَرَبَّصُونَ بِنَآ إِلَّآ إِحْدَى ٱلْحُسْنَيَيْنِ وَنَحْنُ نَتَرَبَّصُ بِكُمْ أَن يُصِيبَكُمُ ٱللَّهُ بِعَذَابٍ مِّنْ عِندِهِۦٓ أَوْ بِأَيْدِينَا فَتَرَبَّصُوٓا۟ إِنَّا مَعَكُم مُّتَرَبِّصُونَ
- **Wafi Compact** (`b526`, v.526-535, p.224): تَكادُ تَمَيَّزُ بالملك، إِنَّ لَكُمْ فِيهِ لَما تَخَيَّرُونَ بالقلم،

### Run 1 Finding(s)
{"id": "C-532-a-G0", "track": "C", "chunk": "c06", "run": "run1", "verse": 532, "half": "a", "item": "G0", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "G0 «قُلۡ هَلۡ تَرَبَّصُو» (half a) and G1 «نَ» (half b) have no w field", "proposed": "Set w: \"قُلۡ هَلۡ تَرَبَّصُونَ\" on both G0 (half a) and G1 (half b)", "evidence": "PDF p.85 (p085.png) v.532 splits «قُلْ هَلْ تَرَبَّصُو» at the end of half a and «نَ» at the start of half b in green ink.", "reasoning": "A Qur'anic phrase is split across halves a and b of verse 532 without the joined word w field."}
### Run 2 Finding(s)
{"id": "C-532-a-G0", "track": "C", "chunk": "c06", "run": "run2", "verse": 532, "half": "a", "item": "G0", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "word=«قُلۡ هَلۡ تَرَبَّصُو», w=null", "proposed": "word=«قُلۡ هَلۡ تَرَبَّصُو», w=\"قُلۡ هَلۡ تَرَبَّصُونَ\"", "evidence": "PDF p.85 (v.532): «قُلْ هَلْ تَرَبَّصُو» at end of half a and «نَ» at start of half b split «تَرَبَّصُونَ» across halves.", "reasoning": "The word «تَرَبَّصُونَ» is split across 532a (G0) and 532b (G1), and w is missing on G0."}

## Case: key=`532:G1` (chunk `c06`, verse `532`, item `G1`)
- PDF Page Image: `content-review/_ref/pages/p085.png`
### Verse 532 (sec 35: سُورَةُ البَقَرَةِ, PDF p.85)
- `a`: وَفِي التَّوْبَةِ الغَرَّاءِ ⦃G0 «قُلۡ هَلۡ تَرَبَّصُو» → التوبة 9:52⦄
- `b`: ⦃G1 «نَ» → التوبة 9:52⦄ عَنْهُ وَجَمْعُ السَّاكِنَيْنِ هُنَا انْجَلَى
- `G1` [half `b`, 0:2]: «نَ» (word «نَ») | x: «قل هل تربصون بنا»
  - Simple-clean precheck: q_len=1, q[0]=9:52 | sec_kind=surah`سورة البقرة` | simple_exact=1 (first=(9, 52)), norm_hits=1 (first=(9, 52)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[9]
  - Mushaf `9:52` (التوبة): قُلْ هَلْ تَرَبَّصُونَ بِنَآ إِلَّآ إِحْدَى ٱلْحُسْنَيَيْنِ وَنَحْنُ نَتَرَبَّصُ بِكُمْ أَن يُصِيبَكُمُ ٱللَّهُ بِعَذَابٍ مِّنْ عِندِهِۦٓ أَوْ بِأَيْدِينَا فَتَرَبَّصُوٓا۟ إِنَّا مَعَكُم مُّتَرَبِّصُونَ
- **Wafi Compact** (`b526`, v.526-535, p.224): تَكادُ تَمَيَّزُ بالملك، إِنَّ لَكُمْ فِيهِ لَما تَخَيَّرُونَ بالقلم،

### Run 1 Finding(s)
*(none — run1 marked OK)*
### Run 2 Finding(s)
{"id": "C-532-b-G1", "track": "C", "chunk": "c06", "run": "run2", "verse": 532, "half": "b", "item": "G1", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "word=«نَ», w=null", "proposed": "word=«نَ», w=\"قُلۡ هَلۡ تَرَبَّصُونَ\"", "evidence": "PDF p.85 (v.532): «قُلْ هَلْ تَرَبَّصُو» at end of half a and «نَ» at start of half b split «تَرَبَّصُونَ» across halves.", "reasoning": "The word «تَرَبَّصُونَ» is split across 532a (G0) and 532b (G1), and w is missing on G1."}

## Case: key=`533:G1` (chunk `c06`, verse `533`, item `G1`)
- PDF Page Image: `content-review/_ref/pages/p086.png`
### Verse 533 (sec 35: سُورَةُ البَقَرَةِ, PDF p.86)
- `a`: ⦃G0 «تَمَيَّزُ» → الملك 67:8⦄ يَرْوِي ثُمَّ حَرْفَ ⦃G1 «تَخَيَّرُو» → القلم 68:38⦄
- `b`: ⦃G2 «نَ» → القلم 68:38⦄ ⦃G3 «عَنۡهُ تَلَهَّيٰ» → عبس 80:10⦄ قَبْلَهُ الهَاءَ وَصَّلَا
- `G1` [half `a`, 31:41]: «تَخَيَّرُو» (word «تَخَيَّرُو») | x: «لما تخيرون»
  - Simple-clean precheck: q_len=1, q[0]=68:38 | sec_kind=surah`سورة البقرة` | simple_exact=1 (first=(68, 38)), norm_hits=1 (first=(68, 38)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[68]
  - Mushaf `68:38` (القلم): إِنَّ لَكُمْ فِيهِ لَمَا تَخَيَّرُونَ
- **Wafi Compact** (`b526`, v.526-535, p.224): فَأَنْتَ عَنْهُ تَلَهَّى في عبس، وَقَبائِلَ لِتَعارَفُوا في الحجرات، وفيها وَلا تَنابَزُوا بِالْأَلْقابِ، وَلا تَجَسَّسُوا وهذان الحرفان واقعان في السورة قبل لِتَعارَفُوا وكل منهما وقع بعد كلمة وَلا. السابع: يتضح من أمثلة التاء أن الحرف الذي قبلها ثلاثة أقسام: متحرك نحو: تَكادُ تَمَيَّزُ، ومن حرف المد: فَأَنْتَ عَنْهُ تَلَهَّى، فيجب إثبات صلة الهاء ومدها مدا مشبعا، وهذا معنى قوله (قبله الهاء وصّلا).

### Run 1 Finding(s)
{"id": "C-533-a-G1", "track": "C", "chunk": "c06", "run": "run1", "verse": 533, "half": "a", "item": "G1", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "G1 «تَخَيَّرُو» (half a) and G2 «نَ» (half b) have no w field", "proposed": "Set w: \"تَخَيَّرُونَ\" on both G1 (half a) and G2 (half b)", "evidence": "PDF p.86 (p086.png) v.533 splits «تَخَيَّرُو» at the end of half a and «نَ» at the start of half b in green ink.", "reasoning": "A single Qur'anic word is split across halves a and b of verse 533 without the joined word w field."}
### Run 2 Finding(s)
{"id": "C-533-a-G1", "track": "C", "chunk": "c06", "run": "run2", "verse": 533, "half": "a", "item": "G1", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "word=«تَخَيَّرُو», w=null", "proposed": "word=«تَخَيَّرُو», w=\"تَخَيَّرُونَ\"", "evidence": "PDF p.86 (v.533): «تَخَيَّرُو» at end of half a and «نَ» at start of half b form one green word split across halves.", "reasoning": "The word «تَخَيَّرُونَ» is split across 533a (G1) and 533b (G2), and w is missing on G1."}
