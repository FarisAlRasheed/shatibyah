# E_ui_strings (Part 2)

## `src/Quiz.tsx` (52 lines)
- `src/Quiz.tsx:12`: `const versesWord = (n: number) => (n === 1 ? 'بيت واحد' : n === 2 ? 'بيتان' : n <= 10 ? `${ar(n)} أبيات` : `${ar(n)} بيتًا`)`
- `src/Quiz.tsx:17`: `['b', 'إخفاء العجز', 'يظهر الشطر الأول وتُكمل الثاني'],`
- `src/Quiz.tsx:18`: `['all', 'إخفاء البيت', 'يظهر رقم البيت وبابه فقط'],`
- `src/Quiz.tsx:19`: `['next', 'ما البيت التالي؟', 'يظهر البيت السابق وتأتي بما بعده'],`
- `src/Quiz.tsx:20`: `['twins', 'المتشابهات', 'الأبيات التي تنتهي بالكلمة نفسها، مع عرض أشباهها بعد الجواب'],`
- `src/Quiz.tsx:23`: `/** The group in الحفظ that holds the test and the listener rows. */`
- `src/Quiz.tsx:27`: `<h2 className="group-title">الاختبار والتسميع</h2>`
- `src/Quiz.tsx:38`: `اختبر نفسك`
- `src/Quiz.tsx:39`: `<small className="muted">اختر الأبيات ونوع السؤال{due > 0 ? ` · مراجعة اليوم: ${versesWord(due)}` : ''}</small>`
- `src/Quiz.tsx:53`: `/** The verse the reader is on: its باب is the range offered first. */`
- `src/Quiz.tsx:56`: `/** Open on «مراجعة اليوم». */`
- `src/Quiz.tsx:84`: `// «ما البيت التالي؟» needs a verse before it; the drill needs a twin.`
- `src/Quiz.tsx:107`: `<div className="listener quiz" role="dialog" aria-label="اختبر نفسك">`
- `src/Quiz.tsx:109`: `<button className="icon-btn" onClick={() => setStage({ at: 'done', total: stage.i, missed: stage.missed, kind: k })} aria-label="إنهاء الاختبار">`
- `src/Quiz.tsx:115`: `{ar(stage.i + 1)} من {ar(stage.list.length)}`
- `src/Quiz.tsx:126`: `<p className="quiz-kicker">ما البيت الذي بعد هذا؟</p>`
- `src/Quiz.tsx:134`: `{section?.title} · البيت {ar(n)}`
- `src/Quiz.tsx:138`: `{k === 'b' || k === 'twins' || stage.shown ? <p>{v.a}</p> : <p className="hidden-half">الصدر</p>}`
- `src/Quiz.tsx:139`: `{stage.shown ? <p>{v.b}</p> : <p className="hidden-half">{k === 'b' || k === 'twins' ? 'اضغط لإظهار العجز' : 'اضغط لإظهار البيت'}</p>}`
- `src/Quiz.tsx:143`: `{section?.title} · البيت {ar(n)}`
- `src/Quiz.tsx:148`: `<span className="muted">يشبهه في الخاتمة:</span>`
- `src/Quiz.tsx:154`: `{twins.length > 6 && <small className="muted">و{versesWord(twins.length - 6)} أخرى</small>}`
- `src/Quiz.tsx:162`: `<RotateCcw size={18} /> لم أتقنه`
- `src/Quiz.tsx:165`: `<Check size={18} /> أتقنته`
- `src/Quiz.tsx:170`: `<Eye size={18} /> أظهر الجواب`
- `src/Quiz.tsx:182`: `<div className="listener quiz" role="dialog" aria-label="نتيجة الاختبار">`
- `src/Quiz.tsx:184`: `<button className="icon-btn" onClick={p.onClose} aria-label="إغلاق">`
- `src/Quiz.tsx:187`: `<span className="lis-title">نتيجة الاختبار</span>`
- `src/Quiz.tsx:193`: `{ar(right)} من {ar(stage.total)}`
- `src/Quiz.tsx:195`: `<span>{stage.total === 0 ? 'لم تُجب عن أي بيت.' : stage.missed.length === 0 ? 'أتقنت كل الأبيات، بارك الله فيك.' : `لم تتقن ${stage.missed.length === 1 ? 'بيتًا واحدًا' : stage.missed.length === 2 ? 'بيتين' : versesWord(stage.missed.length)}`}</span>`
- `src/Quiz.tsx:213`: `البيت {ar(n)} · {sectionOf(edition, n)?.title}`
- `src/Quiz.tsx:227`: `<RotateCcw size={18} /> أعد ما لم أتقنه`
- `src/Quiz.tsx:231`: `اختبار جديد`
- `src/Quiz.tsx:251`: `['range', 'أبيات أختارها', null],`
- `src/Quiz.tsx:252`: `['review', 'مراجعة اليوم', dueList.length],`
- `src/Quiz.tsx:253`: `['weak', 'الأبيات الضعيفة', weakList.length],`
- `src/Quiz.tsx:256`: `<div className="listener quiz" role="dialog" aria-label="اختبر نفسك">`
- `src/Quiz.tsx:258`: `<button className="icon-btn" onClick={p.onClose} aria-label="إغلاق">`
- `src/Quiz.tsx:261`: `<span className="lis-title">اختبر نفسك</span>`
- `src/Quiz.tsx:265`: `<h2 className="group-title">الأبيات</h2>`
- `src/Quiz.tsx:271`: `{id === 'review' && <small className="muted">الضعيف أولًا، ثم أقدم ما أتقنته</small>}`
- `src/Quiz.tsx:273`: `{count != null && <small>{count === 0 ? 'لا شيء' : versesWord(count)}</small>}`
- `src/Quiz.tsx:281`: `{field('من البيت', from, setFrom)}`
- `src/Quiz.tsx:282`: `{field('إلى البيت', to, setTo)}`
- `src/Quiz.tsx:285`: `<span>الباب</span>`
- `src/Quiz.tsx:303`: `<span className="list-main">ورد اليوم</span>`
- `src/Quiz.tsx:313`: `اختر أبياتًا بين {ar(all.from)} و{ar(all.to)}، والبداية قبل النهاية.`
- `src/Quiz.tsx:317`: `<h2 className="group-title">نوع السؤال</h2>`
- `src/Quiz.tsx:330`: `<h2 className="group-title">الترتيب</h2>`
- `src/Quiz.tsx:333`: `{source === 'range' ? 'بالترتيب' : 'الأَولى أولًا'}`
- `src/Quiz.tsx:336`: `عشوائي`
- `src/Quiz.tsx:341`: `{list.length ? `ابدأ الاختبار · ${versesWord(list.length)}` : kind === 'twins' && base.length ? 'لا متشابهات في هذه الأبيات' : 'ابدأ الاختبار'}`

