# Tie-Break Pack `C_tb26` — Track C (11 disagreements)

PDF pages needed (batch-read all in Turn 1/2):
- `content-review/_ref/pages/p142.png`
- `content-review/_ref/pages/p143.png`
- `content-review/_ref/pages/p144.png`
- `content-review/_ref/pages/p145.png`
- `content-review/_ref/pages/p146.png`
- `content-review/_ref/pages/p157.png`

## Case: key=`1040:G6` (chunk `c11`, verse `1040`, item `G6`)
- PDF Page Image: `content-review/_ref/pages/p157.png`
### Verse 1040 (sec 73: وَمِنْ سُورَةِ مُحَمَّدٍ ﷺ إِلَى الرَّحْمَٰنِ, PDF p.157)
- `a`: وَ⦃G0 «أَسۡرَارَهُمۡ» → محمد 47:26⦄ فَاكْسِرْ صِحَاباً، وَ⦃G2 «يَبۡلُوَنۡـ» → محمد 47:31⦄
- `b`: ـ⦃G3 «نَكُمۡ» → محمد 47:31⦄، ⦃G4 «يَعۡلَمَ» → محمد 47:31⦄ اليَا صِ⦃G6 «فْ» → محمد 47:31⦄ ⦃G7 «وَيَبۡلُوَاْ» → محمد 47:31⦄ وَاقْبَلَا.
- `G6` [half `b`, 26:28]: «فْ» (word «صِفْ») | x: «ونبلو أخباركم»
  - Simple-clean precheck: q_len=1, q[0]=47:31 | sec_kind=surah`ومن سورة محمد ﷺ إلى الرحمن` | simple_exact=1 (first=(47, 31)), norm_hits=1 (first=(47, 31)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[47]
  - Mushaf `47:31` (محمد): وَلَنَبْلُوَنَّكُمْ حَتَّىٰ نَعْلَمَ ٱلْمُجَٰهِدِينَ مِنكُمْ وَٱلصَّٰبِرِينَ وَنَبْلُوَا۟ أَخْبَارَكُمْ
- **Wafi Compact** (`b1040`, v.1040, p.363): قرأ حفص وحمزة والكسائي: وَاللَّهُ يَعْلَمُ إِسْرارَهُمْ بكسر الهمزة فتكون قراءة غيرهم بفتحها. وقرأ شعبة: وليبلونّكم حتّى يعلم المجاهدين منكم والصابرين وتبلوا أخباركم بالياء في الأفعال الثلاثة وقرأ غيره بالنون فيها.

### Run 1 Finding(s)
{"id": "C-1040-b-G6", "track": "C", "chunk": "c11", "run": "run1", "verse": 1040, "half": "b", "item": "G6", "category": "extra-span", "severity": "medium", "confidence": 0.9, "current": "G6 «فْ» (inside word «صِفْ») is marked as a green Qur'an span pointing to 47:31.", "proposed": "Remove G6 as a Qur'an span (note: in qasim.pdf p157.png صِ is red and فْ is printed in green as a colouring slip on the ruling/code word صِفْ).", "evidence": "p157.png v.1040b prints صِ in red and فْ in green; weak-spots/c11.md §2 & §5 notes «1040.4 «فْ» green (in «صِفْ», a code word): probably a colouring slip in the PDF»; Wafi b1040 (p.363) confirms only three Qur'anic verbs are covered here (وليبلونّكم، يعلم، وتبلوا) for Shu'bah (ص).", "reasoning": "«فْ» is the second letter of the non-Qur'anic word «صِفْ» (code letter ص + verb ending فْ), not a Qur'anic word, so it should not carry a Qur'an-word span."}
### Run 2 Finding(s)
{"id": "C-1040-b-G6", "track": "C", "chunk": "c11", "run": "run2", "verse": 1040, "half": "b", "item": "G6", "category": "extra-span", "severity": "medium", "confidence": 1.0, "current": "G6 [b 26:28] «فْ» inside «صِفْ» → 47:31", "proposed": "Remove green span G6 (non-Qur'anic code/filler word صِفْ; colour slip in PDF)", "evidence": "p157.png v.1040b shows صِ in red and فْ in green inside صِفْ; weak-spots/c11.md §2 & §5 flag G6 «فْ» (47:31) placed on فْ of code word صِفْ; Wafi b1040 p.363 confirms the three Qur'anic verbs are وليبلونكم، يعلم، وتبلوا", "reasoning": "صِفْ is a poem word (with red رمز ص for شعبة), not a Qur'anic word; the green colouring on فْ in the PDF is a printing slip and should not have a Qur'anic span."}

## Case: key=`949:G2` (chunk `c11`, verse `949`, item `G2`)
- PDF Page Image: `content-review/_ref/pages/p142.png`
### Verse 949 (sec 61: سُورَةُ القَصَصِ, PDF p.142)
- `a`: نَمَى نَفَرٌ بِالضَّمِّ وَالفَتْحِ ⦃G2 «يُرۡجَعُو» → القصص 28:39⦄
- `b`: ⦃G3 «نَ» → القصص 28:39⦄، ⦃G4 «سِحۡرَانِ» → القصص 28:48⦄ ثِقْ فِي ⦃G6 «سَٰحِرَانِ» → القصص 28:48⦄ فَتُقْبَلَا
- `G2` [half `a`, 35:44]: «يُرۡجَعُو» (word «يُرۡجَعُو») | x: «لا يرجعون»
  - Simple-clean precheck: q_len=1, q[0]=28:39 | sec_kind=surah`سورة القصص` | simple_exact=5 (first=(2, 18)), norm_hits=5 (first=(2, 18)), q0==first_exact:False, q0==first_norm:False, sample_surahs=[2, 21, 28, 36]
  - Mushaf `28:39` (القصص): وَٱسْتَكْبَرَ هُوَ وَجُنُودُهُۥ فِى ٱلْأَرْضِ بِغَيْرِ ٱلْحَقِّ وَظَنُّوٓا۟ أَنَّهُمْ إِلَيْنَا لَا يُرْجَعُونَ
- **Wafi Compact** (`b949`, v.949, p.338): قرأ عاصم وابن كثير وأبو عمرو وابن عامر: وَظَنُّوا أَنَّهُمْ إِلَيْنا لا يُرْجَعُونَ بضم الياء وفتح الجيم، فتكون قراءة نافع وحمزة والكسائي بفتح الياء وكسر الجيم. وقرأ الكوفيون: قالُوا سِحْرانِ بكسر السين وسكون الحاء، في مكان ساحران بفتح السين وألف بعدها وكسر الحاء في قراءة الباقين، وقد لفظ الناظم بالقراءتين.

### Run 1 Finding(s)
{"id": "C-949-a-G2", "track": "C", "chunk": "c11", "run": "run1", "verse": 949, "half": "a", "item": "G2", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "G2 «يُرۡجَعُو» (949a) and G3 «نَ» (949b) have no joined word `w` field.", "proposed": "Add \"w\": \"يُرۡجَعُونَ\" on both G2 (949a) and G3 (949b).", "evidence": "p142.png v.949a–b prints يُرْجَعُو / نَ split across the two halves in green ink; Mushaf 28:39 (لَا يُرْجَعُونَ); compare v.946 G2/G3 which sets \"w\": \"يَصۡدُرَ\".", "reasoning": "A single Qur'anic word split across halves must have `w` linking both spans to the full joined word."}
### Run 2 Finding(s)
{"id": "C-949-a-G2", "track": "C", "chunk": "c11", "run": "run2", "verse": 949, "half": "a", "item": "G2", "category": "wrong-join", "severity": "medium", "confidence": 0.9, "current": "G2 («يُرۡجَعُو») and G3 («نَ») have no joined word `w`", "proposed": "Set `w`: \"يُرۡجَعُونَ\" on both G2 and G3", "evidence": "c11_part1.md v.949 G2 [a 35:44] «يُرۡجَعُو» + G3 [b 0:2] «نَ»; p142.png shows يُرْجَعُو / نَ split across halves", "reasoning": "The single Qur'anic word يُرْجَعُونَ (28:39) is split mid-word across halves a and b into two green spans G2 and G3 without the joined word field `w`."}

## Case: key=`952:G2` (chunk `c11`, verse `952`, item `G2`)
- PDF Page Image: `content-review/_ref/pages/p143.png`
### Verse 952 (sec 62: سُورَةُ العَنْكَبُوتِ, PDF p.143)
- `a`: ⦃G0 «تَرَوۡاْ» → العنكبوت 29:19⦄ صُحْبَةٌ خَاطِبْ، وَحَرِّكْ وَمُدَّ فِي ⦃G2 «ٱلنۡـ» → العنكبوت 29:20 · حيث وقع⦄
- `b`: ـ⦃G3 «نَشَآءَةِ» → العنكبوت 29:20⦄ حَقّاً وَهْوَ حَيْثُ تَنَزَّلَا
- `G2` [half `a`, 49:54]: «ٱلنۡـ» (word «ٱلنۡـ») | x: «ثم الله ينشئ النشأة الآخرة» | note: «حيث وقع»
  - Simple-clean precheck: q_len=1, q[0]=29:20 | sec_kind=surah`سورة العنكبوت` | simple_exact=1 (first=(29, 20)), norm_hits=1 (first=(29, 20)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[29]
  - Mushaf `29:20` (العنكبوت): قُلْ سِيرُوا۟ فِى ٱلْأَرْضِ فَٱنظُرُوا۟ كَيْفَ بَدَأَ ٱلْخَلْقَ ثُمَّ ٱللَّهُ يُنشِئُ ٱلنَّشْأَةَ ٱلْـَٔاخِرَةَ إِنَّ ٱللَّهَ عَلَىٰ كُلِّ شَىْءٍ قَدِيرٌ
- **Wafi Compact** (`b952`, v.952, p.339): قرأ شعبة وحمزة والكسائي: أولم تروا كيف بتاء الخطاب، وقرأ غيرهم بياء الغيب. وقرأ ابن كثير وأبو عمرو لفظ النّشاءة بتحريك الشين أي فتحها ومدها أي إثبات ألف بعدها ويكون المد حينئذ من نوع المتصل، وقد وقع هذا اللفظ في ثلاثة مواضع ثمّ الله ينشئ النّشاءة الآخرة هنا، وأنّ عليه النّشاءة الأخرى في النجم، ولقد علمتم النّشاءة الأولى في الوقعة. وقرأ الباقون بإسكان الشين وحذف الألف بعدها في المواضع الثلاثة.

### Run 1 Finding(s)
{"id": "C-952-a-G2", "track": "C", "chunk": "c11", "run": "run1", "verse": 952, "half": "a", "item": "G2", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "G2 «ٱلنۡـ» (952a) and G3 «نَشَآءَةِ» (952b) have no joined word `w` field.", "proposed": "Add \"w\": \"ٱلنَّشَآءَةِ\" on both G2 (952a) and G3 (952b).", "evidence": "p143.png v.952a–b prints ٱلنْـ / ـنَشَآءَةِ split across the two halves in green ink; Mushaf 29:20 (ٱلنَّشْأَةَ ٱلْـَٔاخِرَةَ).", "reasoning": "A single Qur'anic word split across halves must have `w` linking both spans to the full joined word."}
### Run 2 Finding(s)
{"id": "C-952-a-G2", "track": "C", "chunk": "c11", "run": "run2", "verse": 952, "half": "a", "item": "G2", "category": "wrong-join", "severity": "medium", "confidence": 0.9, "current": "G2 («ٱلنۡـ») and G3 («نَشَآءَةِ») have no joined word `w`", "proposed": "Set `w`: \"ٱلنَّشَآءَةِ\" on both G2 and G3", "evidence": "c11_part2.md v.952 G2 [a 49:54] «ٱلنۡـ» + G3 [b 1:10] «نَشَآءَةِ»; p143.png shows اْلنْـ / ـنَشَآءَةِ split across halves", "reasoning": "The single Qur'anic word ٱلنَّشَآءَةِ (29:20) is split across halves a and b into G2 and G3 without the joined word field `w`."}

## Case: key=`955:G2` (chunk `c11`, verse `955`, item `G2`)
- PDF Page Image: `content-review/_ref/pages/p143.png`
### Verse 955 (sec 62: سُورَةُ العَنْكَبُوتِ, PDF p.143)
- `a`: وَفِي ⦃G0 «وَيَقُولُ» → العنكبوت 29:55⦄ اليَاءُ حِصْنٌ، وَ⦃G2 «يُرۡجَعُو» → العنكبوت 29:57⦄
- `b`: ⦃G3 «نَ» → العنكبوت 29:57⦄ صَفْوٌ وَحَرْفُ الرُّومِ صَافِيهِ حُلِّلَا
- `G2` [half `a`, 34:43]: «يُرۡجَعُو» (word «وَيُرۡجَعُو») | x: «إلينا ترجعون»
  - Simple-clean precheck: q_len=1, q[0]=29:57 | sec_kind=surah`سورة العنكبوت` | simple_exact=2 (first=(21, 35)), norm_hits=2 (first=(21, 35)), q0==first_exact:False, q0==first_norm:False, sample_surahs=[21, 29]
  - Mushaf `29:57` (العنكبوت): كُلُّ نَفْسٍ ذَآئِقَةُ ٱلْمَوْتِ ثُمَّ إِلَيْنَا تُرْجَعُونَ
- **Wafi Compact** (`b955`, v.955, p.339): قرأ نافع والكوفيون: وَيَقُولُ ذُوقُوا بالياء، وقرأ غيرهم بالنون. وقرأ شعبة: ثم إلينا يرجعون بياء الغيب هنا كما لفظ به، وقرأ غيره بتاء الخطاب. وقرأ شعبة وأبو عمرو: ثم إليه يرجعون في سورة الروم بياء الغيب، وقرأ غيرهما بتاء الخطاب.

### Run 1 Finding(s)
{"id": "C-955-a-G2", "track": "C", "chunk": "c11", "run": "run1", "verse": 955, "half": "a", "item": "G2", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "G2 «يُرۡجَعُو» (955a) and G3 «نَ» (955b) have no joined word `w` field.", "proposed": "Add \"w\": \"يُرۡجَعُونَ\" on both G2 (955a) and G3 (955b).", "evidence": "p143.png v.955a–b prints يُرْجَعُو / نَ split across the two halves in green ink; Mushaf 29:57 (ثُمَّ إِلَيْنَا تُرْجَعُونَ).", "reasoning": "A single Qur'anic word split across halves must have `w` linking both spans to the full joined word."}
### Run 2 Finding(s)
{"id": "C-955-a-G2", "track": "C", "chunk": "c11", "run": "run2", "verse": 955, "half": "a", "item": "G2", "category": "wrong-join", "severity": "medium", "confidence": 0.9, "current": "G2 («يُرۡجَعُو») and G3 («نَ») have no joined word `w`", "proposed": "Set `w`: \"يُرۡجَعُونَ\" on both G2 and G3", "evidence": "c11_part2.md v.955 G2 [a 34:43] «يُرۡجَعُو» + G3 [b 0:2] «نَ»; p143.png shows يُرْجَعُو / نَ split across halves", "reasoning": "The single Qur'anic word يُرْجَعُونَ (29:57) is split mid-word across halves a and b into G2 and G3 without the joined word field `w`."}

## Case: key=`956:G0` (chunk `c11`, verse `956`, item `G0`)
- PDF Page Image: `content-review/_ref/pages/p143.png`
### Verse 956 (sec 62: سُورَةُ العَنْكَبُوتِ, PDF p.143)
- `a`: وَذَاتُ ثَلاَثٍ سُكِّنَتْ بَا ⦃G0 «نُبَوِّئَنۡـ» → العنكبوت 29:58⦄
- `b`: ـ⦃G1 «نَ» → العنكبوت 29:57⦄ مَعْ خِفِّهِ وَالهَمْزُ بِاليَاءِ شَمْلَلَا
- `G0` [half `a`, 30:42]: «نُبَوِّئَنۡـ» (word «نُبَوِّئَنۡـ») | x: «الصالحات لنبوئنهم من»
  - Simple-clean precheck: q_len=1, q[0]=29:58 | sec_kind=surah`سورة العنكبوت` | simple_exact=1 (first=(29, 58)), norm_hits=1 (first=(29, 58)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[29]
  - Mushaf `29:58` (العنكبوت): وَٱلَّذِينَ ءَامَنُوا۟ وَعَمِلُوا۟ ٱلصَّٰلِحَٰتِ لَنُبَوِّئَنَّهُم مِّنَ ٱلْجَنَّةِ غُرَفًا تَجْرِى مِن تَحْتِهَا ٱلْأَنْهَٰرُ خَٰلِدِينَ فِيهَا نِعْمَ أَجْرُ ٱلْعَٰمِلِينَ
- **Wafi Compact** (`b956`, v.956, p.340): قرأ حمزة والكسائي: لنثوينّهم بإبدال الباء الموحدة المفتوحة ثاء مثلثة ساكنة مع تخفيف الواو وإبدال الهمزة المفتوحة فيصير النطق بثاء مثلثة ساكنة بعد النون المضمومة وبعد الثاء واو مكسورة مخففة وبعدها ياء مفتوحة، وقرأ الباقون بياء موحدة مفتوحة بعد النون وبعد الباء واو مكسورة مشددة وبعدها همزة مفتوحة.

### Run 1 Finding(s)
{"id": "C-956-a-G0", "track": "C", "chunk": "c11", "run": "run1", "verse": 956, "half": "a", "item": "G0", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "G0 «نُبَوِّئَنۡـ» (956a) and G1 «نَ» (956b) have no joined word `w` field.", "proposed": "Add \"w\": \"نُبَوِّئَنَّ\" on both G0 (956a) and G1 (956b).", "evidence": "p143.png v.956a–b prints نُبَوِّئَنۡـ / ـنَ split across the two halves in green ink; Mushaf 29:58 (لَنُبَوِّئَنَّهُم).", "reasoning": "A single Qur'anic word split across halves must have `w` linking both spans to the full joined word."}
### Run 2 Finding(s)
{"id": "C-956-a-G0", "track": "C", "chunk": "c11", "run": "run2", "verse": 956, "half": "a", "item": "G0", "category": "wrong-join", "severity": "medium", "confidence": 0.9, "current": "G0 («نُبَوِّئَنۡـ») and G1 («نَ») have no joined word `w`", "proposed": "Set `w`: \"نُبَوِّئَنَّ\" on both G0 and G1", "evidence": "c11_part2.md v.956 G0 [a 30:42] «نُبَوِّئَنۡـ» + G1 [b 1:3] «نَ»; p143.png shows نُبَوِّئَنۡـ / ـنَ split across halves", "reasoning": "The single Qur'anic word نُبَوِّئَنَّ (29:58) is split across halves a and b into G0 and G1 without the joined word field `w`."}

## Case: key=`956:G1` (chunk `c11`, verse `956`, item `G1`)
- PDF Page Image: `content-review/_ref/pages/p143.png`
### Verse 956 (sec 62: سُورَةُ العَنْكَبُوتِ, PDF p.143)
- `a`: وَذَاتُ ثَلاَثٍ سُكِّنَتْ بَا ⦃G0 «نُبَوِّئَنۡـ» → العنكبوت 29:58⦄
- `b`: ـ⦃G1 «نَ» → العنكبوت 29:57⦄ مَعْ خِفِّهِ وَالهَمْزُ بِاليَاءِ شَمْلَلَا
- `G1` [half `b`, 1:3]: «نَ» (word «ـنَ») | x: «إلينا ترجعون»
  - Simple-clean precheck: q_len=1, q[0]=29:57 | sec_kind=surah`سورة العنكبوت` | simple_exact=2 (first=(21, 35)), norm_hits=2 (first=(21, 35)), q0==first_exact:False, q0==first_norm:False, sample_surahs=[21, 29]
  - Mushaf `29:57` (العنكبوت): كُلُّ نَفْسٍ ذَآئِقَةُ ٱلْمَوْتِ ثُمَّ إِلَيْنَا تُرْجَعُونَ
- **Wafi Compact** (`b956`, v.956, p.340): قرأ حمزة والكسائي: لنثوينّهم بإبدال الباء الموحدة المفتوحة ثاء مثلثة ساكنة مع تخفيف الواو وإبدال الهمزة المفتوحة فيصير النطق بثاء مثلثة ساكنة بعد النون المضمومة وبعد الثاء واو مكسورة مخففة وبعدها ياء مفتوحة، وقرأ الباقون بياء موحدة مفتوحة بعد النون وبعد الباء واو مكسورة مشددة وبعدها همزة مفتوحة.

### Run 1 Finding(s)
{"id": "C-956-b-G1", "track": "C", "chunk": "c11", "run": "run1", "verse": 956, "half": "b", "item": "G1", "category": "wrong-ayah", "severity": "high", "confidence": 0.99, "current": "G1 «نَ» points to العنكبوت 29:57 (x: «إلينا ترجعون»).", "proposed": "Change G1 `q` to [\"29:58\"] (العنكبوت 29:58: لَنُبَوِّئَنَّهُم مِّنَ ٱلْجَنَّةِ).", "evidence": "p143.png v.956a–b (نُبَوِّئَنۡـ / ـنَ); Mushaf 29:58 (وَٱلَّذِينَ ءَامَنُوا۟ وَعَمِلُوا۟ ٱلصَّٰلِحَٰتِ لَنُبَوِّئَنَّهُم مِّنَ ٱلْجَنَّةِ); Wafi b956 (p.340): «قرأ حمزة والكسائي: لنثوينّهم».", "reasoning": "G1 «نَ» is the second half of نُبَوِّئَنَّ (29:58), not تُرْجَعُونَ (29:57) from the previous verse 955."}
### Run 2 Finding(s)
{"id": "C-956-b-G1", "track": "C", "chunk": "c11", "run": "run2", "verse": 956, "half": "b", "item": "G1", "category": "wrong-ayah", "severity": "high", "confidence": 1.0, "current": "q: [\"29:57\"], x: \"إلينا ترجعون\"", "proposed": "q: [\"29:58\"], x: \"الصالحات لنبوئنهم من\"", "evidence": "c11_part2.md v.956 G0 («نُبَوِّئَنۡـ» → 29:58) and G1 («نَ» → 29:57); Mushaf 29:58 (العنكبوت): وَٱلَّذِينَ ءَامَنُوا۟ وَعَمِلُوا۟ ٱلصَّٰلِحَٰتِ لَنُبَوِّئَنَّهُم مِّنَ ٱلْجَنَّةِ...; Wafi b956 p.340", "reasoning": "G1 («نَ» in 956b) is the second half of نُبَوِّئَنۡنَ (29:58), mistakenly assigned 29:57 from verse 955."}

## Case: key=`963:G2` (chunk `c11`, verse `963`, item `G2`)
- PDF Page Image: `content-review/_ref/pages/p144.png`
### Verse 963 (sec 63: وَمِنْ سُورَةِ الرُّومِ إِلَى سُورَةِ سَبَأَ, PDF p.144)
- `a`: سِوَى ابْنِ العَلَا ⦃G1 «وَٱلۡبَحۡرُ» → لقمان 31:27⦄. ⦃G2 «أُخۡفِي» → السجدة 32:17⦄ سُكُونُهُ
- `b`: فَشَا، ⦃G4 «خَلۡقَهُ» → السجدة 32:7⦄ التَّحْرِيكُ حِصْنٌ تَطَوَّلَا
- `G2` [half `a`, 33:40]: «أُخۡفِي» (word «أُخۡفِي») | x: «ما أخفي لهم»
  - Simple-clean precheck: q_len=1, q[0]=32:17 | sec_kind=surah`ومن سورة الروم إلى سورة سبأ` | simple_exact=1 (first=(32, 17)), norm_hits=1 (first=(32, 17)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[32]
  - Mushaf `32:17` (السجدة): فَلَا تَعْلَمُ نَفْسٌ مَّآ أُخْفِىَ لَهُم مِّن قُرَّةِ أَعْيُنٍ جَزَآءًۢ بِمَا كَانُوا۟ يَعْمَلُونَ
- **Wafi Compact** (`b963`, v.963, p.341): قرأ غير أبي عمرو من السبعة: وَالْبَحْرُ يَمُدُّهُ برفع الراء كما لفظ به، فأبو عمرو يقرأ وحده بنصب الراء. وقرأ حمزة: فَلا تَعْلَمُ نَفْسٌ ما أُخْفِيَ لَهُمْ بسكون الياء، وقرأ غيره بفتحها. وقرأ الكوفيون ونافع: الَّذِي أَحْسَنَ كُلَّ شَيْءٍ خَلَقَهُ بتحريك لام خَلَقَهُ أي فتحها فتكون قراءة غيرهم بإسكانها.

### Run 1 Finding(s)
{"id": "C-963-a-G2", "track": "C", "chunk": "c11", "run": "run1", "verse": 963, "half": "a", "item": "G2", "category": "extra-span", "severity": "medium", "confidence": 0.99, "current": "G2 «أُخۡفِي» (963a, 33:40) is marked as a green span pointing to السجدة 32:17.", "proposed": "Remove green span G2 from 963a (the word أُخْفِى is printed in black ink in qasim.pdf).", "evidence": "p144.png (printed p.142) v.963a prints وَٱلْبَحْرُ in green ink and أُخْفِى سُكُونُهُ in black ink (verified pixel RGB in p144.png: 0 green pixels on أُخْفِى).", "reasoning": "Per Track C rules, green spans must match green ink in sources/qasim.pdf; a span on black-ink text is an extra span."}
### Run 2 Finding(s)
*(none — run2 marked OK)*

## Case: key=`969:G3` (chunk `c11`, verse `969`, item `G3`)
- PDF Page Image: `content-review/_ref/pages/p145.png`
### Verse 969 (sec 63: وَمِنْ سُورَةِ الرُّومِ إِلَى سُورَةِ سَبَأَ, PDF p.145)
- `a`: وَحَقُّ صِحَابٍ قَصْرُ وَصْلِ ⦃G2 «ٱلظُّنُونَا۠» → الأحزاب 33:10⦄ ⦃G3 «وَٱلرۡ» → الأحزاب 33:66⦄
- `b`: ⦃G4 «رَسُولَا۠» → الأحزاب 33:66⦄ ⦃G5 «ٱلسَّبِيلَا۠» → الأحزاب 33:67⦄ وَهْوَ فِي الوَقْفِ فِي حُلَى
- `G3` [half `a`, 43:49]: «وَٱلرۡ» (word «وَٱلرۡ») | x: «وأطعنا الرسولا»
  - Simple-clean precheck: q_len=1, q[0]=33:66 | sec_kind=surah`ومن سورة الروم إلى سورة سبأ` | simple_exact=1 (first=(33, 66)), norm_hits=1 (first=(33, 66)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[33]
  - Mushaf `33:66` (الأحزاب): يَوْمَ تُقَلَّبُ وُجُوهُهُمْ فِى ٱلنَّارِ يَقُولُونَ يَٰلَيْتَنَآ أَطَعْنَا ٱللَّهَ وَأَطَعْنَا ٱلرَّسُولَا۠
- **Wafi Compact** (`b969`, v.969, p.344): قرأ ابن كثير وأبو عمرو وحفص وحمزة والكسائي: وَتَظُنُّونَ بِاللَّهِ الظُّنُونَا، وَأَطَعْنَا الرَّسُولَا، فَأَضَلُّونَا السَّبِيلَا بالقصر وصلا. والمراد بالقصر: حذف الألف بعد النون واللام، فتكون قراءة غيرهم بإثبات الألف وصلا بعد النون واللام، وقرأ حمزة وأبو عمرو بالقصر أي: حذف الألف في الوقف، فتكون قراءة غيرهما بإثبات الألف في الوقف. فيتحصل من هذا: أن حمزة وأبا عمرو يحذفان الألف وصلا ووقفا، وأن ابن كثير وحفصا والكسائي يحذفونها وصلا ويثبتونها وقفا، وأن نافعا وابن عامر وشعبة يثبتونها وصلا ووقفا.

### Run 1 Finding(s)
{"id": "C-969-a-G3", "track": "C", "chunk": "c11", "run": "run1", "verse": 969, "half": "a", "item": "G3", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "G3 «وَٱلرۡ» (969a) and G4 «رَسُولَا۠» (969b) have no joined word `w` field.", "proposed": "Add \"w\": \"وَٱلرَّسُولَا۠\" on both G3 (969a) and G4 (969b).", "evidence": "p145.png v.969a–b prints وَٱلرَّ / سُولَا۟ split across the two halves in green ink; Mushaf 33:66 (وَأَطَعْنَا ٱلرَّسُولَا۠).", "reasoning": "A single Qur'anic word split across halves must have `w` linking both spans to the full joined word."}
### Run 2 Finding(s)
{"id": "C-969-a-G3", "track": "C", "chunk": "c11", "run": "run2", "verse": 969, "half": "a", "item": "G3", "category": "wrong-join", "severity": "medium", "confidence": 0.9, "current": "G3 («وَٱلرۡ») and G4 («رَسُولَا۠») have no joined word `w`", "proposed": "Set `w`: \"وَٱلرَّسُولَا۠\" (or \"ٱلرَّسُولَا۠\") on both G3 and G4", "evidence": "c11_part4.md v.969 G3 [a 43:49] «وَٱلرۡ» + G4 [b 0:9] «رَسُولَا۠»; p145.png shows وَالرَّ / رَسُولَاْ split across halves", "reasoning": "The single Qur'anic word ٱلرَّسُولَا۠ (33:66) is split across halves a and b into G3 and G4 without the joined word field `w`."}

## Case: key=`971:G0` (chunk `c11`, verse `971`, item `G0`)
- PDF Page Image: `content-review/_ref/pages/p145.png`
### Verse 971 (sec 63: وَمِنْ سُورَةِ الرُّومِ إِلَى سُورَةِ سَبَأَ, PDF p.145)
- `a`: وَفِي الكُلِّ ضَمُّ الكَسْرِ فِي ⦃G0 «إِسۡوَةٍ» → الأحزاب 33:21⦄ نَدىً
- `b`: وَقَصْرُ كِفَا حَقٍّ ⦃G4 «يُضَٰعَفۡ» → الأحزاب 33:30⦄ مُثَقَّلاَ
- `G0` [half `a`, 33:41]: «إِسۡوَةٍ» (word «إِسۡوَةٍ») | x: «الله أسوة حسنة»
  - Simple-clean precheck: q_len=1, q[0]=33:21 | sec_kind=surah`ومن سورة الروم إلى سورة سبأ` | simple_exact=1 (first=(33, 21)), norm_hits=1 (first=(33, 21)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[33]
  - Mushaf `33:21` (الأحزاب): لَّقَدْ كَانَ لَكُمْ فِى رَسُولِ ٱللَّهِ أُسْوَةٌ حَسَنَةٌ لِّمَن كَانَ يَرْجُوا۟ ٱللَّهَ وَٱلْيَوْمَ ٱلْـَٔاخِرَ وَذَكَرَ ٱللَّهَ كَثِيرًا
- **Wafi Compact** (`b971`, v.971-972, p.344): قرأ عاصم بضم كسر الهمزة في لفظ أُسْوَةٌ* في كل مواضعه وهي ثلاثة: لَقَدْ كانَ لَكُمْ فِي رَسُولِ اللَّهِ أُسْوَةٌ حَسَنَةٌ في هذه السورة، قَدْ كانَتْ لَكُمْ أُسْوَةٌ حَسَنَةٌ فِي إِبْراهِيمَ، لَقَدْ كانَ لَكُمْ فِيهِمْ أُسْوَةٌ حَسَنَةٌ والموضعان بالممتحنة. وقرأ الباقون بكسر الهمزة في المواضع الثلاثة. وقرأ ابن عامر وابن كثير وأبو عمرو: يضعّف لها بتشديد العين من غير ألف فتكون قراءة غيرهم بالألف وتخفيف العين، فيتحصل من هذا كله: أن ابن كثير وابن عامر يقرءان بالنون وتشديد العين مكسورة من غير ألف قبلها ورفع باء الْعَذابُ، وأن نافعا والكوفيين يقرءون بالياء التحتية وفتح العين وتخفيفها وألف قبلها ورفع باء الْعَذابُ.

### Run 1 Finding(s)
{"id": "C-971-a-G0", "track": "C", "chunk": "c11", "run": "run1", "verse": 971, "half": "a", "item": "G0", "category": "wrong-note", "severity": "medium", "confidence": 0.95, "current": "G0 «إِسۡوَةٍ» (33:21) has no `note` field.", "proposed": "Add \"note\": \"حيث وقع\" on G0 (33:21, the first of 3 occurrences: 33:21, 60:4, 60:6).", "evidence": "p145.png v.971a (وَفِي ٱلكُلِّ ضَمُّ ٱلكَسْرِ فِي إِسْوَةِ نَدىً); Wafi b971 (p.344): «قرأ عاصم بضم كسر الهمزة في لفظ أُسْوَةٌ في كل مواضعه وهي ثلاثة: ... في هذه السورة [33:21]، ... والموضعان بالممتحنة [60:4، 60:6]».", "reasoning": "The ruling explicitly applies to every occurrence in the Qur'an («وفي الكل»), and q[0]=33:21 is the first occurrence in the Mushaf, so `حيث وقع` is required."}
### Run 2 Finding(s)
{"id": "C-971-a-G0", "track": "C", "chunk": "c11", "run": "run2", "verse": 971, "half": "a", "item": "G0", "category": "wrong-note", "severity": "high", "confidence": 0.95, "current": "q: [\"33:21\"], no `note`", "proposed": "Add `note`: \"حيث وقع\" (occurrences: 33:21, 60:4, 60:6)", "evidence": "c11_part4.md v.971a: وَفِي الكُلِّ ضَمُّ الكَسْرِ فِي إِسۡوَةٍ نَدىً; Wafi b971 p.344: قرأ عاصم بضم كسر الهمزة في لفظ أُسْوَةٌ في كل مواضعه وهي ثلاثة (33:21, 60:4, 60:6); quran-uthmani.txt confirms أُسْوَةٌ appears only in 33:21, 60:4, 60:6", "reasoning": "The poem states «وَفِي الكُلِّ» covering every occurrence of أُسْوَةٌ in the Qur'an (33:21, 60:4, 60:6), and 33:21 is the first occurrence, so the span is missing `note: \"حيث وقع\"`."}

## Case: key=`972:G4` (chunk `c11`, verse `972`, item `G4`)
- PDF Page Image: `content-review/_ref/pages/p145.png`
### Verse 972 (sec 63: وَمِنْ سُورَةِ الرُّومِ إِلَى سُورَةِ سَبَأَ, PDF p.145)
- `a`: وَبِاليَا وَفَتْحِ العَيْنِ، رَفْعُ ⦃G0 «ٱلۡعَذَابِ» → الأحزاب 33:30⦄ حِصْـ
- `b`: ـنُ حُسْنٍ، وَ⦃G4 «يَعۡمَلۡ» → سبأ 34:12⦄، ⦃G5 «يُؤۡتِ» → الأحزاب 33:31⦄ بِاليَاءِ شَمْلَلَا
- `G4` [half `b`, 14:22]: «يَعۡمَلۡ» (word «وَيَعۡمَلۡ،») | x: «من يعمل بين»
  - Simple-clean precheck: q_len=1, q[0]=34:12 | sec_kind=surah`ومن سورة الروم إلى سورة سبأ` | simple_exact=1 (first=(34, 12)), norm_hits=1 (first=(34, 12)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[34]
  - Mushaf `34:12` (سبأ): وَلِسُلَيْمَٰنَ ٱلرِّيحَ غُدُوُّهَا شَهْرٌ وَرَوَاحُهَا شَهْرٌ وَأَسَلْنَا لَهُۥ عَيْنَ ٱلْقِطْرِ وَمِنَ ٱلْجِنِّ مَن يَعْمَلُ بَيْنَ يَدَيْهِ بِإِذْنِ رَبِّهِۦ وَمَن يَزِغْ مِنْهُمْ عَنْ أَمْرِنَا نُذِقْهُ مِنْ عَذَابِ ٱلسَّعِيرِ
- **Wafi Compact** (`b971`, v.971-972, p.344): وقرأ الكوفيون ونافع وأبو عمرو بالياء وفتح العين ورفع باء الْعَذابُ، فتكون قراءة الباقين بالنون وكسر العين ونصب باء العذاب. فيتحصل من هذا كله: أن ابن كثير وابن عامر يقرءان بالنون وتشديد العين مكسورة من غير ألف قبلها ورفع باء الْعَذابُ، وأن نافعا والكوفيين يقرءون بالياء التحتية وفتح العين وتخفيفها وألف قبلها ورفع باء الْعَذابُ. وقرأ حمزة والكسائي: ويعمل صالحا بياء التذكير ويؤتها بياء الغيب، وقرأ غيرهما بتاء التأنيث في الأول ونون العظمة في الثاني. وقول الناظم (بالياء) قيد ليؤت فقط ليؤخذ ضده وهو النون للباقين وليس قيدا للفظين؛ إذ ليس ضد الياء التاء وأما (يعمل) فأطلقه من غير تقيد ليدل إطلاقه على أنه أراد به التذكير، فيؤخذ للباقين ضده وهو التأنيث.

### Run 1 Finding(s)
{"id": "C-972-b-G4", "track": "C", "chunk": "c11", "run": "run1", "verse": 972, "half": "b", "item": "G4", "category": "wrong-surah", "severity": "high", "confidence": 0.99, "current": "G4 «يَعۡمَلۡ» points to سبأ 34:12 (x: «من يعمل بين»).", "proposed": "Change G4 `q` to [\"33:31\"] (الأحزاب 33:31: وَمَن يَقْنُتْ مِنكُنَّ لِلَّهِ وَرَسُولِهِۦ وَتَعْمَلْ صَٰلِحًا نُّؤْتِهَآ أَجْرَهَا).", "evidence": "p145.png v.972b (وَيَعْمَلْ، يُؤْتِ بِٱليَاءِ شَمْلَلَا) is in section 63 (before سورة سبأ at v.975); Wafi b971 (v.972, p.344): «وقرأ حمزة والكسائي: ويعمل صالحا بياء التذكير ويؤتها بياء الغيب».", "reasoning": "G4 «يَعۡمَلۡ» is in الأحزاب 33:31 alongside «يُؤۡتِ» (G5), not in سبأ 34:12."}
### Run 2 Finding(s)
{"id": "C-972-b-G4", "track": "C", "chunk": "c11", "run": "run2", "verse": 972, "half": "b", "item": "G4", "category": "wrong-surah", "severity": "high", "confidence": 1.0, "current": "q: [\"34:12\"], x: \"من يعمل بين\"", "proposed": "q: [\"33:31\"], x: \"وتعمل صالحا نؤتها أجرها\"", "evidence": "Mushaf 33:31 (الأحزاب): وَمَن يَقْنُتْ مِنكُنَّ لِلَّهِ وَرَسُولِهِۦ وَتَعْمَلْ صَٰلِحًا نُّؤْتِهَآ أَجْرَهَا مَرَّتَيْنِ...; Wafi b971 p.345: وقرأ حمزة والكسائي: ويعمل صالحا بياء التذكير ويؤتها بياء الغيب، وقرأ غيرهما بتاء التأنيث في الأول ونون العظمة في الثاني", "reasoning": "G4 («يَعۡمَلۡ») and G5 («يُؤۡتِ») both belong to الأحزاب 33:31. G4 was wrongly linked to سبأ 34:12 (وَمِنَ ٱلْجِنِّ مَن يَعْمَلُ بَيْنَ يَدَيْهِ), which has no qira'ah dispute."}

## Case: key=`979:G1` (chunk `c11`, verse `979`, item `G1`)
- PDF Page Image: `content-review/_ref/pages/p146.png`
### Verse 979 (sec 64: سُورَةُ سَبَأَ وَفَاطِرٍ, PDF p.146)
- `a`: ⦃G0 «نُجَٰزِي» → سبأ 34:17⦄ بِيَاءٍ وَافْتَحِ الزَّايَ وَ⦃G1 «ٱلۡكَفُو» → سبأ 34:17⦄
- `b`: ⦃G2 «رُ» → سبأ 34:17⦄ رَفْعٌ سَمَا كَمْ صَابَ، ⦃G6 «أُكۡلٍ» → سبأ 34:16⦄ أَضِفْ حُلَى
- `G1` [half `a`, 38:46]: «ٱلۡكَفُو» (word «وَٱلۡكَفُو») | x: «وهل نجازي إلا الكفور»
  - Simple-clean precheck: q_len=1, q[0]=34:17 | sec_kind=surah`سورة سبأ وفاطر` | simple_exact=1 (first=(34, 17)), norm_hits=1 (first=(34, 17)), q0==first_exact:True, q0==first_norm:True, sample_surahs=[34]
  - Mushaf `34:17` (سبأ): ذَٰلِكَ جَزَيْنَٰهُم بِمَا كَفَرُوا۟ وَهَلْ نُجَٰزِىٓ إِلَّا ٱلْكَفُورَ
- **Wafi Compact** (`b979`, v.979, p.346): قرأ نافع وابن كثير وأبو عمرو وابن عامر وشعبة: وهل يجزى إلّا الكفور. بياء مضمومة وفتح الزاي وألف بعدها، ورفع راء الْكَفُورَ فتكون قراءة حفص وحمزة والكسائي بنون مضمومة وكسر الزاي وياء بعدها ونصب راء الْكَفُورَ. وقرأ أبو عمرو: أُكُلٍ خَمْطٍ بحذف تنوين لفظ أُكُلٍ وإضافته إلى خَمْطٍ وقرأ غيره بإثبات التنوين وترك الإضافة.

### Run 1 Finding(s)
{"id": "C-979-a-G1", "track": "C", "chunk": "c11", "run": "run1", "verse": 979, "half": "a", "item": "G1", "category": "wrong-join", "severity": "medium", "confidence": 0.95, "current": "G1 «ٱلۡكَفُو» (979a) and G2 «رُ» (979b) have no joined word `w` field.", "proposed": "Add \"w\": \"ٱلۡكَفُورُ\" on both G1 (979a) and G2 (979b).", "evidence": "p146.png v.979a–b prints وَٱلْكَفُو / رُ split across the two halves in green ink; Mushaf 34:17 (وَهَلْ نُجَٰزِىٓ إِلَّا ٱلْكَفُورَ).", "reasoning": "A single Qur'anic word split across halves must have `w` linking both spans to the full joined word."}
### Run 2 Finding(s)
{"id": "C-979-a-G1", "track": "C", "chunk": "c11", "run": "run2", "verse": 979, "half": "a", "item": "G1", "category": "wrong-join", "severity": "medium", "confidence": 0.9, "current": "G1 («ٱلۡكَفُو») and G2 («رُ») have no joined word `w`", "proposed": "Set `w`: \"ٱلۡكَفُورُ\" on both G1 and G2", "evidence": "c11_part5.md v.979 G1 [a 38:46] «ٱلۡكَفُو» + G2 [b 0:2] «رُ»; p146.png shows الْكَفُو / رُ split across halves", "reasoning": "The single Qur'anic word ٱلْكَفُورُ (34:17) is split mid-word across halves a and b into G1 and G2 without the joined word field `w`."}
