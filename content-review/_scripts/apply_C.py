"""Track C (green Qur'an words): apply place (q), note and join fixes only where al-Wafi backs them.

Rules agreed with the user on 2026-11-27:
- A place (surah:ayah) changes only when al-Wafi names it. Either it quotes words of that ayah,
  or it names the surah and the word occurs exactly once in that surah.
- Anything else goes to the user ("ask").
Span ink (extent, extra, missing) is handled separately against the PDF.
"""
import json, re, sys, os, difflib
sys.path.insert(0, os.path.dirname(__file__))
from fixlib import *
from wafi_ayah_check import Q, norm, strip_pre, locate, quoted, wafi_for, refs, span_for

RAW = {}
for line in open(P('content-review/_ref/quran-simple-clean.txt')):
    p = line.rstrip('\n').split('|')
    if len(p) == 3: RAW[(int(p[0]), int(p[1]))] = p[2].split()

NAMES = ['الفاتحة', 'البقرة', 'آل عمران', 'النساء', 'المائدة', 'الأنعام', 'الأعراف', 'الأنفال', 'التوبة', 'يونس',
         'هود', 'يوسف', 'الرعد', 'إبراهيم', 'الحجر', 'النحل', 'الإسراء', 'الكهف', 'مريم', 'طه', 'الأنبياء', 'الحج',
         'المؤمنون', 'النور', 'الفرقان', 'الشعراء', 'النمل', 'القصص', 'العنكبوت', 'الروم', 'لقمان', 'السجدة',
         'الأحزاب', 'سبأ', 'فاطر', 'يس', 'الصافات', 'ص', 'الزمر', 'غافر', 'فصلت', 'الشورى', 'الزخرف', 'الدخان',
         'الجاثية', 'الأحقاف', 'محمد', 'الفتح', 'الحجرات', 'ق', 'الذاريات', 'الطور', 'النجم', 'القمر', 'الرحمن',
         'الواقعة', 'الحديد', 'المجادلة', 'الحشر', 'الممتحنة', 'الصف', 'الجمعة', 'المنافقون', 'التغابن', 'الطلاق',
         'التحريم', 'الملك', 'القلم', 'الحاقة', 'المعارج', 'نوح', 'الجن', 'المزمل', 'المدثر', 'القيامة', 'الإنسان',
         'المرسلات', 'النبأ', 'النازعات', 'عبس', 'التكوير', 'الانفطار', 'المطففين', 'الانشقاق', 'البروج', 'الطارق',
         'الأعلى', 'الغاشية', 'الفجر', 'البلد', 'الشمس', 'الليل', 'الضحى', 'الشرح', 'التين', 'العلق', 'القدر',
         'البينة', 'الزلزلة', 'العاديات', 'القارعة', 'التكاثر', 'العصر', 'الهمزة', 'الفيل', 'قريش', 'الماعون',
         'الكوثر', 'الكافرون', 'النصر', 'المسد', 'الإخلاص', 'الفلق', 'الناس']
ALIAS = {9: ['براءة'], 40: ['المؤمن', 'غافر'], 41: ['فصلت', 'حم السجدة'], 17: ['الإسراء', 'سبحان', 'بني إسرائيل'],
         47: ['محمد', 'القتال'], 76: ['الإنسان', 'هل أتى'], 32: ['السجدة', 'تنزيل'], 23: ['المؤمنين', 'المؤمنون']}
AMBIG = {'ص', 'ق', 'الفتح', 'القدر', 'النصر', 'الملك', 'محمد', 'الشمس', 'الليل', 'الفجر', 'العصر', 'الناس', 'النور', 'الحج', 'الجمعة', 'البلد'}

def surah_named(sura, wafi):
    names = ALIAS.get(sura, []) + [NAMES[sura - 1]]
    for nm in names:
        if nm in AMBIG: continue
        k = norm(nm); k2 = k[2:] if k.startswith('ال') else k
        if re.search(rf' (?:[وبفل]|في )?(?:ال)?{re.escape(k2)} ', wafi) or f'سوره {k}' in wafi:
            return True
    return False