## `src/RangePick.tsx` (8 lines)
- `src/RangePick.tsx:22`: `/** «اختر بيت البداية / النهاية», at the top while an end is still open. */`
- `src/RangePick.tsx:27`: `{pick.anchor == null ? 'اختر بيت البداية' : `من البيت ${toArabicDigits(pick.anchor)} · اختر بيت النهاية`}`
- `src/RangePick.tsx:30`: `<X size={15} /> إلغاء`
- `src/RangePick.tsx:36`: `/** «الأبيات ٢–٦ · ٥ أبيات» with ابدأ and تعديل, once both ends are chosen. */`
- `src/RangePick.tsx:42`: `<span>{count === 1 ? `البيت ${toArabicDigits(p.from)}` : `الأبيات ${toArabicDigits(p.from)}–${toArabicDigits(p.to)}`}</span>`
- `src/RangePick.tsx:47`: `<Play size={16} /> ابدأ`
- `src/RangePick.tsx:51`: `<Pencil size={15} /> تعديل`
- `src/RangePick.tsx:53`: `<button className="x" onClick={p.onCancel} aria-label="إلغاء">`

## `src/Reader.tsx` (8 lines)
- `src/Reader.tsx:38`: `/** «إخفاء تدريجي»: the verse being repeated and the share of its words to hide now. */`
- `src/Reader.tsx:238`: `<span>صفحة {toArabicDigits(p.pageStarts.get(v.n)!)}</span>`
- `src/Reader.tsx:362`: `/** The verse number; while the verse repeats, its count «٢/٣» with a ring (a bar in the plain style). */`
- `src/Reader.tsx:368`: `<span className="vnum counting" style={{ '--share': share } as CSSProperties} aria-label={`البيت ${toArabicDigits(n)}، المرة ${label}`}>`
- `src/Reader.tsx:383`: `{p.hasBookmark && <Bookmark size={12} aria-label="علامة" />}`
- `src/Reader.tsx:384`: `{p.hasNote && <Pencil size={12} aria-label="ملاحظة" />}`
- `src/Reader.tsx:385`: `{p.sketch && <PenLine size={12} aria-label="رسم" />}`
- `src/Reader.tsx:386`: `{p.isMastered && <Check size={12} aria-label="متقَن" />}`

