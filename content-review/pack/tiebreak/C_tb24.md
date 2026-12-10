# Tie-Break Pack `C_tb24` — Track C (12 disagreements)

PDF pages needed (batch-read all in Turn 1/2):
- `content-review/_ref/pages/p123.png`
- `content-review/_ref/pages/p124.png`
- `content-review/_ref/pages/p127.png`
- `content-review/_ref/pages/p129.png`
- `content-review/_ref/pages/p132.png`
- `content-review/_ref/pages/p133.png`
- `content-review/_ref/pages/p134.png`

## Case: key=`823:G2` (chunk `c09`, verse `823`, item `G2`)
- PDF Page Image: `content-review/_ref/pages/p123.png`
### Verse 823 (sec 50: سُورَةُ الإِسْرَاءِ, PDF p.123)
- `a`: وَفِي مَرْيَمٍ بِالعَكْسِ حَقٌّ شِفَاؤُهُ
- `b`: ⦃G2 «يَقُولُونَ» → الإسراء 17:42⦄ عَنْ دَارٍ وَفِي الثَّانِ نُزِّلَا
- `G2` [half `b`, 0:10]: «يَقُولُونَ» (word «يَقُولُونَ») | x: «كما يقولون»
  - Simple-clean precheck: q_len=1, q[0]=17:42 | sec_kind=surah`سورة الإسراء` | simple_exact=1 (first=(17, 42)), norm_hits=1 (first=(17, 42)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[17]
  - Mushaf `17:42` (الإسراء): قُل لَّوْ كَانَ مَعَهُۥٓ ءَالِهَةٌ كَمَا يَقُولُونَ إِذًا لَّٱبْتَغَوْا۟ إِلَىٰ ذِى ٱلْعَرْشِ سَبِيلًا
- **Wafi Compact** (`b822`, v.822-824, p.308): وقرأ ابن كثير وأبو عمرو وحمزة والكسائي: أَوَلا يَذْكُرُ الْإِنْسانُ في مريم بعكس التقييد السابق فيقرءون بفتح الذال والكاف مشددتين. وقرأ نافع وابن عامر وعاصم بسكون الذال وضم الكاف وتخفيفها. وقرأ حفص وابن كثير: قُلْ لَوْ كانَ مَعَهُ آلِهَةٌ كَما يَقُولُونَ بياء الغيب، فتكون قراءة غيرهما بتاء الخطاب. وقرأ عاصم وأهل سما وابن عامر: سُبْحانَهُ وَتَعالى عَمَّا يَقُولُونَ بياء الغيب، فتكون قراءة حمزة والكسائي بتاء الخطاب. والخلاصة: أن حفصا وابن كثير يقرءان بياء الغيب في الموضعين، وأن حمزة والكسائي يقرءان بتاء الخطاب في الموضعين، وأن نافعا وأبا عمرو وابن عامر وشعبة يقرءون بتاء الخطاب في الأول وياء الغيب في الثاني.

### Run 1 Finding(s)
*(none — run1 marked OK)*
### Run 2 Finding(s)
{"id": "C-823-b-G2", "track": "C", "chunk": "c09", "run": "run2", "verse": 823, "half": "b", "item": "G2", "category": "missing-places", "severity": "high", "confidence": 0.97, "current": "q: [\"17:42\"]", "proposed": "q: [\"17:42\", \"17:43\"]", "evidence": "نص البيتين 823b–824a: «يَقُولُونَ عَنْ دَارٍ وَفِي الثَّانِ نُزِّلَا / سَمَا كِفْلُهُ»؛ والوافي (b822، ص308): «كَمَا يَقُولُونَ [17:42]... سُبْحانَهُ وَتَعالى عَمَّا يَقُولُونَ [17:43]»", "reasoning": "نطاق «يَقُولُونَ» يتناول الموضعين 17:42 و17:43 («وفي الثاني»)، وسقط الموضع الثاني (17:43) من q."}

## Case: key=`827:G4` (chunk `c09`, verse `827`, item `G4`)
- PDF Page Image: `content-review/_ref/pages/p124.png`
### Verse 827 (sec 50: سُورَةُ الإِسْرَاءِ, PDF p.124)
- `a`: ⦃G0 «تُفَجِّرَ» → الإسراء 17:90⦄ فِي الأُولَى كَ:«تَقْتُلَ» ثَابِتٌ
- `b`: وَعَمَّ نَدىً ⦃G4 «كِسۡفًا» → الإسراء 17:92⦄ بِتَحْرِيكِهِ وِلَا
- `G4` [half `b`, 14:21]: «كِسۡفًا» (word «كِسۡفًا») | x: «علينا كسفا أو»
  - Simple-clean precheck: q_len=1, q[0]=17:92 | sec_kind=surah`سورة الإسراء` | simple_exact=1 (first=(17, 92)), norm_hits=1 (first=(17, 92)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[17]
  - Mushaf `17:92` (الإسراء): أَوْ تُسْقِطَ ٱلسَّمَآءَ كَمَا زَعَمْتَ عَلَيْنَا كِسَفًا أَوْ تَأْتِىَ بِٱللَّهِ وَٱلْمَلَٰٓئِكَةِ قَبِيلًا
- **Wafi Compact** (`b827`, v.827-828, p.309): قرأ الكوفيون: حَتَّى تَفْجُرَ لَنا. بفتح التاء وسكون الفاء وضم الجيم وتخفيفها على زنة تقتل، وقرأ غيرهما بضم التاء وفتح الفاء وكسر الجيم وتشديدها كما لفظ بها، والتقييد بالأولى للاحتراز عن الثانية فَتُفَجِّرَ الْأَنْهارَ فلا خلاف بين القراء في قراءتها بالتشديد. وقرأ نافع وابن عامر وعاصم: كَما زَعَمْتَ عَلَيْنا كِسَفًا بتحريك السين أي فتحها فتكون قراءة الباقين بإسكانها.

### Run 1 Finding(s)
*(none — run1 marked OK)*
### Run 2 Finding(s)
{"id": "C-827-b-G4", "track": "C", "chunk": "c09", "run": "run2", "verse": 827, "half": "b", "item": "G4", "category": "missing-places", "severity": "high", "confidence": 0.98, "current": "q: [\"17:92\"]", "proposed": "q: [\"17:92\", \"34:9\", \"26:187\", \"30:48\"]", "evidence": "نص البيتين 827b–828: «وَعَمَّ نَدىً كِسْفاً بِتَحْرِيكِهِ وِلَا / وَفِي سَبَأً حَفْصٌ مَعَ الشُّعَرَاءِ قُلْ / وَفِي الرُّومِ سَكِّنْ»؛ والوافي (b827، ص309): «عَلَيْنا كِسَفًا [17:92]... في سبأ [34:9]... في الشعراء [26:187]... في سورة الروم [30:48]»", "reasoning": "نطاق «كِسْفًا» هو الكلمة القرآنية الوحيدة للأبيات 827b–828 ويشمل المواضع الأربعة (17:92، 34:9، 26:187، 30:48)، وسقطت الثلاثة الأخيرة من q."}

## Case: key=`851:G3` (chunk `c10`, verse `851`, item `G3`)
- PDF Page Image: `content-review/_ref/pages/p127.png`
### Verse 851 (sec 51: سُورَةُ الكَهْفِ, PDF p.127)
- `a`: عَلَى حَقٍّ ⦃G2 «السَّدَّيۡنِ» → الكهف 18:93⦄، ⦃G3 «سَدࣰّا» → الكهف 18:94⦄ صِحَابُ حَقْـ
- `b`: ـقٍ الضَّمُّ مَفْتُوحٌ وَيَاسِينَ شِدْ عُلَى
- `G3` [half `a`, 26:32]: «سَدࣰّا» (word «سَدࣰّا») | x: «وبينهم سدا»
  - Simple-clean precheck: q_len=1, q[0]=18:94 | sec_kind=surah`سورة الكهف` | simple_exact=1 (first=(18, 94)), norm_hits=1 (first=(18, 94)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[18]
  - Mushaf `18:94` (الكهف): قَالُوا۟ يَٰذَا ٱلْقَرْنَيْنِ إِنَّ يَأْجُوجَ وَمَأْجُوجَ مُفْسِدُونَ فِى ٱلْأَرْضِ فَهَلْ نَجْعَلُ لَكَ خَرْجًا عَلَىٰٓ أَن تَجْعَلَ بَيْنَنَا وَبَيْنَهُمْ سَدًّا
- **Wafi Compact** (`b851`, v.851, p.314): قرأ حفص وابن كثير وأبو عمرو: بَيْنَ السَّدَّيْنِ. بفتح ضم السين. وقرأ ابن كثير وأبو عمرو وحفص وحمزة والكسائي: وَبَيْنَهُمْ سَدًّا هنا. بفتح ضم السين. وقرأ حفص وحمزة والكسائي: وَجَعَلْنا مِنْ بَيْنِ أَيْدِيهِمْ سَدًّا وَمِنْ خَلْفِهِمْ سَدًّا في يس بفتح ضم السين، وقرأ المسكوت عنهم في كل ترجمة بضم السين.

### Run 1 Finding(s)
{"id": "C-851-a-G3", "track": "C", "chunk": "c10", "run": "run1", "verse": 851, "half": "a", "item": "G3", "category": "missing-places", "severity": "high", "confidence": 0.95, "current": "q=[\"18:94\"] (no note)", "proposed": "q=[\"18:94\", \"36:9\"], note=\"هنا وفي يس\"", "evidence": "Verse 851b: «وَيَاسِينَ شِدْ عُلَى»; Wafi b851 (p.314): «وَبَيْنَهُمْ سَدًّا هنا ... وَجَعَلْنا مِنْ بَيْنِ أَيْدِيهِمْ سَدًّا وَمِنْ خَلْفِهِمْ سَدًّا في يس»; Mushaf 18:94 and 36:9 «وَمِنْ خَلْفِهِمْ سَدًّا».", "reasoning": "Verse 851b includes both occurrences of «سَدًّا» in Ya-Sin 36:9 in addition to 18:94, but q only lists 18:94."}
### Run 2 Finding(s)
*(none — run2 marked OK)*

## Case: key=`852:G0` (chunk `c10`, verse `852`, item `G0`)
- PDF Page Image: `content-review/_ref/pages/p127.png`
### Verse 852 (sec 51: سُورَةُ الكَهْفِ, PDF p.127)
- `a`: وَ⦃G0 «يَاجُوجَ مَاجُوجَ» → الكهف 18:94⦄ اهْمِزِ الكُلَّ نَاصِراً
- `b`: وَفِي ⦃G2 «يَفۡقَهُونَ» → الكهف 18:93⦄ الضَّمُّ وَالكَسْرُ شُكِّلَا
- `G0` [half `a`, 2:19]: «يَاجُوجَ مَاجُوجَ» (word «وَيَاجُوجَ مَاجُوجَ») | x: «إن يأجوج ومأجوج مفسدون»
  - Simple-clean precheck: q_len=1, q[0]=18:94 | sec_kind=surah`سورة الكهف` | simple_exact=1 (first=(18, 94)), norm_hits=1 (first=(18, 94)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[18]
  - Mushaf `18:94` (الكهف): قَالُوا۟ يَٰذَا ٱلْقَرْنَيْنِ إِنَّ يَأْجُوجَ وَمَأْجُوجَ مُفْسِدُونَ فِى ٱلْأَرْضِ فَهَلْ نَجْعَلُ لَكَ خَرْجًا عَلَىٰٓ أَن تَجْعَلَ بَيْنَنَا وَبَيْنَهُمْ سَدًّا
- **Wafi Compact** (`b852`, v.852, p.314): قرأ عاصم: إِنَّ يَأْجُوجَ وَمَأْجُوجَ هنا، حَتَّى إِذا فُتِحَتْ يَأْجُوجُ وَمَأْجُوجُ في الأنبياء بهمزة ساكنة في المواضع الأربعة، وقرأ غيره بإبدال الهمزة ألفا فيما ذكر. وقرأ حمزة والكسائي: لا يكادون يفقهون بضم الياء وكسر القاف، وقرأ غيرهما بفتح الياء والقاف.

### Run 1 Finding(s)
{"id": "C-852-a-G0", "track": "C", "chunk": "c10", "run": "run1", "verse": 852, "half": "a", "item": "G0", "category": "missing-places", "severity": "high", "confidence": 0.95, "current": "q=[\"18:94\"] (no note)", "proposed": "q=[\"18:94\", \"21:96\"], note=\"الكل (هنا وفي الأنبياء)\"", "evidence": "Verse 852a: «اهْمِزِ الكُلَّ»; Wafi b852 (p.314): «قرأ عاصم: إِنَّ يَأْجُوجَ وَمَأْجُوجَ هنا، حَتَّى إِذا فُتِحَتْ يَأْجُوجُ وَمَأْجُوجُ في الأنبياء بهمزة ساكنة في المواضع الأربعة»; Mushaf 18:94 and 21:96 «حَتَّىٰٓ إِذَا فُتِحَتْ يَأْجُوجُ وَمَأْجُوجُ».", "reasoning": "The poem specifies «الكُلَّ» covering both al-Kahf 18:94 and al-Anbiya 21:96, but q omits 21:96."}
### Run 2 Finding(s)
{"id": "C-852-a-G0", "track": "C", "chunk": "c10", "run": "run2", "verse": 852, "half": "a", "item": "G0", "category": "missing-places", "severity": "high", "confidence": 0.95, "current": "q: [\"18:94\"], note: none", "proposed": "q: [\"18:94\", \"21:96\"], note: \"حيث وقع\"", "evidence": "Verse 852a explicitly states «وَيَاجُوجَ مَاجُوجَ اهْمِزِ الكُلَّ نَاصِراً»; Wafi (b852, p.314): «إِنَّ يَأْجُوجَ وَمَأْجُوجَ هنا، حَتَّى إِذا فُتِحَتْ يَأْجُوجُ وَمَأْجُوجُ في الأنبياء بهمزة ساكنة في المواضع الأربعة»; Mushaf 18:94 and 21:96 are the only two ayahs containing يأجوج ومأجوج.", "reasoning": "The ruling «اهْمِزِ الكُلَّ» covers every occurrence in the Qur'an (18:94 and 21:96), but q omits 21:96 and has no note."}

## Case: key=`855:G3` (chunk `c10`, verse `855`, item `G3`)
- PDF Page Image: `content-review/_ref/pages/p127.png`
### Verse 855 (sec 51: سُورَةُ الكَهْفِ, PDF p.127)
- `a`: كَمَا حَقُّهُ ضَمَّاهُ، وَاهْمِزْ مُسَكِّناً
- `b`: لَدَى ⦃G2 «رَدۡمًا» → الكهف 18:95⦄ ⦃G3 «ٱءۡتُونِ» → الكهف 18:96⦄ى وَقَبْلُ اكْسِرِ الوِلَا
- `G3` [half `b`, 14:22]: «ٱءۡتُونِ» (word «ٱءۡتُونِى») | x: «آتوني زبر»
  - Simple-clean precheck: q_len=1, q[0]=18:96 | sec_kind=surah`سورة الكهف` | simple_exact=1 (first=(18, 96)), norm_hits=1 (first=(18, 96)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[18]
  - Mushaf `18:96` (الكهف): ءَاتُونِى زُبَرَ ٱلْحَدِيدِ حَتَّىٰٓ إِذَا سَاوَىٰ بَيْنَ ٱلصَّدَفَيْنِ قَالَ ٱنفُخُوا۟ حَتَّىٰٓ إِذَا جَعَلَهُۥ نَارًا قَالَ ءَاتُونِىٓ أُفْرِغْ عَلَيْهِ قِطْرًا
- **Wafi Compact** (`b854`, v.854-857, p.315): فتكون قراءة الباقين بإدغام النون الأولى في الثانية، فيصير النطق بنون واحدة مشددة مكسورة وسكن الرواة الناقلون عن شعبة الدال مع ضم الصاد في قوله تعالى: حَتَّى إِذا ساوى بَيْنَ الصَّدَفَيْنِ وقرأ ابن عامر وأبو عمرو وابن كثير بضم الصاد والدال فتكون قراءة الباقين بفتحهما. وقرأ شعبة: ردم أتوني بهمزة ساكنة وكسر الحرف الواقع قبل آتُونِي الموالي وهو تنوين رَدْمًا لالتقاء الساكنين وهذا كله في حال وصل آتُونِي ب رَدْمًا.

### Run 1 Finding(s)
{"id": "C-855-b-G3", "track": "C", "chunk": "c10", "run": "run1", "verse": 855, "half": "b", "item": "G3", "category": "span-extent", "severity": "medium", "confidence": 0.98, "current": "[14:22] «ٱءۡتُونِ» inside word «ٱءۡتُونِى»", "proposed": "[14:23] «ٱءۡتُونِى»", "evidence": "PDF p.127 (v.855b) prints the entire word «اْءْتُونِي» including the final ياء in green ink; Wafi b854 (p.315): «آتُونِي».", "reasoning": "The span truncates mid-word before the trailing «ى», whereas the green ink on PDF p.127 covers the full word."}
### Run 2 Finding(s)
{"id": "C-855-b-G3", "track": "C", "chunk": "c10", "run": "run2", "verse": 855, "half": "b", "item": "G3", "category": "span-extent", "severity": "medium", "confidence": 0.98, "current": "«ٱءۡتُونِ» (offset 14:22, leaving «ى» unspanned)", "proposed": "«ٱءۡتُونِى» (offset 14:23)", "evidence": "PDF p127.png v.855b shows the entire word «ٱءْتُونِي» including the final «ي» in green ink.", "reasoning": "The green span was truncated before the final «ى» of the word."}

## Case: key=`867:G0` (chunk `c10`, verse `867`, item `G0`)
- PDF Page Image: `content-review/_ref/pages/p129.png`
### Verse 867 (sec 52: سُورَةُ مَرْيَمَ, PDF p.129)
- `a`: وَ⦃G0 «وُلۡدًا» → مريم 19:77 (+1: 43:81) · مواضع مريم، وفي الزخرف⦄ بِهَا وَالزُّخْرُفِ اضْمُمْ وَسَكِّنَنْ
- `b`: شِفَاءً وَفِي نُوحٍ شَفَا حَقُّهُ وَلَا
- `G0` [half `a`, 2:9]: «وُلۡدًا» (word «وَوُلۡدًا») | x: «لأوتين مالا وولدا» | note: «مواضع مريم، وفي الزخرف»
  - Simple-clean precheck: q_len=2, q[0]=19:77 | sec_kind=surah`سورة مريم` | simple_exact=1 (first=(19, 77)), norm_hits=1 (first=(19, 77)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[19]
  - Mushaf `19:77` (مريم): أَفَرَءَيْتَ ٱلَّذِى كَفَرَ بِـَٔايَٰتِنَا وَقَالَ لَأُوتَيَنَّ مَالًا وَوَلَدًا
  - Mushaf `43:81` (الزخرف): قُلْ إِن كَانَ لِلرَّحْمَٰنِ وَلَدٌ فَأَنَا۠ أَوَّلُ ٱلْعَٰبِدِينَ
- **Wafi Compact** (`b867`, v.867, p.318): قرأ حمزة والكسائي لفظ وولدا جميع ما في هذه السورة بضم الواو وسكون اللام وهو في أربعة مواضع: لَأُوتَيَنَّ مالًا وَوَلَدًا، وَقالُوا اتَّخَذَ الرَّحْمنُ وَلَدًا، أَنْ دَعَوْا لِلرَّحْمنِ وَلَدًا، وَما يَنْبَغِي لِلرَّحْمنِ أَنْ يَتَّخِذَ وَلَدًا. وقرأ كذلك: قل إن كان للرّحمن ولدا فأنا أوّل العابدين في الزخرف. بضم الواو وسكون اللام وقرأ الباقون في المواضع الخمسة بفتح الواو واللام. وقرأ ابن كثير وأبو عمرو وحمزة والكسائي: وَاتَّبَعُوا مَنْ لَمْ يَزِدْهُ مالُهُ وَوَلَدُهُ في سورة نوح، بضم الواو وسكون اللام وقرأ غيرهم بفتحهما.

### Run 1 Finding(s)
{"id": "C-867-a-G0", "track": "C", "chunk": "c10", "run": "run1", "verse": 867, "half": "a", "item": "G0", "category": "missing-places", "severity": "high", "confidence": 0.95, "current": "q=[\"19:77\", \"43:81\"], note=\"مواضع مريم، وفي الزخرف\"", "proposed": "q=[\"19:77\", \"19:88\", \"19:91\", \"19:92\", \"43:81\", \"71:21\"], note=\"مواضع مريم الأربعة، وفي الزخرف، وفي نوح\"", "evidence": "Verse 867a–b: «وَوُلْدًا بِهَا وَالزُّخْرُفِ اضْمُمْ وَسَكِّنَنْ / شِفَاءً وَفِي نُوحٍ شَفَا حَقُّهُ وَلَا»; Wafi b867 (p.318) lists all four places in Maryam (19:77, 19:88, 19:91, 19:92), 43:81 in az-Zukhruf, and 71:21 («مالُهُ وَوَلَدُهُ») in Nuh.", "reasoning": "The note itself states «مواضع مريم» (4 occurrences), plus 867b extends the word to Nuh 71:21, but q only lists 19:77 and 43:81."}
### Run 2 Finding(s)
{"id": "C-867-a-G0", "track": "C", "chunk": "c10", "run": "run2", "verse": 867, "half": "a", "item": "G0", "category": "missing-places", "severity": "high", "confidence": 0.98, "current": "q: [\"19:77\", \"43:81\"], note: \"مواضع مريم، وفي الزخرف\"", "proposed": "q: [\"19:77\", \"19:88\", \"19:91\", \"19:92\", \"43:81\"]", "evidence": "Verse 867a «وَوُلْدًا بِهَا وَالزُّخْرُفِ»; Wafi (b867, p.318): «لفظ وولدا جميع ما في هذه السورة... وهو في أربعة مواضع: لَأُوتَيَنَّ مالًا وَوَلَدًا [19:77]، وَقالُوا اتَّخَذَ الرَّحْمنُ وَلَدًا [19:88]، أَنْ دَعَوْا لِلرَّحْمنِ وَلَدًا [19:91]، وَما يَنْبَغِي لِلرَّحْمنِ أَنْ يَتَّخِذَ وَلَدًا [19:92]. وقرأ كذلك: قل إن كان للرّحمن ولدا... في الزخرف [43:81]».", "reasoning": "The note itself acknowledges «مواضع مريم», yet q omits three of the four Maryam places (19:88, 19:91, 19:92)."}

## Case: key=`868:G3` (chunk `c10`, verse `868`, item `G3`)
- PDF Page Image: `content-review/_ref/pages/p129.png`
### Verse 868 (sec 52: سُورَةُ مَرْيَمَ, PDF p.129)
- `a`: وَفِيهَا وَفِي الشُّورَى ⦃G0 «يَكَادُ» → مريم 19:90 (+1: 42:5) · هنا وفي الشورى⦄ أَتَى رِضاً
- `b`: وَطَا ⦃G3 «يَتَفَطَّرۡنَ» → مريم 19:90⦄ اكْسِرُوا غَيْرَ أَثْقَلاَ
- `G3` [half `b`, 6:19]: «يَتَفَطَّرۡنَ» (word «يَتَفَطَّرۡنَ») | x: «السماوات يتفطرن منه»
  - Simple-clean precheck: q_len=1, q[0]=19:90 | sec_kind=surah`سورة مريم` | simple_exact=1 (first=(19, 90)), norm_hits=1 (first=(19, 90)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[19]
  - Mushaf `19:90` (مريم): تَكَادُ ٱلسَّمَٰوَٰتُ يَتَفَطَّرْنَ مِنْهُ وَتَنشَقُّ ٱلْأَرْضُ وَتَخِرُّ ٱلْجِبَالُ هَدًّا
- **Wafi Compact** (`b868`, v.868-869, p.318): قرأ نافع والكسائي: يكاد السماوات. هنا وفي الشورى بياء التذكير كما لفظ به، فتكون قراءة غيرهما بتاء التأنيث في السورتين. وقرأ أبو عمرو وحمزة وشعبة وابن عامر: ينفطرن منه هنا بكسر الطاء مخففة وبالنون الساكنة في موضع التاء المفتوحة، وقرأ كذلك في موضع الشورى أبو عمرو وشعبة، فتكون قراءة المسكوت عنهم في السورتين بتاء مفتوحة في مكان النون الساكنة وفتح الطاء مثقلة.

### Run 1 Finding(s)
{"id": "C-868-b-G3", "track": "C", "chunk": "c10", "run": "run1", "verse": 868, "half": "b", "item": "G3", "category": "missing-places", "severity": "high", "confidence": 0.95, "current": "q=[\"19:90\"] (no note)", "proposed": "q=[\"19:90\", \"42:5\"], note=\"هنا وفي الشورى\"", "evidence": "Verses 868b–869b: «وَطَا يَتَفَطَّرْنَ اكْسِرُوا غَيْرَ أَثْقَلَا / ... وَفِي الشُّورَى حَلَا صَفْوُهُ وِلَا»; Wafi b868 (p.318): «ينفطرن منه هنا ... وقرأ كذلك في موضع الشورى أبو عمرو وشعبة»; Mushaf 19:90 and 42:5 «يَتَفَطَّرْنَ مِن فَوْقِهِنَّ».", "reasoning": "The «يَتَفَطَّرۡنَ» ruling covers both Maryam 19:90 and ash-Shura 42:5, but q omits 42:5."}
### Run 2 Finding(s)
*(none — run2 marked OK)*

## Case: key=`886:G3` (chunk `c10`, verse `886`, item `G3`)
- PDF Page Image: `content-review/_ref/pages/p132.png`
### Verse 886 (sec 53: سُورَةُ طَاهَا, PDF p.132)
- `a`: وَ⦃G0 «ذِكۡرِي» → طه 20:14 (+1: 20:42) · ياء إضافة، معا⦄ مَعاً ⦃G1 «إِنِّى» → طه 20:10 (+1: 20:12) · ياء إضافة، معا⦄ مَعاً ⦃G2 «لِى» → طه 20:18 · ياء إضافة، معا⦄ مَعاً ⦃G3 «حَشَرۡ» → طه 20:125⦄
- `b`: ⦃G4 «تَنِي» → طه 20:42⦄، ⦃G5 «عَيۡنِ» → طه 20:39 · ياء إضافة⦄، ⦃G6 «نَفۡسِي» → طه 20:41 · ياء إضافة⦄، ⦃G7 «إِنَّنِي» → طه 20:14 · ياء إضافة⦄، ⦃G8 «رَأۡسِيَ» → طه 20:94⦄ انْجَلَى
- `G3` [half `a`, 39:45]: «حَشَرۡ» (word «حَشَرۡ») | x: «لم حشرتني أعمى»
  - Simple-clean precheck: q_len=1, q[0]=20:125 | sec_kind=surah`سورة طاها` | simple_exact=1 (first=(20, 125)), norm_hits=1 (first=(20, 125)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[20]
  - Mushaf `20:125` (طه): قَالَ رَبِّ لِمَ حَشَرْتَنِىٓ أَعْمَىٰ وَقَدْ كُنتُ بَصِيرًا
- **Wafi Compact** (`b885`, v.885-886, p.322): وَأَقِمِ الصَّلاةَ لِذِكْرِي (١٤) إِنَّ السَّاعَةَ، وَلا تَنِيا فِي ذِكْرِي (٤٢) اذْهَبا، إِنِّي آنَسْتُ نارًا*، إِنِّي أَنَا رَبُّكَ، وَلِيَ فِيها مَآرِبُ ، وَيَسِّرْ لِي أَمْرِي، حَشَرْتَنِي أَعْمى، وَلِتُصْنَعَ عَلى عَيْنِي (٣٩) إِذْ، وَاصْطَنَعْتُكَ لِنَفْسِي (٤١) اذْهَبْ، إِنَّنِي أَنَا اللَّهُ، وَلا بِرَأْسِي إِنِّي خَشِيتُ.

### Run 1 Finding(s)
*(none — run1 marked OK)*
### Run 2 Finding(s)
{"id": "C-886-a-G3", "track": "C", "chunk": "c10", "run": "run2", "verse": 886, "half": "a", "item": "G3", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "G3 («حَشَرۡ») and G4 («تَنِي») lack joined word w", "proposed": "Set w: \"حَشَرۡتَنِي\" on both G3 and G4", "evidence": "PDF p132.png v.886a-b splits the word «حَشَرْتَنِي» across halves as «حَشَرْ / تَنِي،»; Wafi (b885, p.322) cites it as «حَشَرْتَنِي أَعْمى» (Taha 20:125).", "reasoning": "Because w is missing, the two halves of «حَشَرْتَنِي» were treated as separate words, causing G4 («تَنِي») to be misattributed to 20:42."}

## Case: key=`886:G4` (chunk `c10`, verse `886`, item `G4`)
- PDF Page Image: `content-review/_ref/pages/p132.png`
### Verse 886 (sec 53: سُورَةُ طَاهَا, PDF p.132)
- `a`: وَ⦃G0 «ذِكۡرِي» → طه 20:14 (+1: 20:42) · ياء إضافة، معا⦄ مَعاً ⦃G1 «إِنِّى» → طه 20:10 (+1: 20:12) · ياء إضافة، معا⦄ مَعاً ⦃G2 «لِى» → طه 20:18 · ياء إضافة، معا⦄ مَعاً ⦃G3 «حَشَرۡ» → طه 20:125⦄
- `b`: ⦃G4 «تَنِي» → طه 20:42⦄، ⦃G5 «عَيۡنِ» → طه 20:39 · ياء إضافة⦄، ⦃G6 «نَفۡسِي» → طه 20:41 · ياء إضافة⦄، ⦃G7 «إِنَّنِي» → طه 20:14 · ياء إضافة⦄، ⦃G8 «رَأۡسِيَ» → طه 20:94⦄ انْجَلَى
- `G4` [half `b`, 0:5]: «تَنِي» (word «تَنِي،») | x: «ولا تنيا في»
  - Simple-clean precheck: q_len=1, q[0]=20:42 | sec_kind=surah`سورة طاها` | simple_exact=1 (first=(20, 42)), norm_hits=1 (first=(20, 42)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[20]
  - Mushaf `20:42` (طه): ٱذْهَبْ أَنتَ وَأَخُوكَ بِـَٔايَٰتِى وَلَا تَنِيَا فِى ذِكْرِى
- **Wafi Compact** (`b885`, v.885-886, p.322): وَأَقِمِ الصَّلاةَ لِذِكْرِي (١٤) إِنَّ السَّاعَةَ، وَلا تَنِيا فِي ذِكْرِي (٤٢) اذْهَبا، إِنِّي آنَسْتُ نارًا*، إِنِّي أَنَا رَبُّكَ، وَلِيَ فِيها مَآرِبُ ، وَيَسِّرْ لِي أَمْرِي، حَشَرْتَنِي أَعْمى، وَلِتُصْنَعَ عَلى عَيْنِي (٣٩) إِذْ، وَاصْطَنَعْتُكَ لِنَفْسِي (٤١) اذْهَبْ، إِنَّنِي أَنَا اللَّهُ، وَلا بِرَأْسِي إِنِّي خَشِيتُ.

### Run 1 Finding(s)
*(none — run1 marked OK)*
### Run 2 Finding(s)
{"id": "C-886-b-G4", "track": "C", "chunk": "c10", "run": "run2", "verse": 886, "half": "b", "item": "G4", "category": "wrong-ayah", "severity": "high", "confidence": 0.99, "current": "q: [\"20:42\"] (x: «ولا تنيا في»)", "proposed": "q: [\"20:125\"]", "evidence": "Wafi (b885, p.322) lists the yāʾāt al-iḍāfah of Taha in order: «...وَيَسِّرْ لِي أَمْرِي، حَشَرْتَنِي أَعْمى [20:125]، وَلِتُصْنَعَ عَلى عَيْنِي...»; Mushaf 20:42 («وَلَا تَنِيَا فِى ذِكْرِى») has no yāʾ al-iḍāfah, whereas 20:125 reads «قَالَ رَبِّ لِمَ حَشَرْتَنِىٓ أَعْمَىٰ».", "reasoning": "«تَنِي» in 886b is the second half of «حَشَرْتَنِي» (20:125) split across halves from «حَشَرْ» (G3), not «تَنِيَا» in 20:42."}

## Case: key=`891:G1` (chunk `c10`, verse `891`, item `G1`)
- PDF Page Image: `content-review/_ref/pages/p133.png`
### Verse 891 (sec 54: سُورَةُ الأَنْبِيَاءِ, PDF p.133)
- `a`: وَسَكَّنَ بَيْنَ الكَسْرِ وَالقَصْرِ صُحْبَةٌ
- `b`: ⦃G1 «وَحِرۡمٌ» → الأنبياء 21:95⦄، وَ⦃G2 «نُـۨجِي» → الأنبياء 21:88⦄ احْذِفْ وَثَقِّلْ كَذِي صِلَا
- `G1` [half `b`, 0:8]: «وَحِرۡمٌ» (word «وَحِرۡمٌ،») | x: «وحرام على»
  - Simple-clean precheck: q_len=1, q[0]=21:95 | sec_kind=surah`سورة الأنبياء` | simple_exact=1 (first=(21, 95)), norm_hits=1 (first=(21, 95)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[21]
  - Mushaf `21:95` (الأنبياء): وَحَرَٰمٌ عَلَىٰ قَرْيَةٍ أَهْلَكْنَٰهَآ أَنَّهُمْ لَا يَرْجِعُونَ
- **Wafi Compact** (`b891`, v.891, p.323): قرأ شعبة وحمزة والكسائي: وحرم على قرية بسكون الراء بين كسر الحاء وقصر الراء أي: حذف الألف بعدها، وقرأ الباقون بفتح الراء بين فتح الحاء ومد الراء أي: ثبوت الألف بعدها، وبالعبارة الموجزة الواضحة قرأ صحبة وحرم بكسر الحاء وسكون الراء وحذف الألف بعدها، وقرأ الباقون بفتح الحاء والراء وألف بعدها. وقرأ ابن عامر وشعبة: وكذلك نجّي المؤمنين بحذف النون الثانية الساكنة وتشديد الجيم، وقرأ غيرهما بإثبات النون وتخفيف الجيم.

### Run 1 Finding(s)
{"id": "C-891-b-G1", "track": "C", "chunk": "c10", "run": "run1", "verse": 891, "half": "b", "item": "G1", "category": "span-extent", "severity": "medium", "confidence": 0.85, "current": "[0:8] «وَحِرۡمٌ»", "proposed": "[2:8] «حِرۡمٌ»", "evidence": "PDF p.133 (v.891b) prints initial «وَ» in black ink and «حِرْمٌ» in green ink, matching «وَنُـۨجِي» immediately after it where «وَ» is black and «نُـۨجِي» is green.", "reasoning": "The green span starts at index 0 and captures the black conjunction «وَ» instead of starting at «حِرۡمٌ»."}
### Run 2 Finding(s)
*(none — run2 marked OK)*

## Case: key=`897:G2` (chunk `c10`, verse `897`, item `G2`)
- PDF Page Image: `content-review/_ref/pages/p134.png`
### Verse 897 (sec 55: سُورَةُ الحَجِّ, PDF p.134)
- `a`: ⦃G0 «فَتَخۡطَفُهُ» → الحج 22:31⦄ عَنْ نَافِعٍ مِثْلُهُ، وَقُلْ
- `b`: مَعاً ⦃G2 «مَنسِكً» → الحج 22:34⦄ا فِي السِّينِ بِالكَسْرِ شُلْشُلَا
- `G2` [half `b`, 6:13]: «مَنسِكً» (word «مَنسِكًا») | x: «جعلنا منسكا ليذكروا»
  - Simple-clean precheck: q_len=1, q[0]=22:34 | sec_kind=surah`سورة الحج` | simple_exact=1 (first=(22, 34)), norm_hits=1 (first=(22, 34)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[22]
  - Mushaf `22:34` (الحج): وَلِكُلِّ أُمَّةٍ جَعَلْنَا مَنسَكًا لِّيَذْكُرُوا۟ ٱسْمَ ٱللَّهِ عَلَىٰ مَا رَزَقَهُم مِّنۢ بَهِيمَةِ ٱلْأَنْعَٰمِ فَإِلَٰهُكُمْ إِلَٰهٌ وَٰحِدٌ فَلَهُۥٓ أَسْلِمُوا۟ وَبَشِّرِ ٱلْمُخْبِتِينَ
- **Wafi Compact** (`b895`, v.895-897, p.324): وقرأ نافع: فَتَخْطَفُهُ بفتح الخاء وتشديد الطاء، كقراءة شعبة في وَلْيُوفُوا بالفتح والتشديد، وقرأ غيره بسكون الخاء وتخفيف الطاء. وقرأ حمزة والكسائي: جَعَلْنا مَنْسَكًا لِيَذْكُرُوا، جَعَلْنا مَنْسَكًا هُمْ ناسِكُوهُ بكسر السين في الموضعين وقرأ غيرهما بفتح السين فيهما.

### Run 1 Finding(s)
{"id": "C-897-b-G2", "track": "C", "chunk": "c10", "run": "run1", "verse": 897, "half": "b", "item": "G2", "category": "span-extent", "severity": "medium", "confidence": 0.98, "current": "[6:13] «مَنسِكً» inside word «مَنسِكًا»", "proposed": "[6:14] «مَنسِكًا»", "evidence": "PDF p.134 (v.897b) prints the complete word «مَنْسِكًا» including final ألف in green ink.", "reasoning": "The green span ends one character early at «مَنسِكً», cutting off the trailing alif «ا»."}
{"id": "C-897-b-G2-2", "track": "C", "chunk": "c10", "run": "run1", "verse": 897, "half": "b", "item": "G2", "category": "missing-places", "severity": "high", "confidence": 0.95, "current": "q=[\"22:34\"] (no note)", "proposed": "q=[\"22:34\", \"22:67\"], note=\"معا (الموضعان)\"", "evidence": "Verse 897b: «مَعاً مَنسِكًا»; Wafi b895 (p.324): «جَعَلْنا مَنْسَكًا لِيَذْكُرُوا، جَعَلْنا مَنْسَكًا هُمْ ناسِكُوهُ بكسر السين في الموضعين»; Mushaf 22:34 and 22:67 «لِّكُلِّ أُمَّةٍ جَعَلْنَا مَنسَكًا هُمْ نَاسِكُوهُ».", "reasoning": "Verse 897b says «مَعاً» for both places of «مَنْسَكًا» in al-Hajj (22:34 and 22:67), but q omits 22:67."}
### Run 2 Finding(s)
{"id": "C-897-b-G2-extent", "track": "C", "chunk": "c10", "run": "run2", "verse": 897, "half": "b", "item": "G2", "category": "span-extent", "severity": "medium", "confidence": 0.98, "current": "«مَنسِكً» (offset 6:13, leaving «ا» unspanned)", "proposed": "«مَنسِكًا» (offset 6:14)", "evidence": "PDF p134.png v.897b shows the entire word «مَنسِكًا» including the final alif in green ink.", "reasoning": "The green span was truncated before the final «ا» of the word."}
{"id": "C-897-b-G2-places", "track": "C", "chunk": "c10", "run": "run2", "verse": 897, "half": "b", "item": "G2", "category": "missing-places", "severity": "high", "confidence": 0.98, "current": "q: [\"22:34\"], note: none", "proposed": "q: [\"22:34\", \"22:67\"], note: \"معا\"", "evidence": "Verse 897b explicitly says «مَعاً مَنسِكًا»; Wafi (b895, p.324): «جَعَلْنا مَنْسَكًا لِيَذْكُرُوا [22:34]، جَعَلْنا مَنْسَكًا هُمْ ناسِكُوهُ [22:67] بكسر السين في الموضعين»; Mushaf 22:67: «لِّكُلِّ أُمَّةٍ جَعَلْنَا مَنسَكًا هُمْ نَاسِكُوهُ».", "reasoning": "The poem explicitly says «مَعاً» for both occurrences of «مَنسِكًا» in Al-Hajj, but q omits 22:67."}

## Case: key=`899:G2` (chunk `c10`, verse `899`, item `G2`)
- PDF Page Image: `content-review/_ref/pages/p134.png`
### Verse 899 (sec 55: سُورَةُ الحَجِّ, PDF p.134)
- `a`: نَعَمْ حَفِظُوا، وَالفَتْحُ فِي تَا ⦃G2 «يُقَٰتِلُو» → الحج 22:39⦄
- `b`: ⦃G3 «نَ» → الحج 22:39⦄ عَمَّ عُلاَهُۥ، ⦃G6 «هُدِّمَتۡ» → الحج 22:40⦄ خَفَّ إِذْ دَلَا
- `G2` [half `a`, 36:46]: «يُقَٰتِلُو» (word «يُقَٰتِلُو») | x: «للذين يقاتلون بأنهم»
  - Simple-clean precheck: q_len=1, q[0]=22:39 | sec_kind=surah`سورة الحج` | simple_exact=1 (first=(22, 39)), norm_hits=1 (first=(22, 39)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[22]
  - Mushaf `22:39` (الحج): أُذِنَ لِلَّذِينَ يُقَٰتَلُونَ بِأَنَّهُمْ ظُلِمُوا۟ وَإِنَّ ٱللَّهَ عَلَىٰ نَصْرِهِمْ لَقَدِيرٌ
- **Wafi Compact** (`b898`, v.898-899, p.325): وقرأ نافع وعاصم وأبو عمرو: أُذِنَ لِلَّذِينَ بضم الهمزة فتكون قراءة غيرهم بفتحها. وقرأ ابن عامر ونافع وحفص: يُقاتَلُونَ بفتح التاء، وقرأ غيرهم بكسرها. وقرأ نافع وابن كثير: لَهُدِّمَتْ بتخفيف الدال، وقرأ غيرهم بتشديدها.

### Run 1 Finding(s)
{"id": "C-899-a-G2", "track": "C", "chunk": "c10", "run": "run1", "verse": 899, "half": "a", "item": "G2", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "G2 («يُقَٰتِلُو») and G3 («نَ») have no w field", "proposed": "Set w=\"يُقَٰتِلُونَ\" on both G2 (half a) and G3 (half b)", "evidence": "Verse 899 splits the word «يُقَٰتِلُونَ» across half a (G2 «يُقَٰتِلُو») and half b (G3 «نَ»); compare split words in 896 (G1/G2) and 901 (G0/G1) which have w set.", "reasoning": "Joined word w is missing on a green Qur'anic word split across the two halves."}
### Run 2 Finding(s)
{"id": "C-899-a-G2", "track": "C", "chunk": "c10", "run": "run2", "verse": 899, "half": "a", "item": "G2", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "G2 («يُقَٰتِلُو») and G3 («نَ») lack joined word w", "proposed": "Set w: \"يُقَٰتِلُونَ\" on both G2 and G3", "evidence": "PDF p134.png v.899a-b splits «يُقَاتِلُو / نَ» across the two halves (compare v.896, v.901, v.906, v.922, v.929 where split words carry w).", "reasoning": "The split Qur'anic word across halves lacks the joined word attribute w."}