def unique_in_surah(word, ref):
    ws = norm(word).split()
    if not ws: return False
    t = strip_pre(max(ws, key=len)); hits = []
    for (s, a), words in Q.items():
        if s != ref[0]: continue
        if any(difflib.SequenceMatcher(None, t, strip_pre(w)).ratio() >= 0.85 for w in words): hits.append(a)
    return hits == [ref[1]]

ALLTXT = {k: ' ' + ' '.join(v) + ' ' for k, v in Q.items()}
def phrase_count(ph):
    return sum(1 for t in ALLTXT.values() if f' {ph} ' in t or f' و{ph} ' in t or f' ف{ph} ' in t)

def evidence(word, ref, wafi):
    ok, ph = quoted(word, ref, wafi)
    if ok and phrase_count(ph) == 1: return f'al-Wafi quotes «{ph}» (found only in this ayah)'
    if ok and surah_named(ref[0], wafi): return f'al-Wafi quotes «{ph}» and names {NAMES[ref[0]-1]}'
    if surah_named(ref[0], wafi) and unique_in_surah(word, ref):
        return f'al-Wafi names {NAMES[ref[0]-1]}, where the word occurs only here'
    return None

def ctx(ref, word):
    a = RAW.get(ref); n = Q.get(ref)
    if not a: return ''
    i = locate(max(norm(word).split() or [''], key=len), n) or 0
    return ' '.join(a[max(0, i - 1):i + 2])

ed, col = load(); dec = decisions()
V = {v['n']: v for v in ed['verses']}
items = [x for x in json.load(open(P('content-review/viewer/findings.json'))) if x['track'] == 'C']
PLACE = {'missing-places', 'wrong-surah', 'wrong-ayah', 'ambiguous-ayah'}
HAYTH = re.compile('حيث وقع|حيث جاء|كيف وقع|كيف جاء|حيث ورد|حيث وردت|جميع القرآن|القرآن كله|في كل القرآن|اين وقع|أين وقع')
stats = {}
def tally(k): stats[k] = stats.get(k, 0) + 1

def note_in(prop):
    m = re.search(r'note\s*[:=]\s*["«“]([^"»”]+)["»”]', prop)
    return m.group(1).strip() if m else None