## `src/SidePanel.tsx` (9 lines)
- `src/SidePanel.tsx:47`: `<aside className="side-panel" aria-label="تفاصيل البيت">`
- `src/SidePanel.tsx:49`: `البيت {toArabicDigits(p.n)} · {sectionOf(p.edition, p.n)?.title}`
- `src/SidePanel.tsx:59`: `<h4>الرموز</h4>`
- `src/SidePanel.tsx:76`: `<h4>الكلمات القرآنية</h4>`
- `src/SidePanel.tsx:82`: `{m.q!.map(([s, a]) => `${SURAHS[s - 1]} ${toArabicDigits(a)}`).join('، ')}`
- `src/SidePanel.tsx:90`: `{!codes.length && !words.length && p.colors && <p className="muted">لا رموز ولا كلمات قرآنية ملوّنة في هذا البيت.</p>}`
- `src/SidePanel.tsx:93`: `<h4>ملاحظتك</h4>`
- `src/SidePanel.tsx:96`: `<Pencil size={14} /> {p.note.trim() ? 'تعديل الملاحظة' : 'إضافة ملاحظة'}`
- `src/SidePanel.tsx:102`: `<h4>أبيات تنتهي بالكلمة نفسها ({toArabicDigits(p.twins.length)})</h4>`

## `src/Sketch.tsx` (8 lines)
- `src/Sketch.tsx:138`: `aria-label="لوحة الرسم على البيت"`
- `src/Sketch.tsx:146`: `<div className="sketch-tools" role="toolbar" aria-label="أدوات الرسم">`
- `src/Sketch.tsx:152`: `aria-label={c === 'ink' ? 'قلم بلون النص' : 'لون القلم'}`
- `src/Sketch.tsx:164`: `<button key={s} className={`sk-size${size === s ? ' on' : ''}`} aria-label={s === PEN_SIZES[0] ? 'خط رفيع' : 'خط عريض'} aria-pressed={size === s} onClick={() => setSize(s)}>`
- `src/Sketch.tsx:169`: `<button className={erasing ? 'on' : ''} aria-label="ممحاة" aria-pressed={erasing} onClick={() => setErasing((x) => !x)}>`
- `src/Sketch.tsx:172`: `<button aria-label="تراجع" disabled={!strokes.length} onClick={() => setStrokes((all) => all.slice(0, -1))}>`
- `src/Sketch.tsx:175`: `<button aria-label="مسح الكل" disabled={!strokes.length} onClick={() => setStrokes([])}>`
- `src/Sketch.tsx:179`: `<Check size={18} /> تم`

## `src/TwinsSheet.tsx` (2 lines)
- `src/TwinsSheet.tsx:27`: `<Sheet title={`أبيات تنتهي بـ«${word}»`} onClose={p.onClose}>`
- `src/TwinsSheet.tsx:29`: `{rows.length ? `${plural(rows.length, VERSES)} غير البيت ${toArabicDigits(p.n)}` : 'لا أبيات أخرى تنتهي بهذه الكلمة.'}`

## `src/VerseBar.tsx` (14 lines)
- `src/VerseBar.tsx:1`: `// The small action bar under a tapped verse (UX-PLAN 3.1). «المزيد» opens the full verse sheet.`
- `src/VerseBar.tsx:77`: `<div ref={ref} className={`verse-bar mark-pick${above ? ' above' : ''}`} role="toolbar" aria-label="لون العلامة">`
- `src/VerseBar.tsx:78`: `<button onClick={() => setPicking(false)} aria-label="رجوع">`
- `src/VerseBar.tsx:80`: `<span>رجوع</span>`
- `src/VerseBar.tsx:104`: `<span>إزالة</span>`
- `src/VerseBar.tsx:111`: `<div ref={ref} className={`verse-bar${above ? ' above' : ''}`} role="toolbar" aria-label={`البيت ${toArabicDigits(p.n)}`}>`
- `src/VerseBar.tsx:116`: `<span>تشغيل من هنا</span>`
- `src/VerseBar.tsx:120`: `<span>تكرار من هنا</span>`
- `src/VerseBar.tsx:127`: `<span>الشرح</span>`
- `src/VerseBar.tsx:132`: `<span>{p.mark != null ? markName(p.markNames, p.mark) : 'علامة'}</span>`
- `src/VerseBar.tsx:136`: `<span>ملاحظة</span>`
- `src/VerseBar.tsx:140`: `<span>رسم</span>`
- `src/VerseBar.tsx:145`: `<span>متشابهات ({toArabicDigits(p.twins)})</span>`
- `src/VerseBar.tsx:150`: `<span>المزيد</span>`

