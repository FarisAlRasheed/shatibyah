# E_ui_strings (Part 3)

## `src/sheets.tsx` (73 lines)
- `src/sheets.tsx:32`: `<button className="icon-btn" onClick={onClose} aria-label="إغلاق">`
- `src/sheets.tsx:97`: `<button className="icon-btn drawer-close" onClick={onClose} aria-label="إغلاق">`
- `src/sheets.tsx:141`: `البيت {toArabicDigits(p.n)} · {section?.title}`
- `src/sheets.tsx:152`: `<span><Play size={22} /></span>تشغيل من هنا`
- `src/sheets.tsx:155`: `<span><Repeat size={22} /></span>تكرار مفصّل`
- `src/sheets.tsx:161`: `{p.bookmarked ? 'إزالة العلامة' : 'علامة'}`
- `src/sheets.tsx:164`: `<span><Pencil size={22} /></span>ملاحظة`
- `src/sheets.tsx:167`: `<span><GraduationCap size={22} /></span>وضع الحفظ`
- `src/sheets.tsx:171`: `<div className="presets" role="group" aria-label="تكرار البيت">`
- `src/sheets.tsx:172`: `<span>كرّر البيت</span>`
- `src/sheets.tsx:181`: `<Flag size={15} /> إبلاغ عن خطأ في النص أو التوقيت`
- `src/sheets.tsx:189`: `<Sheet title={`ملاحظة على البيت ${toArabicDigits(p.n)}`} onClose={p.onClose}>`
- `src/sheets.tsx:194`: `placeholder="اكتب ملاحظتك… تُحفظ على هذا الجهاز فقط."`
- `src/sheets.tsx:204`: `<p className="muted">تُحفظ تلقائيًا، وتظهر في كل النسخ لأنها مرتبطة برقم البيت.</p>`
- `src/sheets.tsx:209`: `const FLAG_TYPES = { timing: 'توقيت القراءة غير صحيح', text: 'النص يختلف عن المطبوع', other: 'مشكلة أخرى' }`
- `src/sheets.tsx:220`: `'بلاغ من تطبيق متن الشاطبية',`
- `src/sheets.tsx:221`: ``النوع: ${FLAG_TYPES[type]}`,`
- `src/sheets.tsx:222`: ``النسخة: ${p.edition.name}`,`
- `src/sheets.tsx:223`: ``القارئ: ${p.reciter?.name ?? '—'}`,`
- `src/sheets.tsx:224`: ``الباب: ${section?.title ?? '—'}`,`
- `src/sheets.tsx:225`: ``البيت: ${p.n}`,`
- `src/sheets.tsx:226`: ``النص: ${v?.a} ... ${v?.b}`,`
- `src/sheets.tsx:227`: `timing ? `التوقيت: ${timing.file} ${timing.start.toFixed(2)}–${timing.end.toFixed(2)}` : '',`
- `src/sheets.tsx:228`: `comment.trim() ? `الملاحظة: ${comment.trim()}` : '',`
- `src/sheets.tsx:229`: ``الإصدار: ${APP_VERSION}`,`
- `src/sheets.tsx:233`: `const subject = `بلاغ: البيت ${p.n} — ${FLAG_TYPES[type]}``
- `src/sheets.tsx:236`: `<Sheet title={`الإبلاغ عن مشكلة في البيت ${toArabicDigits(p.n)}`} onClose={p.onClose}>`
- `src/sheets.tsx:247`: `<textarea rows={3} placeholder="وصف المشكلة (اختياري)" value={comment} onChange={(e) => setComment(e.target.value)} />`
- `src/sheets.tsx:251`: `إرسال عبر واتساب`
- `src/sheets.tsx:256`: `إرسال بالبريد`
- `src/sheets.tsx:268`: `{copied ? 'نُسخ ✓' : 'نسخ نص البلاغ'}`
- `src/sheets.tsx:271`: `{!OWNER_WHATSAPP && !OWNER_EMAIL && <p className="muted">لم يُضبط رقم واتساب أو بريد المسؤول بعد؛ يمكنك نسخ البلاغ وإرساله يدويًا.</p>}`
- `src/sheets.tsx:277`: `export const VERSES: Forms = { one: 'بيت واحد', two: 'بيتان', few: 'أبيات', many: 'بيتًا', base: 'بيت' }`
- `src/sheets.tsx:278`: `const TIMES: Forms = { one: 'مرة واحدة', two: 'مرتان', few: 'مرات', many: 'مرة', base: 'مرة' }`
- `src/sheets.tsx:279`: `const ROUNDS: Forms = { one: 'جولة واحدة', two: 'جولتان', few: 'جولات', many: 'جولة', base: 'جولة' }`
- `src/sheets.tsx:280`: `const MINUTES: Forms = { one: 'دقيقة', two: 'دقيقتان', few: 'دقائق', many: 'دقيقة', base: 'دقيقة' }`
- `src/sheets.tsx:281`: `const HOURS: Forms = { one: 'ساعة', two: 'ساعتان', few: 'ساعات', many: 'ساعة', base: 'ساعة' }`
- `src/sheets.tsx:283`: `/** Arabic counted noun: «بيت واحد», «بيتان», «٥ أبيات», «١٥ بيتًا», «١٠٠ بيت». */`
- `src/sheets.tsx:295`: `if (sec < 50) return `${toArabicDigits(Math.max(5, Math.round(sec / 5) * 5))} ثانية``
- `src/sheets.tsx:301`: `return m ? `${hs} و${m <= 2 ? MINUTES[m === 1 ? 'one' : 'two'] : plural(m, MINUTES)}` : hs`
- `src/sheets.tsx:304`: `/** «٥ أبيات × ٣ = ١٥ مرة · نحو ٤ دقائق», mirroring how the player walks the queue. */`
- `src/sheets.tsx:307`: `if (!queue.length) return 'لا توجد قراءة لهذه الأبيات.'`
- `src/sheets.tsx:322`: `if (single) text = endless ? 'البيت' : `البيت ${plural(v, TIMES)}``
- `src/sheets.tsx:323`: `else if (cumulative) text = `${plural(queue.length, VERSES)} تراكميًّا = ${plural(plays, TIMES)}``
- `src/sheets.tsx:327`: `if (rounds !== 1) parts.push(rounds === 0 ? '∞ جولات' : plural(rounds, ROUNDS))`
- `src/sheets.tsx:331`: `if (endless) return `${text} · يتكرر حتى تُوقفه``
- `src/sheets.tsx:335`: `text += ` · نحو ${duration(r.echo ? heard * 2 : heard + (plays - 1) * r.pause)}``
- `src/sheets.tsx:347`: `<button disabled={endless || value <= 1} onClick={() => onChange(value - 1)} aria-label="أقل">−</button>`
- `src/sheets.tsx:349`: `<button disabled={endless} onClick={() => onChange(value + 1)} aria-label="أكثر">+</button>`
- `src/sheets.tsx:429`: `...(here ? ([['هذا الباب', here.start, here.end], ['من هنا إلى آخر الباب', anchor, here.end]] as [string, number, number][]) : []),`
- `src/sheets.tsx:430`: `...(p.wird ? ([['ورد اليوم', p.wird.from, p.wird.to]] as [string, number, number][]) : []),`
- `src/sheets.tsx:435`: `<Sheet title="التكرار" onClose={p.onClose}>`
- `src/sheets.tsx:439`: `['verse', `البيت ${toArabicDigits(anchor)}`],`
- `src/sheets.tsx:440`: `['range', 'نطاق'],`
- `src/sheets.tsx:441`: `['section', 'باب'],`
- `src/sheets.tsx:442`: `['all', 'الكل'],`
- `src/sheets.tsx:452`: `<div className="chips range-chips" role="group" aria-label="اختيارات سريعة">`
- `src/sheets.tsx:460`: `<VerseField label="من البيت" value={r.from} words={firstWords(p.edition, clamp(r.from))} onChange={(n) => set({ from: n })} onBlur={() => set({ from: clamp(r.from) })} />`
- `src/sheets.tsx:461`: `<VerseField label="إلى البيت" value={r.to} words={firstWords(p.edition, clamp(r.to))} onChange={(n) => set({ to: n })} onBlur={() => set({ to: clamp(r.to) })} />`
- `src/sheets.tsx:464`: `<TextSelect size={18} /> تحديد من النص`
- `src/sheets.tsx:483`: `تكرار تراكمي`
- `src/sheets.tsx:484`: `<small className="muted">البيت الأول، ثم الثاني، ثم الاثنان معًا، ثم الثالث، ثم الثلاثة معًا… وهكذا</small>`
- `src/sheets.tsx:491`: `<Count label={cumulative ? 'تكرار كل بيت جديد' : 'تكرار كل بيت'} value={r.verseTimes} onChange={(v) => set({ verseTimes: v })} finite={cumulative} />`
- `src/sheets.tsx:494`: `label={cumulative ? 'تكرار الأبيات مجتمعة' : 'تكرار النطاق كله'}`
- `src/sheets.tsx:503`: `<span>المهلة بعد كل مرة</span>`
- `src/sheets.tsx:506`: `ثوانٍ محدّدة`
- `src/sheets.tsx:509`: `بطول البيت`
- `src/sheets.tsx:514`: `<p className="field-note">بعد كل مرة يسكت القارئ مدّة البيت نفسه، لتردّده بصوتك.</p>`
- `src/sheets.tsx:517`: `<span>مدّة المهلة</span>`
- `src/sheets.tsx:520`: `<output>{toArabicDigits(r.pause)} ث</output>`
- `src/sheets.tsx:526`: `إخفاء تدريجي`
- `src/sheets.tsx:527`: `<small className="muted">يظهر البيت كاملًا أول مرة، ثم تختفي كلماته شيئًا فشيئًا مع التكرار</small>`
- `src/sheets.tsx:544`: `<Play size={18} /> ابدأ`