for f in items:
    key = f"{f['id']}~{f['category']}"
    if key in dec and dec[key]['status'] in ('fixed', 'dropped'): continue
    s, word = span_for(f)
    cat = f['category']; n = f['verse']
    if cat in ('span-extent', 'extra-span', 'missing-span'):
        continue  # checked against the PDF in apply_C_ink.py
    if cat == 'wrong-join':
        m = re.findall(r'w\s*[:=]?\s*[«"“]([^»"”]+)[»"”]', f['proposed'])
        if not m or 'حذف' in f['proposed'] or 'remove' in f['proposed'].lower():
            decide(dec, f['id'], cat, 'ask', 'Gemini wants to remove or change a join. Please check.'); tally('join-ask'); continue
        w = m[0].strip()
        # Find consecutive green spans in this verse whose text (or the text between them) spells w.
        gs = sorted([x for x in col['verses'].get(str(n), []) if x['k'] == 'g'], key=lambda x: (x['h'], x['s']))
        txt = lambda x: V[n][x['h']][x['s']:x['e']]
        bare = lambda t: re.sub('[ـ ]', '', t)
        hit = None
        for i in range(len(gs)):
            for j in range(i + 1, min(i + 3, len(gs))):
                grp = gs[i:j + 1]
                joined = ''.join(txt(x) for x in grp)
                between = None
                if all(x['h'] == grp[0]['h'] for x in grp):
                    between = V[n][grp[0]['h']][grp[0]['s']:grp[-1]['e']]
                if bare(joined) == bare(w) or (between and bare(between) == bare(w)):
                    hit = grp; break
            if hit: break
        if not hit:
            decide(dec, f['id'], cat, 'ask', f'Gemini proposes the join «{w}», but it doesn\'t match the green pieces here. Please check.'); tally('join-ask'); continue
        for x in hit: x['w'] = w
        decide(dec, f['id'], cat, 'fixed', f'The split word is now joined as «{w}», so tapping either piece highlights the whole word.'); tally('join-fixed'); continue

    if s is None:
        decide(dec, f['id'], cat, 'ask', 'Could not match this finding to a green word in the verse.'); tally('nospan'); continue
    wafi = wafi_for(n)
    cur = [tuple(x) for x in (s.get('q') or [])]
    prop0 = list(dict.fromkeys(refs(f['proposed'])))
    if prop0 and set(prop0) == set(cur) and cat in PLACE:
        decide(dec, f['id'], cat, 'fixed', 'Already set by another finding on the same word.'); tally('dup'); continue
    stated = refs(f['current'])
    if stated and set(stated) != set(cur) and cat != 'wrong-join':
        decide(dec, f['id'], cat, 'ask', f"The stored places ({', '.join(f'{a}:{b}' for a, b in cur) or 'none'}) differ from what Gemini saw ({', '.join(f'{a}:{b}' for a, b in stated)}). Please check."); tally('stale'); continue
    prop = list(dict.fromkeys(refs(f['proposed'])))
    new_note = note_in(f['proposed'])
    if cat in PLACE or (cat == 'wrong-note' and prop and prop != cur):
        if not prop:
            decide(dec, f['id'], cat, 'ask', 'Gemini gives no clear place. Please check.'); tally('place-ask'); continue
        ev = {r: evidence(word, r, wafi) for r in prop}
        removed = [r for r in cur if r not in prop]
        removed_quoted = [r for r in removed if quoted(word, r, wafi)[0]]
        if all(ev.values()) and not removed_quoted:
            s['q'] = [list(r) for r in prop]
            s['x'] = ' · '.join(ctx(r, word) for r in prop)
            why = '; '.join(f'{a}:{b}: {e}' for (a, b), e in ev.items())
            if cat == 'wrong-note' and new_note and 'حيث وقع' not in new_note:
                s['note'] = new_note
            decide(dec, f['id'], cat, 'fixed', f'Places set from al-Wafi. {why}.'); tally('place-fixed')
        else:
            miss = [f'{a}:{b}' for r, e in ev.items() if not e for a, b in [r]]
            extra = f" al-Wafi quotes {', '.join(f'{a}:{b}' for a, b in removed_quoted)}, which Gemini would remove." if removed_quoted else ''
            decide(dec, f['id'], cat, 'ask', f"al-Wafi doesn't clearly name {', '.join(miss) or 'these places'}.{extra} Gemini proposes {', '.join(f'{a}:{b}' for a, b in prop)}. Current: {', '.join(f'{a}:{b}' for a, b in cur) or 'none'}.")
            tally('place-ask')
        continue
    if cat == 'wrong-note':
        import glob as _g
        sents = [t for fn in _g.glob(P('data/commentaries/wafi/s*.json')) for b in json.load(open(fn))['blocks']
                 if b.get('from') and b['from'] - 1 <= n <= (b.get('to') or b['from']) + 1 for t in b['text'] if HAYTH.search(t)]
        key = strip_pre(max(norm(word).split() or [''], key=len))
        says_everywhere = any(key and len(key) >= 2 and key in norm(t) for t in sents)
        cur_note = s.get('note') or ''
        if new_note == 'حيث وقع' and 'حيث وقع' not in cur_note and says_everywhere:
            s['note'] = 'حيث وقع'; decide(dec, f['id'], cat, 'fixed', 'al-Wafi says the ruling applies wherever the word occurs. The note is now «حيث وقع».'); tally('note-fixed'); continue
        decide(dec, f['id'], cat, 'ask', f"Note change: «{cur_note or '—'}» → «{new_note or f['proposed'][:120]}». al-Wafi doesn't settle it clearly. Please decide."); tally('note-ask')
        continue
    decide(dec, f['id'], cat, 'ask', 'Please check.'); tally('other-ask')

save(ed, col); save_decisions(dec)
print(stats)