## `src/WirdStrip.tsx` (4 lines)
- `src/WirdStrip.tsx:7`: `const what = wird.from === wird.to ? `البيت ${toArabicDigits(wird.from)}` : `الأبيات ${toArabicDigits(wird.from)}–${toArabicDigits(wird.to)}``
- `src/WirdStrip.tsx:10`: `<span>ورد اليوم: {what}</span>`
- `src/WirdStrip.tsx:12`: `<Play size={14} /> ابدأ`
- `src/WirdStrip.tsx:14`: `<button className="x" onClick={onHide} aria-label="إخفاء اليوم">`

## `src/appIcon.ts` (7 lines)
- `src/appIcon.ts:10`: `* The home-screen icons the user can pick in الإعدادات (iOS app only).`
- `src/appIcon.ts:15`: `{ name: 'AppIcon-GoldGreen', label: 'ذهبي على أخضر', preview: goldGreen },`
- `src/appIcon.ts:16`: `{ name: 'AppIcon-WhiteGreen', label: 'أبيض على أخضر', preview: whiteGreen },`
- `src/appIcon.ts:17`: `{ name: 'AppIcon-GreenCream', label: 'أخضر على عاجي', preview: greenCream },`
- `src/appIcon.ts:18`: `{ name: 'AppIcon-GoldBlack', label: 'ذهبي على أسود', preview: goldBlack },`
- `src/appIcon.ts:19`: `{ name: 'AppIcon-WhiteNavy', label: 'أبيض على كحلي', preview: whiteNavy },`
- `src/appIcon.ts:20`: `{ name: 'AppIcon-GreenWhite', label: 'أخضر على أبيض', preview: greenWhite },`

## `src/arabic.ts` (7 lines)
- `src/arabic.ts:2`: `const MARKS = /[ؐ-ًؚ-ٰٟۖ-ۭـ]/g`
- `src/arabic.ts:8`: `.replace(/[أإآٱ]/g, 'ا')`
- `src/arabic.ts:9`: `.replace(/ى/g, 'ي')`
- `src/arabic.ts:10`: `.replace(/ة/g, 'ه')`
- `src/arabic.ts:11`: `.replace(/[^ء-ي\s0-9]/g, '')`
- `src/arabic.ts:16`: `const AR_DIGITS = '٠١٢٣٤٥٦٧٨٩'`
- `src/arabic.ts:22`: `s.replace(/[٠-٩]/g, (d) => String(AR_DIGITS.indexOf(d))).replace(/[۰-۹]/g, (d) => String(d.charCodeAt(0) - 0x06f0))`

## `src/backup.ts` (4 lines)
- `src/backup.ts:1`: `// Backup and restore of everything the user creates on this device (الإعدادات ← النسخ الاحتياطي).`
- `src/backup.ts:60`: `throw new Error('الملف ليس نسخة احتياطية صالحة.')`
- `src/backup.ts:62`: `if (!isObject(raw) || raw.app !== 'shatibiyyah' || !isObject(raw.data)) throw new Error('الملف ليس نسخة احتياطية من هذا التطبيق.')`
- `src/backup.ts:63`: `if (raw.format !== 1) throw new Error('هذه النسخة من إصدار أحدث من التطبيق. حدّث التطبيق ثم أعد المحاولة.')`