## `src/slips.ts` (6 lines)
- `src/slips.ts:1`: `// Listener mode (التسميع على مستمع): slip types, sessions, and the marks they leave on the text.`
- `src/slips.ts:27`: `/** Its marks are drawn in the reader («مسح العلامات» turns this off, the session stays in the history). */`
- `src/slips.ts:39`: `{ id: 'letter', name: 'خطأ حرفي', color: '#d64545' },`
- `src/slips.ts:40`: `{ id: 'vowel', name: 'خطأ تشكيل', color: '#e0a800' },`
- `src/slips.ts:41`: `{ id: 'stop', name: 'توقّف', color: '#3b82c4' },`
- `src/slips.ts:46`: `export const GONE_TYPE: SlipType = { id: '', name: 'نوع محذوف', color: '#8a8780' }`

## `src/store.ts` (3 lines)
- `src/store.ts:68`: `// Optional extras (الإعدادات ← مزايا إضافية)`
- `src/store.ts:71`: `backPill: boolean // «رجوع» after a jump`
- `src/store.ts:100`: `/** Verses the user marked «لم أتقنه»: how many times, and when last (ms since epoch). */`

## `src/twins.ts` (1 lines)
- `src/twins.ts:2`: `// Uses the search folding, so marks, tatweel and punctuation are ignored and a final ى is ا.`

## `src/types.ts` (1 lines)
- `src/types.ts:126`: `w?: string // green: the whole Quran word or phrase when the colour splits it («ٱلۡـ / ـقِتَالُ»)`