## `src/colors.tsx` (25 lines)
- `src/colors.tsx:8`: `'الفاتحة', 'البقرة', 'آل عمران', 'النساء', 'المائدة', 'الأنعام', 'الأعراف', 'الأنفال', 'التوبة', 'يونس',`
- `src/colors.tsx:9`: `'هود', 'يوسف', 'الرعد', 'إبراهيم', 'الحجر', 'النحل', 'الإسراء', 'الكهف', 'مريم', 'طه',`
- `src/colors.tsx:10`: `'الأنبياء', 'الحج', 'المؤمنون', 'النور', 'الفرقان', 'الشعراء', 'النمل', 'القصص', 'العنكبوت', 'الروم',`
- `src/colors.tsx:11`: `'لقمان', 'السجدة', 'الأحزاب', 'سبأ', 'فاطر', 'يس', 'الصافات', 'ص', 'الزمر', 'غافر',`
- `src/colors.tsx:12`: `'فصلت', 'الشورى', 'الزخرف', 'الدخان', 'الجاثية', 'الأحقاف', 'محمد', 'الفتح', 'الحجرات', 'ق',`
- `src/colors.tsx:13`: `'الذاريات', 'الطور', 'النجم', 'القمر', 'الرحمن', 'الواقعة', 'الحديد', 'المجادلة', 'الحشر', 'الممتحنة',`
- `src/colors.tsx:14`: `'الصف', 'الجمعة', 'المنافقون', 'التغابن', 'الطلاق', 'التحريم', 'الملك', 'القلم', 'الحاقة', 'المعارج',`
- `src/colors.tsx:15`: `'نوح', 'الجن', 'المزمل', 'المدثر', 'القيامة', 'الإنسان', 'المرسلات', 'النبأ', 'النازعات', 'عبس',`
- `src/colors.tsx:16`: `'التكوير', 'الانفطار', 'المطففين', 'الانشقاق', 'البروج', 'الطارق', 'الأعلى', 'الغاشية', 'الفجر', 'البلد',`
- `src/colors.tsx:17`: `'الشمس', 'الليل', 'الضحى', 'الشرح', 'التين', 'العلق', 'القدر', 'البينة', 'الزلزلة', 'العاديات',`
- `src/colors.tsx:18`: `'القارعة', 'التكاثر', 'العصر', 'الهمزة', 'الفيل', 'قريش', 'الماعون', 'الكوثر', 'الكافرون', 'النصر',`
- `src/colors.tsx:19`: `'المسد', 'الإخلاص', 'الفلق', 'الناس',`
- `src/colors.tsx:23`: `const HARAKAT = /[ً-ٰٟۖ-ۭ]/`
- `src/colors.tsx:25`: `/** Letters that join on both sides (ب ت ث ج ح خ س ش ص ض ط ظ ع غ ف ق ك ل م ن ه ي ى ئ and tatweel). */`
- `src/colors.tsx:26`: `const DUAL = /[ئبت-خس-غـ-هىيکگی]/`
- `src/colors.tsx:27`: `/** Letters that join only to the letter before them (ا أ إ آ ٱ ؤ ة د ذ ر ز و). */`
- `src/colors.tsx:28`: `const RIGHT = /[آ-إاةد-زوٱ]/`
- `src/colors.tsx:36`: `const KIND_LABEL ={ letter: 'رمز', group: 'رمز جماعي', word: 'رمز كلمة', name: 'اسم صريح' } as const`
- `src/colors.tsx:96`: `// stops joining the letters on either side of the cut (a red «ح» before «ُز» stood alone).`
- `src/colors.tsx:159`: `* How much of a verse to hide on this repetition when «إخفاء تدريجي» is on: nothing the first`
- `src/colors.tsx:208`: `// Green without a Quran place: letters of the باب (إدغام, مخارج الحروف), not a Quranic word.`
- `src/colors.tsx:209`: `const greenLabel = mark.q?.length ? 'كلمة قرآنية' : 'حرف'`
- `src/colors.tsx:215`: `aria-label={mark.k === 'r' ? 'رمز القارئ' : greenLabel}`
- `src/colors.tsx:221`: `{mark.k === 'g' ? greenLabel : code?.kind === 'letter' || code?.kind === 'group' ? `${KIND_LABEL[code.kind]} «${mark.c}»` : code ? KIND_LABEL[code.kind] : 'رمز'}`
- `src/colors.tsx:234`: `سورة {SURAHS[s - 1]} <span className="sep">·</span> الآية {toArabicDigits(a)}`

## `src/highlights.ts` (1 lines)
- `src/highlights.ts:21`: `/** The highlighted words, for the list in الفهرس. */`

## `src/kashida.ts` (15 lines)
- `src/kashida.ts:28`: `const TATWEEL = 'ـ'`
- `src/kashida.ts:29`: `const MARK = /[ؐ-ًؚ-ٰٟۖ-ۭ࣓-ࣿ]/`
- `src/kashida.ts:30`: `const DUAL = 'بتثجحخسشصضطظعغفقكلمنهيئ' // letters that join to the next letter`
- `src/kashida.ts:31`: `const LETTER = /[آ-غف-يٱ]/ // can be joined from the right (not ء, not ـ)`
- `src/kashida.ts:32`: `const ALEFS = 'اأإآٱ'`
- `src/kashida.ts:33`: `const GOD = /^[وفبتك]{0,2}[اٱ]?لله(?:م)?$/ // the word الله is never stretched`
- `src/kashida.ts:62`: `if (A === 'ل' && ALEFS.includes(B)) continue // لا is one shape`
- `src/kashida.ts:65`: `if ('سشصض'.includes(A)) score += 3`
- `src/kashida.ts:66`: `if ('ةهدذالكطظ'.includes(B)) score += 2`
- `src/kashida.ts:67`: `if (A === 'ل') score -= 4`
- `src/kashida.ts:68`: `if (A === 'ك') score -= 1`
- `src/kashida.ts:69`: `if ('رزو'.includes(B)) score -= 2`
- `src/kashida.ts:70`: `if ('يى'.includes(B)) score -= 1`
- `src/kashida.ts:71`: `if ('جحخ'.includes(B)) score -= 1`
- `src/kashida.ts:188`: `const tatweel = Math.max(0.05, measure('ب' + TATWEEL + 'ب') - measure('بب'))`

## `src/marks.ts` (1 lines)
- `src/marks.ts:5`: `export const DEFAULT_MARK_NAMES = ['مراجعة', 'مهم', 'سؤال', 'متشابه', 'علامة']`

## `src/offline.ts` (1 lines)
- `src/offline.ts:63`: `export const formatMB = (bytes: number) => `${(bytes / 1024 / 1024).toFixed(1)} م.ب``

## `src/player.ts` (4 lines)
- `src/player.ts:79`: `private meta: (verse: number) => VerseMeta = () => ({ album: '', artist: 'متن الشاطبية' })`
- `src/player.ts:118`: `// The lead takes the larger share of the gap: a soft opening (a و) can begin before t.start.`
- `src/player.ts:249`: `reject(new Error(navigator.onLine ? 'تعذّر تحميل الملف الصوتي' : 'لا يوجد اتصال وهذه السورة غير منزّلة. نزّلها من زر ⤓'))`
- `src/player.ts:442`: `title: `البيت ${n.toLocaleString('ar-EG')}`,`

## `src/review.ts` (4 lines)
- `src/review.ts:1`: `// «مراجعة اليوم» and the test-yourself verse lists (IMPROVEMENTS-PLAN 3).`
- `src/review.ts:4`: `/** How many verses «مراجعة اليوم» offers. */`
- `src/review.ts:8`: `/** Verses marked «لم أتقنه» and not mastered since, the most missed first. */`
- `src/review.ts:18`: `* The app's own review list: the weak verses first, then the mastered verses whose last «أتقنته»`

## `src/screens.tsx` (76 lines)
- `src/screens.tsx:30`: `نسخة تجريبية: الأبيات {toArabicDigits(edition.partial.from)}–{toArabicDigits(edition.partial.to)} فقط`
- `src/screens.tsx:37`: `/** الفهرس: chapters plus the user's bookmarks, notes and mastered verses. */`
- `src/screens.tsx:53`: `/** Printed pages, for «الانتقال إلى صفحة»; null hides it. */`
- `src/screens.tsx:63`: `['sections', 'الأبواب'],`
- `src/screens.tsx:64`: `['bookmarks', 'العلامات', counts.bookmarks],`
- `src/screens.tsx:65`: `['notes', 'الملاحظات', counts.notes],`
- `src/screens.tsx:66`: `...(p.highlights.length ? [['highlights', 'التظليل', p.highlights.length] as [IndexView, string, number]] : []),`
- `src/screens.tsx:67`: `['mastered', 'المتقَن', counts.mastered],`
- `src/screens.tsx:72`: `<Screen title="الفهرس">`
- `src/screens.tsx:79`: `<small>تابع من حيث توقفت</small>`
- `src/screens.tsx:82`: `<span className="resume-n"> · البيت {toArabicDigits(resume.n)}</span>`
- `src/screens.tsx:112`: `{isHere && <span className="here">أنت هنا</span>}`
- `src/screens.tsx:115`: `الأبيات {toArabicDigits(s.start)}–{toArabicDigits(s.end)}`
- `src/screens.tsx:116`: `{done > 0 && ` · أتقنت ${toArabicDigits(done)} من ${toArabicDigits(ns.length)}`}`
- `src/screens.tsx:134`: `/** «الانتقال إلى صفحة»: a page number of the printed edition, in either kind of digits. */`
- `src/screens.tsx:157`: `<FileText size={16} className="pj-icon" /> الانتقال إلى صفحة من المطبوع`
- `src/screens.tsx:160`: `{bad ? 'لا توجد صفحة بهذا الرقم' : `من ${toArabicDigits(first)} إلى ${toArabicDigits(last)}`}`
- `src/screens.tsx:169`: `aria-label="رقم الصفحة"`
- `src/screens.tsx:177`: `انتقل`
- `src/screens.tsx:190`: `<span className={`mini-ring${full ? ' full' : ''}`} aria-label={`أتقنت ${toArabicDigits(Math.round(value * 100))}٪`}>`
- `src/screens.tsx:283`: `placeholder="عنوان (اختياري)"`
- `src/screens.tsx:290`: `<Empty icon={<Bookmark size={26} />}>لا توجد علامات بعد. اضغط على بيت في القراءة ثم «علامة».</Empty>`
- `src/screens.tsx:298`: `{p.sketched.includes(+n) && <small className="muted">رسم على البيت</small>}`
- `src/screens.tsx:302`: `<Empty icon={<NotebookPen size={26} />}>لا توجد ملاحظات بعد. اضغط على بيت ثم «ملاحظة».</Empty>`
- `src/screens.tsx:314`: `{p.bookNames.find((b) => b.id === h.book)?.name.split(' في ')[0] ?? h.book} · شرح البيت {toArabicDigits(h.n)}`
- `src/screens.tsx:322`: `{toArabicDigits(doneHere)} <small>من {toArabicDigits(total)}</small>`
- `src/screens.tsx:327`: `<span className="muted">أبيات علّمتها «أتقنته» في وضع «اختبر نفسك»</span>`
- `src/screens.tsx:329`: `{!done.length && <Empty icon={<GraduationCap size={26} />}>لم تُتقن أبياتًا بعد. افتح «وضع الحفظ» ثم «اختبر نفسك».</Empty>}`
- `src/screens.tsx:342`: `['auto', 'تلقائي'],`
- `src/screens.tsx:343`: `['light', 'فاتح'],`
- `src/screens.tsx:344`: `['sepia', 'ورقي'],`
- `src/screens.tsx:345`: `['dark', 'داكن'],`
- `src/screens.tsx:348`: `['amiri', 'أميري'],`
- `src/screens.tsx:349`: `['scheherazade', 'شهرزاد'],`
- `src/screens.tsx:350`: `['naskh', 'نسخ'],`
- `src/screens.tsx:358`: `<span>المظهر</span>`
- `src/screens.tsx:373`: `<span>خط الأبيات</span>`
- `src/screens.tsx:397`: `if (!offlineSupported()) return <p className="muted">هذا المتصفح لا يدعم التخزين دون اتصال.</p>`
- `src/screens.tsx:407`: `setErr(`تعذّر التنزيل: ${e instanceof Error ? e.message : e}`)`
- `src/screens.tsx:422`: `const titles = f.sectionIds.map((id) => edition.sections.find((s) => s.id === id)?.title ?? id).join('، ')`
- `src/screens.tsx:433`: `aria-label="حذف التنزيل"`
- `src/screens.tsx:443`: `<button className="icon-btn" aria-label="تنزيل" onClick={() => get(f.id)}>`
- `src/screens.tsx:453`: `<Download size={18} /> تنزيل الكل ({formatMB(missing.reduce((s, f) => s + f.bytes, 0))})`
- `src/screens.tsx:461`: `/** [«نسخة القاسم», «مع القراءة»]: the editor's family name, and whether a recitation exists. */`
- `src/screens.tsx:463`: `const who = e.name.replace(/^متن الشاطبية\s*—\s*/, '').trim().split(/\s+/).pop()`
- `src/screens.tsx:465`: `return [`نسخة ${who}`, audio ? 'مع القراءة' : 'نص فقط'] as const`
- `src/screens.tsx:474`: `ألوان الرموز والكلمات القرآنية`
- `src/screens.tsx:475`: `<small className="muted">اضغط على الكلمة الملوّنة لمعرفة القارئ أو موضعها من القرآن</small>`
- `src/screens.tsx:480`: `<span>الألوان في وضع الحفظ</span>`
- `src/screens.tsx:488`: `* Optional extras the user can switch off (الإعدادات ← مزايا إضافية).`
- `src/screens.tsx:492`: `['sketches', 'إظهار الرسوم على الأبيات', 'ما رسمته بيدك على الأبيات يظهر فوقها في صفحة القراءة'],`
- `src/screens.tsx:493`: `['immersive', 'إخفاء الأشرطة أثناء القراءة', 'تختفي عند النزول في الصفحة وتعود عند الصعود أو اللمس'],`
- `src/screens.tsx:494`: `['rail', 'شريط التنقل السريع', 'اسحبه على حافة الصفحة للانتقال في المتن كله'],`
- `src/screens.tsx:495`: `['backPill', 'زر الرجوع بعد الانتقال', 'يعيدك إلى موضعك بعد الانتقال من البحث أو الفهرس'],`
- `src/screens.tsx:496`: `['curtain', 'ستارة التسميع', 'زر عين في الأعلى يخفي الشطر الثاني من كل بيت لتسمّعه من حفظك'],`
- `src/screens.tsx:497`: `['twins', 'الأبيات المتشابهة الخواتيم', 'زر «متشابهات» للأبيات التي تنتهي بالكلمة نفسها'],`
- `src/screens.tsx:498`: `['wirdStrip', 'شريط ورد اليوم', 'سطر أعلى القراءة بورد اليوم من خطة الحفظ، يبدؤه بلمسة'],`
- `src/screens.tsx:499`: `['pageMarks', 'أرقام صفحات المطبوع', 'خط خفيف حيث تبدأ كل صفحة من الطبعة الورقية، والانتقال إلى صفحة من الفهرس'],`
- `src/screens.tsx:500`: `['sidePanel', 'اللوحة الجانبية على الشاشات الواسعة', 'تفاصيل البيت المختار بجانب النص: الرموز والكلمات القرآنية والملاحظة'],`
- `src/screens.tsx:503`: `/** الإعدادات ← أسماء العلامات: the user's own name for each of the five mark colours. */`
- `src/screens.tsx:507`: `<h2 className="group-title">أسماء العلامات</h2>`
- `src/screens.tsx:517`: `aria-label={`اسم العلامة ${toArabicDigits(slot + 1)}`}`
- `src/screens.tsx:542`: `<Screen title="الإعدادات">`
- `src/screens.tsx:543`: `<h2 className="group-title">النص</h2>`
- `src/screens.tsx:560`: `<span>القارئ</span>`
- `src/screens.tsx:572`: `<h2 className="group-title">العرض</h2>`
- `src/screens.tsx:576`: `المظهر والخط`
- `src/screens.tsx:577`: `<small className="muted">الألوان، الخط وحجمه، تباعد الأسطر وترتيب الشطرين، مع معاينة مباشرة</small>`
- `src/screens.tsx:582`: `<span>متابعة البيت المقروء</span>`
- `src/screens.tsx:589`: `<h2 className="group-title">مزايا إضافية</h2>`
- `src/screens.tsx:606`: `<h2 className="group-title">الاستماع دون اتصال</h2>`
- `src/screens.tsx:608`: `<p className="muted">التلاوة كاملةً مضمّنة في التطبيق، وتعمل دون اتصال.</p>`
- `src/screens.tsx:617`: `<h2 className="group-title">عن التطبيق</h2>`
- `src/screens.tsx:622`: `القارئ: {p.reciter.name} —{' '}`
- `src/screens.tsx:624`: `المصدر`
- `src/screens.tsx:629`: `<p className="muted">الإصدار {APP_VERSION}. الملاحظات والعلامات تُحفظ على هذا الجهاز فقط؛ احفظ نسخة احتياطية منها من الأعلى.</p>`

## `src/search.ts` (9 lines)
- `src/search.ts:2`: `// Same folding as `normalize` in arabic.ts, plus a word-final ى and ا are one letter`
- `src/search.ts:3`: `// (Zu'bi writes وانجلا where Al-Qasim writes وانجلى).`
- `src/search.ts:28`: `if ('\u0623\u0625\u0622\u0671'.includes(c)) c = 'ا' // أ إ آ ٱ`
- `src/search.ts:29`: `else if (c === 'ة') c = 'ه'`
- `src/search.ts:38`: `// ى is ا at the end of a word, ي elsewhere.`
- `src/search.ts:40`: `if (out[i] === 'ى') out[i] = i + 1 === out.length || out[i + 1] === ' ' ? 'ا' : 'ي'`
- `src/search.ts:48`: `* A matcher for the query, or null for an empty query. A word-final ي typed in the query`
- `src/search.ts:49`: `* also matches ا, since many keyboards give ي for ى.`
- `src/search.ts:56`: `return w.length > 1 && (w.endsWith('ي') || w.endsWith('ا')) ? `${e.slice(0, -1)}[اي]` : e`
